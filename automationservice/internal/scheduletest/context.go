// Package scheduletest provides real SDK stream metadata for mapping-only tests.
// Native endpoint lifecycle/correlation is tested independently in the SDK.
package scheduletest

import (
	"context"
	"errors"
	"reflect"
	"testing"

	"github.com/gorundebug/servicelib/operators"
	"github.com/gorundebug/servicelib/runtime"
	"github.com/gorundebug/servicelib/runtime/config"
	"github.com/gorundebug/servicelib/runtime/environment/log"
	"github.com/gorundebug/servicelib/runtime/environment/metrics"
	"github.com/gorundebug/servicelib/runtime/environment/tracing"
	"github.com/gorundebug/servicelib/runtime/serde"
)

type graphConfig struct {
	input config.InputStreamConfig
}

func (*graphConfig) GetServices() []*config.ServiceConfig {
	return []*config.ServiceConfig{
		{
			ID:   1,
			Name: "schedule-mapping-test",
		},
	}
}

func (c *graphConfig) GetStreams() []config.StreamConfig {
	return []config.StreamConfig{&c.input}
}
func (*graphConfig) GetDataConnectors() []config.DataConnectorConfig { return nil }
func (*graphConfig) GetEndpoints() []config.EndpointConfig           { return nil }
func (*graphConfig) GetPools() []*config.PoolConfig                  { return nil }
func (*graphConfig) GetLinks() []*config.LinkConfig                  { return nil }
func (*graphConfig) GetModules() []*config.ModuleConfig              { return nil }
func (*graphConfig) GetTypes() []*config.TypeConfig                  { return nil }
func (*graphConfig) GetProperty(string) interface{}                  { return nil }
func (*graphConfig) ApplyEnvironment() error                         { return nil }

type environment struct{ runtime.ServiceApp }

func (*environment) Metrics() metrics.Metrics {
	return (metrics.NoopMetricsEngine{}).Metrics()
}
func (*environment) Tracing() tracing.Tracing { return nil }
func (*environment) Log() log.Logger          { return log.NoopLogger{} }
func (*environment) GetSerde(reflect.Type) (serde.Serializer, error) {
	return nil, errors.New("mapping tests use local values, not serialization")
}

func NewContext[R any](t *testing.T, collect runtime.Collect[string]) runtime.StreamContext[string, R, error] {
	t.Helper()
	cfg := &graphConfig{
		input: config.InputStreamConfig{
			ID:        1,
			Name:      "Schedule Mapping",
			IdService: 1,
		},
	}
	rc, err := config.NewRuntimeConfig(cfg)
	if err != nil {
		t.Fatal(err)
	}
	env := &environment{}
	if err := env.InitIsolatedGraphRuntime(rc, env, 1); err != nil {
		t.Fatal(err)
	}
	stream, err := operators.MakeInputStream[string, R, error](&cfg.input, env)
	if err != nil {
		t.Fatal(err)
	}
	return runtime.MakeStreamContext[string, R, error](
		stream,
		nil, // Mapping-only test: no graph result connection.
		collect,
		runtime.CollectFunc[error](func(_ context.Context, err error) {
			t.Errorf("unexpected schedule error: %v", err)
		}),
	)
}
