package automation

import (
	"context"
	"testing"

	"github.com/stretchr/testify/assert"

	"github.com/gorundebug/servicelib/runtime"
)

// Return the visible result of one scheduled Activity execution.

func TestProcessScheduledActivity_Map(t *testing.T) {
	f := &ProcessScheduledActivity{}
	var collected []string
	var heartbeats []any
	out := runtime.CollectFunc[string](func(_ context.Context, v string) {
		collected = append(collected, v)
	})
	durable := runtime.NewDurableCallContext("activity-1", func(_ context.Context, value any) error {
		heartbeats = append(heartbeats, value)
		return nil
	}, nil)
	ctx := runtime.WithDurableCallContext(context.Background(), durable)
	f.Map(ctx, nil, "scheduled-activity:schedule-1:trigger-1", out)
	assert.Equal(t, []any{"processing:scheduled-activity:schedule-1:trigger-1"}, heartbeats)
	assert.Equal(t, []string{"activity:processed:scheduled-activity:schedule-1:trigger-1"}, collected)
}
