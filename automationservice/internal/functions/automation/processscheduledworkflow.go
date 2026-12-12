package automation

import (
	"context"
	runtimecfg "github.com/gorundebug/servicelib/runtime/config"

	"github.com/gorundebug/servicelib/runtime"
	"github.com/gorundebug/servicelib/runtime/environment"
	"github.com/gorundebug/servicelib/transformation"
)

var _ transformation.MapFunction[string, string] = (*ProcessScheduledWorkflow)(nil)

// ProcessScheduledWorkflow
type ProcessScheduledWorkflow struct{}

func (f *ProcessScheduledWorkflow) Map(_ context.Context, _ runtime.Stream, value string, out runtime.Collect[string]) {
	//TODO: Need to be implemented
	// Return the visible result of one scheduled Workflow execution.
}

// MakeProcessScheduledWorkflow is instantiated once at application startup via its maker function.
// Fields of this struct are not protected by any synchronization — do not use
// shared mutable state here without external synchronization.
type ProcessScheduledWorkflowDependencies struct{}

func MakeProcessScheduledWorkflow(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ProcessScheduledWorkflowDependencies) (*ProcessScheduledWorkflow, error) {
	return &ProcessScheduledWorkflow{}, nil
}
