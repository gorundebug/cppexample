package automation

import (
	"context"
	runtimecfg "github.com/gorundebug/servicelib/runtime/config"

	"github.com/gorundebug/servicelib/runtime"
	"github.com/gorundebug/servicelib/runtime/environment"
	"github.com/gorundebug/servicelib/transformation"
)

var _ transformation.MapFunction[string, string] = (*ObserveFanoutActivityC)(nil)

// ObserveFanoutActivityC
type ObserveFanoutActivityC struct{}

func (f *ObserveFanoutActivityC) Map(ctx context.Context, _ runtime.Stream, value string, out runtime.Collect[string]) {
	out.Out(ctx, value)
}

// ObserveFanoutActivityCDependencies contains application-owned dependencies for this maker.
type ObserveFanoutActivityCDependencies struct{}

// MakeObserveFanoutActivityC is instantiated once at application startup via its maker function.
// Fields of this struct are not protected by any synchronization — do not use
// shared mutable state here without external synchronization.
func MakeObserveFanoutActivityC(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ObserveFanoutActivityCDependencies) (*ObserveFanoutActivityC, error) {
	return &ObserveFanoutActivityC{}, nil
}
