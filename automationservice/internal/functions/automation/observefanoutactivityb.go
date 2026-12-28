package automation

import (
	"context"

	runtimecfg "github.com/gorundebug/servicelib/runtime/config"

	"github.com/gorundebug/servicelib/runtime"
	"github.com/gorundebug/servicelib/runtime/environment"
	"github.com/gorundebug/servicelib/transformation"
)

var _ transformation.MapFunction[string, string] = (*ObserveFanoutActivityB)(nil)

// ObserveFanoutActivityB has this behaviour:
//
// Pass the result of the Activity B fan-out branch through unchanged.
type ObserveFanoutActivityB struct{}

func (f *ObserveFanoutActivityB) Map(ctx context.Context, _ runtime.Stream, value string, out runtime.Collect[string]) {
	out.Out(ctx, value)
}

// ObserveFanoutActivityBDependencies contains application-owned dependencies for this maker.
type ObserveFanoutActivityBDependencies struct{}

// MakeObserveFanoutActivityB is instantiated once at application startup via its maker function.
// The returned instance has no built-in synchronization. Protect shared
// mutable state accessed by its handlers with external synchronization.
func MakeObserveFanoutActivityB(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ObserveFanoutActivityBDependencies) (*ObserveFanoutActivityB, error) {
	return &ObserveFanoutActivityB{}, nil
}
