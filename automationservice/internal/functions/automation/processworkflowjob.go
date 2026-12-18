package automation

import (
	"context"
	runtimecfg "github.com/gorundebug/servicelib/runtime/config"
	"strings"

	"github.com/gorundebug/servicelib/runtime"
	"github.com/gorundebug/servicelib/runtime/environment"
	"github.com/gorundebug/servicelib/transformation"
)

var _ transformation.MapFunction[string, string] = (*ProcessWorkflowJob)(nil)

// ProcessWorkflowJob
type ProcessWorkflowJob struct{}

func (f *ProcessWorkflowJob) Map(ctx context.Context, _ runtime.Stream, value string, out runtime.Collect[string]) {
	const continuedPrefix = "continued:"
	if !strings.Contains(value, continuedPrefix) {
		runtime.TemporalContinueAsNew(ctx, continuedPrefix+value)
	}
	out.Out(ctx, "workflow:processed:"+strings.Replace(value, continuedPrefix, "", 1))
}

// MakeProcessWorkflowJob is instantiated once at application startup via its maker function.
// Fields of this struct are not protected by any synchronization — do not use
// shared mutable state here without external synchronization.
type ProcessWorkflowJobDependencies struct{}

func MakeProcessWorkflowJob(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ProcessWorkflowJobDependencies) (*ProcessWorkflowJob, error) {
	return &ProcessWorkflowJob{}, nil
}
