package automation

import (
	"context"

	runtimecfg "github.com/gorundebug/servicelib/runtime/config"

	"github.com/gorundebug/servicelib/runtime"
	"github.com/gorundebug/servicelib/runtime/environment"
	"github.com/gorundebug/servicelib/transformation"
)

var _ transformation.MapFunction[string, string] = (*ProcessFanoutActivityB)(nil)

// ProcessFanoutActivityB has this behaviour:
//
// Return the job prefixed with fanout:b: as the result of Activity B.
type ProcessFanoutActivityB struct{}

func (f *ProcessFanoutActivityB) Map(ctx context.Context, _ runtime.Stream, value string, out runtime.Collect[string]) {
	out.Out(ctx, "fanout:b:"+value)
}

// ProcessFanoutActivityBDependencies contains application-owned dependencies for this maker.
type ProcessFanoutActivityBDependencies struct{}

// MakeProcessFanoutActivityB is instantiated once at application startup via its maker function.
// The returned instance has no built-in synchronization. Protect shared
// mutable state accessed by its handlers with external synchronization.
func MakeProcessFanoutActivityB(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ProcessFanoutActivityBDependencies) (*ProcessFanoutActivityB, error) {
	return &ProcessFanoutActivityB{}, nil
}
