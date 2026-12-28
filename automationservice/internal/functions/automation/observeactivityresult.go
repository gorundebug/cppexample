package automation

import (
	"context"

	runtimecfg "github.com/gorundebug/servicelib/runtime/config"

	"github.com/gorundebug/servicelib/runtime"
	"github.com/gorundebug/servicelib/runtime/environment"
	"github.com/gorundebug/servicelib/transformation"
)

var _ transformation.MapFunction[string, string] = (*ObserveActivityResult)(nil)

// ObserveActivityResult has this behaviour:
//
// Preserve the result returned through the on-demand Activity endpoint.
type ObserveActivityResult struct{}

func (f *ObserveActivityResult) Map(ctx context.Context, _ runtime.Stream, value string, out runtime.Collect[string]) {
	out.Out(ctx, value)
}

// ObserveActivityResultDependencies contains application-owned dependencies for this maker.
type ObserveActivityResultDependencies struct{}

// MakeObserveActivityResult is instantiated once at application startup via its maker function.
// The returned instance has no built-in synchronization. Protect shared
// mutable state accessed by its handlers with external synchronization.
func MakeObserveActivityResult(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ObserveActivityResultDependencies) (*ObserveActivityResult, error) {
	return &ObserveActivityResult{}, nil
}
