package automation

import (
	"context"
	runtimecfg "github.com/gorundebug/servicelib/runtime/config"

	"github.com/gorundebug/servicelib/runtime"
	"github.com/gorundebug/servicelib/runtime/environment"
	"github.com/gorundebug/servicelib/transformation"
)

var _ transformation.MapFunction[string, string] = (*ProcessSequentialActivityA)(nil)

// ProcessSequentialActivityA
type ProcessSequentialActivityA struct{}

func (f *ProcessSequentialActivityA) Map(_ context.Context, _ runtime.Stream, value string, out runtime.Collect[string]) {
	//TODO: Need to be implemented
	// Return sequential Activity A's typed result to its Temporal sink.
}

// MakeProcessSequentialActivityA is instantiated once at application startup via its maker function.
// Fields of this struct are not protected by any synchronization — do not use
// shared mutable state here without external synchronization.
type ProcessSequentialActivityADependencies struct{}

func MakeProcessSequentialActivityA(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ProcessSequentialActivityADependencies) (*ProcessSequentialActivityA, error) {
	return &ProcessSequentialActivityA{}, nil
}
