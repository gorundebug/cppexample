package automation

import (
	"context"

	runtimecfg "github.com/gorundebug/servicelib/runtime/config"

	"github.com/gorundebug/servicelib/runtime"
	"github.com/gorundebug/servicelib/runtime/environment"
	"github.com/gorundebug/servicelib/transformation"
)

var _ transformation.MapFunction[string, string] = (*ProcessFanoutActivityC)(nil)

// ProcessFanoutActivityC has this behaviour:
//
// Return the job prefixed with fanout:c: as the result of Activity C.
type ProcessFanoutActivityC struct{}

func (f *ProcessFanoutActivityC) Map(ctx context.Context, _ runtime.Stream, value string, out runtime.Collect[string]) {
	out.Out(ctx, "fanout:c:"+value)
}

// ProcessFanoutActivityCDependencies contains application-owned dependencies for this maker.
type ProcessFanoutActivityCDependencies struct{}

// MakeProcessFanoutActivityC is instantiated once at application startup via its maker function.
// The returned instance has no built-in synchronization. Protect shared
// mutable state accessed by its handlers with external synchronization.
func MakeProcessFanoutActivityC(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ProcessFanoutActivityCDependencies) (*ProcessFanoutActivityC, error) {
	return &ProcessFanoutActivityC{}, nil
}
