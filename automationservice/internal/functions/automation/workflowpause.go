package automation

import (
	"context"
	"time"

	"github.com/gorundebug/servicelib/runtime"
	runtimecfg "github.com/gorundebug/servicelib/runtime/config"
	"github.com/gorundebug/servicelib/runtime/environment"
	"github.com/gorundebug/servicelib/transformation"
)

var _ transformation.DelayFunction[string] = (*WorkflowPause)(nil)

// WorkflowPause
type WorkflowPause struct{}

func (f *WorkflowPause) Duration(_ context.Context, stream runtime.Stream, value string) time.Duration {
	//TODO: Need to be implemented
	// Use the same Delay contract backed by the Temporal Workflow timer.

	// Runtime invariant: Delay streams always have *runtimecfg.DelayStreamConfig.
	// Therefore the type assertion cannot fail.
	cfg := stream.GetConfig().(*runtimecfg.DelayStreamConfig)
	return time.Duration(cfg.Duration) * time.Millisecond
}

func (f *WorkflowPause) DelayError(_ context.Context, _ runtime.Stream, _ string, _ error, _ runtime.Collect[string]) {
	//TODO: Need to be implemented — decide whether to re-emit the value or drop it
}

// MakeWorkflowPause is instantiated once at application startup via its maker function.
// Fields of this struct are not protected by any synchronization — do not use
// shared mutable state here without external synchronization.
type WorkflowPauseDependencies struct{}

func MakeWorkflowPause(ctx context.Context, cfg *runtimecfg.DelayStreamConfig, env environment.ServiceEnvironment, _ *WorkflowPauseDependencies) (*WorkflowPause, error) {
	return &WorkflowPause{}, nil
}
