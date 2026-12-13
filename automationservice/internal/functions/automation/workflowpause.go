package automation

import (
	"context"
	"fmt"
	"sync/atomic"
	"time"

	"github.com/gorundebug/servicelib/runtime"
	runtimecfg "github.com/gorundebug/servicelib/runtime/config"
	"github.com/gorundebug/servicelib/runtime/environment"
	"github.com/gorundebug/servicelib/transformation"
)

var _ transformation.DelayFunction[string] = (*WorkflowPause)(nil)

// WorkflowPause
type WorkflowPause struct {
	durationMillis atomic.Int64
}

func (f *WorkflowPause) Duration(_ context.Context, _ runtime.Stream, value string) time.Duration {
	//TODO: Need to be implemented
	// Use the same Delay contract backed by the Temporal Workflow timer.

	return time.Duration(f.durationMillis.Load()) * time.Millisecond
}

func (f *WorkflowPause) DelayError(_ context.Context, _ runtime.Stream, _ string, _ error, _ runtime.Collect[string]) {
	//TODO: Need to be implemented — decide whether to re-emit the value or drop it
}

// MakeWorkflowPause creates a separate instance for each node at application startup.
// Duration updates are synchronized with concurrent requests.
type WorkflowPauseDependencies struct{}

func MakeWorkflowPause(ctx context.Context, cfg *runtimecfg.DelayStreamConfig, env environment.ServiceEnvironment, _ *WorkflowPauseDependencies) (*WorkflowPause, error) {
	f := &WorkflowPause{}
	f.durationMillis.Store(int64(cfg.Duration))
	streamID := cfg.ID
	parseDuration := func(snapshot *runtimecfg.RuntimeConfig) (int64, error) {
		updated, ok := snapshot.GetStreamConfigByID(streamID).(*runtimecfg.DelayStreamConfig)
		if !ok {
			return 0, fmt.Errorf("delay stream %d missing or changed type", streamID)
		}
		return int64(updated.Duration), nil
	}
	env.RegisterConfigListener(environment.ConfigListenerFuncs{
		Verify: func(snapshot *runtimecfg.RuntimeConfig) error { _, err := parseDuration(snapshot); return err },
		Apply: func(snapshot *runtimecfg.RuntimeConfig) {
			duration, err := parseDuration(snapshot)
			if err != nil {
				panic(fmt.Errorf("ApplyConfig: verified config failed parsing: %w", err))
			}
			f.durationMillis.Store(duration)
		},
	})
	return f, nil
}
