package activity

import (
	"context"
	"errors"
	"testing"

	"github.com/gorundebug/cppexample-automationservice/internal/scheduletest"

	"github.com/stretchr/testify/require"

	"github.com/gorundebug/servicelib/runtime"
)

func TestTemporalActivityScheduleSourceLifecycle(t *testing.T) {
	function := &TemporalActivityScheduleSource{}
	var collected []string
	out := runtime.CollectFunc[string](func(_ context.Context, value string) {
		collected = append(collected, value)
	})
	trigger := runtime.ScheduleTrigger{ScheduleID: "activity-schedule", TriggerID: "trigger-1"}

	var heartbeats []any
	ctx := runtime.WithDurableCallContext(t.Context(), runtime.NewDurableCallContext("activity-1", func(_ context.Context, value any) error {
		heartbeats = append(heartbeats, value)
		return nil
	}, nil))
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

	require.Equal(t, []any{"scheduled:trigger-1"}, heartbeats)
	require.Equal(t, []string{"scheduled-activity:activity-schedule:trigger-1"}, collected)
}

func TestTemporalActivityScheduleSourceHeartbeatFailureStopsTheJob(t *testing.T) {
	failure := errors.New("activity cancelled")
	ctx := runtime.WithDurableCallContext(t.Context(), runtime.NewDurableCallContext("activity-1", func(context.Context, any) error {
		return failure
	}, nil))
	sc := scheduletest.NewContext[string](t, runtime.CollectFunc[string](func(context.Context, string) {
		t.Fatal("a failed heartbeat must not create a job")
	}))
	err := (&TemporalActivityScheduleSource{}).ConsumeMessage(ctx, sc, TemporalActivityScheduleSourceHandlerState{}, runtime.ScheduleTrigger{TriggerID: "trigger-1"})
	require.ErrorIs(t, err, failure)
}
