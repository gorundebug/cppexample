package automation

import (
	"context"
	"strings"

	runtimecfg "github.com/gorundebug/servicelib/runtime/config"

	"github.com/gorundebug/servicelib/runtime"
	"github.com/gorundebug/servicelib/runtime/environment"
	"github.com/gorundebug/servicelib/transformation"
)

var _ transformation.MapFunction[string, string] = (*ProcessWorkflowJob)(nil)

// ProcessWorkflowJob has this behaviour:
//
// Continue the Workflow as new once with the job prefixed with continued: and then return the job without this
// prefix, prefixed with workflow:processed:
type ProcessWorkflowJob struct{}

func (f *ProcessWorkflowJob) Map(ctx context.Context, _ runtime.Stream, value string, out runtime.Collect[string]) {
	const continuedPrefix = "continued:"
	if !strings.Contains(value, continuedPrefix) {
		runtime.TemporalContinueAsNew(ctx, continuedPrefix+value)
	}
	out.Out(ctx, "workflow:processed:"+strings.Replace(value, continuedPrefix, "", 1))
}

// ProcessWorkflowJobDependencies contains application-owned dependencies for this maker.
type ProcessWorkflowJobDependencies struct{}

// MakeProcessWorkflowJob is instantiated once at application startup via its maker function.
// The returned instance has no built-in synchronization. Protect shared
// mutable state accessed by its handlers with external synchronization.
func MakeProcessWorkflowJob(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ProcessWorkflowJobDependencies) (*ProcessWorkflowJob, error) {
	return &ProcessWorkflowJob{}, nil
}
