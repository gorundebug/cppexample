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

var _ transformation.DelayFunction[string] = (*WorkflowPause)(nil)

// WorkflowPause
type WorkflowPause struct {
	durationMillis atomic.Int64
}

func (f *WorkflowPause) Duration(_ context.Context, _ runtime.Stream, value string) time.Duration {
	//TODO: Need to be implemented
	// Use the same Delay contract backed by the Temporal Workflow timer.

	return time.Duration(f.durationMillis.Load()) * time.Millisecond
}

func (f *WorkflowPause) DelayError(_ context.Context, _ runtime.Stream, _ string, _ error, _ runtime.Collect[string]) {
	//TODO: Need to be implemented — decide whether to re-emit the value or drop it
}

// MakeWorkflowPause creates a separate instance for each node at application startup.
// Duration updates are synchronized with concurrent requests.
type WorkflowPauseDependencies struct{}

func MakeWorkflowPause(ctx context.Context, cfg *runtimecfg.DelayStreamConfig, env environment.ServiceEnvironment, _ *WorkflowPauseDependencies) (*WorkflowPause, error) {
	f := &WorkflowPause{}
	f.durationMillis.Store(int64(cfg.Duration))
	streamID := cfg.ID
	env.RegisterConfigListener(func(snapshot *runtimecfg.RuntimeConfig) {
		if updated, ok := snapshot.GetStreamConfigByID(streamID).(*runtimecfg.DelayStreamConfig); ok {
			f.durationMillis.Store(int64(updated.Duration))
		}
	})
	return f, nil
}
