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

func (f *ProcessScheduledWorkflow) Map(ctx context.Context, _ runtime.Stream, value string, out runtime.Collect[string]) {
	out.Out(ctx, "workflow:processed:"+value)
}

// ProcessScheduledWorkflowDependencies contains application-owned dependencies for this maker.
type ProcessScheduledWorkflowDependencies struct{}

// MakeProcessScheduledWorkflow is instantiated once at application startup via its maker function.
// Fields of this struct are not protected by any synchronization — do not use
// shared mutable state here without external synchronization.
func MakeProcessScheduledWorkflow(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ProcessScheduledWorkflowDependencies) (*ProcessScheduledWorkflow, error) {
	return &ProcessScheduledWorkflow{}, nil
}
