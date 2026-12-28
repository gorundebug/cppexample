package automation

import (
	"context"

	runtimecfg "github.com/gorundebug/servicelib/runtime/config"

	"github.com/gorundebug/servicelib/runtime"
	"github.com/gorundebug/servicelib/runtime/environment"
	"github.com/gorundebug/servicelib/transformation"
)

var _ transformation.MapFunction[string, string] = (*ObserveWorkflowResult)(nil)

// ObserveWorkflowResult has this behaviour:
//
// Preserve the result returned through the on-demand Workflow endpoint.
type ObserveWorkflowResult struct{}

func (f *ObserveWorkflowResult) Map(ctx context.Context, _ runtime.Stream, value string, out runtime.Collect[string]) {
	out.Out(ctx, value)
}

// ObserveWorkflowResultDependencies contains application-owned dependencies for this maker.
type ObserveWorkflowResultDependencies struct{}

// MakeObserveWorkflowResult is instantiated once at application startup via its maker function.
// The returned instance has no built-in synchronization. Protect shared
// mutable state accessed by its handlers with external synchronization.
func MakeObserveWorkflowResult(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ObserveWorkflowResultDependencies) (*ObserveWorkflowResult, error) {
	return &ObserveWorkflowResult{}, nil
}
