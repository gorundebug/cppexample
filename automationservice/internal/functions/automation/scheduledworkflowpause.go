package automation

import (
	"context"
	"sync/atomic"
	"time"

	"github.com/gorundebug/servicelib/runtime"
	runtimecfg "github.com/gorundebug/servicelib/runtime/config"
	"github.com/gorundebug/servicelib/runtime/environment"
	"github.com/gorundebug/servicelib/transformation"
)

var _ transformation.DelayFunction[string] = (*ScheduledWorkflowPause)(nil)

// ScheduledWorkflowPause
type ScheduledWorkflowPause struct {
	durationMillis atomic.Int64
}

func (f *ScheduledWorkflowPause) Duration(_ context.Context, _ runtime.Stream, value string) time.Duration {
	//TODO: Need to be implemented
	// Use the official Temporal Workflow timer for a scheduled Workflow.

	return time.Duration(f.durationMillis.Load()) * time.Millisecond
}

func (f *ScheduledWorkflowPause) DelayError(_ context.Context, _ runtime.Stream, _ string, _ error, _ runtime.Collect[string]) {
	//TODO: Need to be implemented — decide whether to re-emit the value or drop it
}

// MakeScheduledWorkflowPause creates a separate instance for each node at application startup.
// Duration updates are synchronized with concurrent requests.
type ScheduledWorkflowPauseDependencies struct{}

func MakeScheduledWorkflowPause(ctx context.Context, cfg *runtimecfg.DelayStreamConfig, env environment.ServiceEnvironment, _ *ScheduledWorkflowPauseDependencies) (*ScheduledWorkflowPause, error) {
	f := &ScheduledWorkflowPause{}
	f.durationMillis.Store(int64(cfg.Duration))
	streamID := cfg.ID
	env.RegisterConfigListener(func(snapshot *runtimecfg.RuntimeConfig) {
		if updated, ok := snapshot.GetStreamConfigByID(streamID).(*runtimecfg.DelayStreamConfig); ok {
			f.durationMillis.Store(int64(updated.Duration))
		}
	})
	return f, nil
}
