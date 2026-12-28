"""Integration test of the running example: HTTP, gRPC, Kafka, Cron and Temporal.

It runs inside the Compose network of the example, see run.sh. Every service
counts the messages of each endpoint, so the counters prove that a message has
really passed through the broker, Temporal or the network.
"""

import json
import re
import time
import unittest
import urllib.error
import urllib.request

ORDER = "http://orderservice:9091"
INVENTORY = "http://inventoryservice:9092"
ANALYTICS = "http://analyticsservice:9093"
AUTOMATION = "http://automationservice:9094"
TEMPORAL = "http://temporal-ui:8080"

START_TIMEOUT = 180
DELIVERY_TIMEOUT = 60
# The Temporal schedules fire every ten minutes, the local ones every five.
SCHEDULE_TIMEOUT = 11 * 60

COUNTER = re.compile(r"^(datasource|datasink)_endpoint_messages_total\{(.*)\} (\S+)$", re.M)
ENDPOINT = re.compile(r'(?:^|,)endpoint="([^"]*)"')


def metrics(url):
    with urllib.request.urlopen(url + "/metrics", timeout=5) as response:
        return response.read().decode()


def messages(url):
    """Number of messages by (datasource or datasink, endpoint name)."""
    result = {}
    for kind, labels, value in COUNTER.findall(metrics(url)):
        key = kind, ENDPOINT.search(labels)[1]
        result[key] = result.get(key, 0) + float(value)
    return result


def processed_orders(result):
    match = re.search(
        r'^analytics_orders_total\{[^}]*result="%s"[^}]*\} (\S+)$' % result, metrics(ANALYTICS), re.M
    )
    return float(match[1]) if match else 0


def completed_workflows():
    """Types of the Workflows that completed successfully."""
    with urllib.request.urlopen(TEMPORAL + "/api/v1/namespaces/default/workflows", timeout=5) as response:
        executions = json.load(response).get("executions", [])
    return {
        execution["type"]["name"]
        for execution in executions
        if execution["status"] == "WORKFLOW_EXECUTION_STATUS_COMPLETED"
    }


def send_order(body):
    request = urllib.request.Request(
        ORDER + "/v1/processorder",
        data=body if isinstance(body, bytes) else json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            return response.status, json.load(response)
    except urllib.error.HTTPError as error:
        with error:
            return error.code, error.read().decode()


def order(quantity):
    return {
        "customer_id": "customer-1",
        "items": [{"item_id": "item-1", "sku": "SKU-001", "quantity": quantity, "unit_price": 799.0}],
    }


class ExampleTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        for url in (ORDER, INVENTORY, ANALYTICS, AUTOMATION):
            deadline = time.monotonic() + START_TIMEOUT
            while True:
                try:
                    metrics(url)
                    break
                except OSError as error:
                    if time.monotonic() > deadline:
                        raise AssertionError(f"{url} did not start") from error
                    time.sleep(1)

    def wait_until(self, check, timeout, message):
        deadline = time.monotonic() + timeout
        while not check():
            if time.monotonic() > deadline:
                self.fail(message() if callable(message) else message)
            time.sleep(1)

    def assert_messages(self, url, expected, timeout):
        def missing():
            counters = messages(url)
            return [key for key in expected if counters.get(key, 0) < expected[key]]

        self.wait_until(lambda: not missing(), timeout, lambda: f"no messages in {url}: {missing()}")

    def test_order_passes_through_grpc_and_kafka(self):
        """The order is confirmed over gRPC and its event reaches analytics over Kafka."""
        before = processed_orders("successful")
        status, response = send_order(order(2))
        self.assertEqual(status, 200, response)
        self.assertEqual(response["status"], "CONFIRMED")
        self.assertEqual(response["total_amount"], 1598.0)
        self.assertEqual(len(response["confirmed_items"]), 1)
        self.assertTrue(response["confirmed_items"][0]["reserved"])
        self.assert_messages(ORDER, {
            ("datasource", "Process Order"): 1,
            ("datasink", "Process Order Item"): 1,
            ("datasink", "Order Processed"): 1,
        }, DELIVERY_TIMEOUT)
        self.assert_messages(INVENTORY, {("datasource", "Process Order Item"): 1}, DELIVERY_TIMEOUT)
        self.assert_messages(ANALYTICS, {("datasource", "Order Processed"): 1}, DELIVERY_TIMEOUT)
        self.wait_until(
            lambda: processed_orders("successful") > before, DELIVERY_TIMEOUT, "analytics did not count the order"
        )

    def test_order_without_stock_is_not_confirmed(self):
        before = processed_orders("unsuccessful")
        status, response = send_order(order(1_000_000))
        self.assertEqual(status, 200, response)
        self.assertEqual(response["status"], "PARTIALLY_CONFIRMED")
        self.assertFalse(response["confirmed_items"][0].get("reserved", False))
        self.assertEqual(response["confirmed_items"][0]["status"], "OUT_OF_STOCK")
        self.wait_until(
            lambda: processed_orders("unsuccessful") > before, DELIVERY_TIMEOUT, "analytics did not count the order"
        )

    def test_invalid_order_is_rejected(self):
        for body in (b"invalid", {"customer_id": "customer-1", "items": []}, order(0)):
            with self.subTest(body=body):
                self.assertEqual(send_order(body)[0], 400)

    def test_local_analytics_reaches_its_sinks(self):
        # A sink also checks the value it receives, see its function.
        self.assert_messages(ANALYTICS, {
            ("datasource", "Analytics Orders"): 2,
            ("datasource", "Analytics Payments"): 2,
            ("datasource", "Analytics Shipments"): 2,
            ("datasource", "Cycle Analytics Input"): 1,
            ("datasource", "Substream Analytics Input"): 1,
            ("datasink", "Cycle Analytics Result"): 1,
            ("datasink", "High Value Analytics"): 1,
            ("datasink", "Standard Analytics"): 1,
            ("datasink", "Joined Analytics"): 2,
            ("datasink", "Substream Analytics Result"): 1,
        }, DELIVERY_TIMEOUT)

    def test_schedules_run_temporal_jobs(self):
        self.assert_messages(ANALYTICS, {("datasource", "Analytics Schedule"): 1}, SCHEDULE_TIMEOUT)
        self.assert_messages(AUTOMATION, {
            ("datasource", "Local Schedule"): 1,
            ("datasink", "Activity Job"): 1,
            ("datasink", "Workflow Job"): 1,
            ("datasink", "Fan-Out Workflow Job"): 1,
            ("datasource", "Activity Job"): 1,
            ("datasource", "Sequential Activity A"): 1,
            ("datasource", "Sequential Activity B"): 1,
            ("datasource", "Fan-Out Activity A"): 1,
            ("datasource", "Fan-Out Activity B"): 1,
            ("datasource", "Fan-Out Activity C"): 1,
            ("datasource", "Temporal Activity Schedule"): 1,
        }, SCHEDULE_TIMEOUT)
        # A Workflow is replayed, so it has no counters: ask Temporal instead.
        workflows = {
            f"temporal.endpoint.{name}.workflow.v1"
            for name in ("workflow_job", "fan_out_workflow_job", "temporal_workflow_schedule")
        }
        self.wait_until(
            lambda: workflows <= completed_workflows(),
            SCHEDULE_TIMEOUT,
            lambda: f"Workflows did not complete: {workflows - completed_workflows()}",
        )


if __name__ == "__main__":
    unittest.main()
