package cron

import (
	"context"
	"testing"

	"github.com/gorundebug/cppexample-automationservice/internal/scheduletest"

	"github.com/stretchr/testify/assert"

	"github.com/gorundebug/servicelib/runtime"
)

func TestLocalScheduleSourceLifecycle(t *testing.T) {
	function := &LocalScheduleSource{}
	var collected []string
	out := runtime.CollectFunc[string](func(_ context.Context, value string) {
		collected = append(collected, value)
	})
	trigger := runtime.ScheduleTrigger{ScheduleID: "local-cleanup", TriggerID: "trigger-1"}

	ctx := t.Context()
	sc := scheduletest.NewContext[any](t, out)
	work, state, err := function.BeginRequest(ctx, sc)
	if err != nil {
		t.Fatal(err)
	}
	err = function.ConsumeMessage(work, sc, state, trigger)
	function.EndRequest(work, sc, err, state)
	if err != nil {
		t.Fatal(err)
	}

	assert.Equal(t, []string{"local:local-cleanup:trigger-1"}, collected)
}
