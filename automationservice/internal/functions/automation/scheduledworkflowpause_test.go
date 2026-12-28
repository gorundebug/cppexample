package automation

import (
	"context"
	"testing"
	"time"

	"github.com/stretchr/testify/assert"
	"github.com/stretchr/testify/require"

	"github.com/gorundebug/servicelib/runtime"
	runtimecfg "github.com/gorundebug/servicelib/runtime/config"
)

// Use the official Temporal Workflow timer for a scheduled Workflow.

func TestScheduledWorkflowPause_Duration(t *testing.T) {
	f, err := MakeScheduledWorkflowPause(t.Context(), &runtimecfg.DelayStreamConfig{
		ID:       1,
		Duration: 35,
	}, &delayListenerEnvironment{}, nil)
	assert.NoError(t, err)
	result := f.Duration(t.Context(), nil, "job")
	assert.Equal(t, 35*time.Millisecond, result)
}

func TestScheduledWorkflowPause_DelayError(t *testing.T) {
	env := &delayListenerEnvironment{}
	f, err := MakeScheduledWorkflowPause(t.Context(), &runtimecfg.DelayStreamConfig{
		ID: 1,
	}, env, nil)
	require.NoError(t, err)
	// The value is dropped, but the cause of the failure is logged.
	f.DelayError(t.Context(), nil, "job", context.DeadlineExceeded, runtime.CollectFunc[string](func(context.Context, string) {
		t.Fatal("a failed delay must drop the value")
	}))
	require.Len(t, env.logger.errors, 1)
	require.ErrorIs(t, env.logger.errors[0], context.DeadlineExceeded)
}
