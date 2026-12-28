package automation

import (
	"context"
	"fmt"
	"sync/atomic"
	"time"

	"github.com/gorundebug/servicelib/runtime"
	runtimecfg "github.com/gorundebug/servicelib/runtime/config"
	"github.com/gorundebug/servicelib/runtime/environment"
	"github.com/gorundebug/servicelib/runtime/environment/log"
	"github.com/gorundebug/servicelib/transformation"
)

var _ transformation.DelayFunction[string] = (*ScheduledWorkflowPause)(nil)

// ScheduledWorkflowPause has this behaviour:
//
// Use the official Temporal Workflow timer for a scheduled Workflow.
type ScheduledWorkflowPause struct {
	durationMillis atomic.Int64
	logger         log.Logger
}

func (f *ScheduledWorkflowPause) Duration(_ context.Context, _ runtime.Stream, value string) time.Duration {
	return time.Duration(f.durationMillis.Load()) * time.Millisecond
}

func (f *ScheduledWorkflowPause) DelayError(ctx context.Context, _ runtime.Stream, _ string, err error, _ runtime.Collect[string]) {
	// The value is dropped: its delay did not complete.
	f.logger.Error(ctx, "ScheduledWorkflowPause delay failed", log.Err(err))
}

// ScheduledWorkflowPauseDependencies contains application-owned dependencies for this maker.
type ScheduledWorkflowPauseDependencies struct{}

// MakeScheduledWorkflowPause creates a separate instance for each node at application startup.
// Duration updates are synchronized with concurrent requests.
func MakeScheduledWorkflowPause(ctx context.Context, cfg *runtimecfg.DelayStreamConfig, env environment.ServiceEnvironment, _ *ScheduledWorkflowPauseDependencies) (*ScheduledWorkflowPause, error) {
	f := &ScheduledWorkflowPause{
		logger: env.Log(),
	}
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
