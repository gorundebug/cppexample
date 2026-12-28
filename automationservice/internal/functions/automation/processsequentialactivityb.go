package automation

import (
	"context"

	runtimecfg "github.com/gorundebug/servicelib/runtime/config"

	"github.com/gorundebug/servicelib/runtime"
	"github.com/gorundebug/servicelib/runtime/environment"
	"github.com/gorundebug/servicelib/transformation"
)

var _ transformation.MapFunction[string, string] = (*ProcessSequentialActivityB)(nil)

// ProcessSequentialActivityB has this behaviour:
//
// Return the job prefixed with sequential:b: as the result of Activity B.
type ProcessSequentialActivityB struct{}

func (f *ProcessSequentialActivityB) Map(ctx context.Context, _ runtime.Stream, value string, out runtime.Collect[string]) {
	out.Out(ctx, "sequential:b:"+value)
}

// ProcessSequentialActivityBDependencies contains application-owned dependencies for this maker.
type ProcessSequentialActivityBDependencies struct{}

// MakeProcessSequentialActivityB is instantiated once at application startup via its maker function.
// The returned instance has no built-in synchronization. Protect shared
// mutable state accessed by its handlers with external synchronization.
func MakeProcessSequentialActivityB(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ProcessSequentialActivityBDependencies) (*ProcessSequentialActivityB, error) {
	return &ProcessSequentialActivityB{}, nil
}
