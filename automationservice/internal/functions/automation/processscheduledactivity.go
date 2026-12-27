package automation

import (
	"context"

	runtimecfg "github.com/gorundebug/servicelib/runtime/config"

	"github.com/gorundebug/servicelib/runtime"
	"github.com/gorundebug/servicelib/runtime/environment"
	"github.com/gorundebug/servicelib/transformation"
)

var _ transformation.MapFunction[string, string] = (*ProcessScheduledActivity)(nil)

// ProcessScheduledActivity
type ProcessScheduledActivity struct{}

func (f *ProcessScheduledActivity) Map(ctx context.Context, _ runtime.Stream, value string, out runtime.Collect[string]) {
	_ = runtime.DurableCallHeartbeat(ctx, "processing:"+value)
	out.Out(ctx, "activity:processed:"+value)
}

// ProcessScheduledActivityDependencies contains application-owned dependencies for this maker.
type ProcessScheduledActivityDependencies struct{}

// MakeProcessScheduledActivity is instantiated once at application startup via its maker function.
// The returned instance has no built-in synchronization. Protect shared
// mutable state accessed by its handlers with external synchronization.
func MakeProcessScheduledActivity(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ProcessScheduledActivityDependencies) (*ProcessScheduledActivity, error) {
	return &ProcessScheduledActivity{}, nil
}
