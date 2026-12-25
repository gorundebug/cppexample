package workflow

import (
	"context"
	"testing"

	"github.com/gorundebug/cppexample-automationservice/internal/scheduletest"

	"github.com/stretchr/testify/require"

	"github.com/gorundebug/servicelib/runtime"
)

func TestTemporalWorkflowScheduleSourceLifecycle(t *testing.T) {
	function := &TemporalWorkflowScheduleSource{}
	var collected []string
	out := runtime.CollectFunc[string](func(_ context.Context, value string) {
		collected = append(collected, value)
	})
	trigger := runtime.ScheduleTrigger{ScheduleID: "workflow-schedule", TriggerID: "trigger-2"}

	ctx := t.Context()
	sc := scheduletest.NewContext[string](t, out)
	work, state, err := function.BeginRequest(ctx, sc)
	if err != nil {
		t.Fatal(err)
	}
	err = function.ConsumeMessage(work, sc, state, trigger)
	function.EndRequest(work, sc, err, state)
	if err != nil {
		t.Fatal(err)
	}

	require.Equal(t, []string{"scheduled-workflow:workflow-schedule:trigger-2"}, collected)
}
