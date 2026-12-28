package automation

import (
	"context"

	runtimecfg "github.com/gorundebug/servicelib/runtime/config"

	"github.com/gorundebug/servicelib/runtime"
	"github.com/gorundebug/servicelib/runtime/environment"
	"github.com/gorundebug/servicelib/transformation"
)

var _ transformation.MapFunction[string, string] = (*ProcessFanoutActivityA)(nil)

// ProcessFanoutActivityA has this behaviour:
//
// Return the job prefixed with fanout:a: before the Workflow splits into two branches.
type ProcessFanoutActivityA struct{}

func (f *ProcessFanoutActivityA) Map(ctx context.Context, _ runtime.Stream, value string, out runtime.Collect[string]) {
	out.Out(ctx, "fanout:a:"+value)
}

// ProcessFanoutActivityADependencies contains application-owned dependencies for this maker.
type ProcessFanoutActivityADependencies struct{}

// MakeProcessFanoutActivityA is instantiated once at application startup via its maker function.
// The returned instance has no built-in synchronization. Protect shared
// mutable state accessed by its handlers with external synchronization.
func MakeProcessFanoutActivityA(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ProcessFanoutActivityADependencies) (*ProcessFanoutActivityA, error) {
	return &ProcessFanoutActivityA{}, nil
}
