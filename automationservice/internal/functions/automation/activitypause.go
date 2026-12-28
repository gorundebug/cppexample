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

var _ transformation.DelayFunction[string] = (*ActivityPause)(nil)

// ActivityPause has this behaviour:
//
// Apply the ordinary local Delay while processing an on-demand Temporal Activity.
type ActivityPause struct {
	durationMillis atomic.Int64
	logger         log.Logger
}

func (f *ActivityPause) Duration(_ context.Context, _ runtime.Stream, value string) time.Duration {
	return time.Duration(f.durationMillis.Load()) * time.Millisecond
}

func (f *ActivityPause) DelayError(ctx context.Context, _ runtime.Stream, _ string, err error, _ runtime.Collect[string]) {
	// The value is dropped: its delay did not complete.
	f.logger.Error(ctx, "ActivityPause delay failed", log.Err(err))
}

// ActivityPauseDependencies contains application-owned dependencies for this maker.
type ActivityPauseDependencies struct{}

// MakeActivityPause creates a separate instance for each node at application startup.
// Duration updates are synchronized with concurrent requests.
func MakeActivityPause(ctx context.Context, cfg *runtimecfg.DelayStreamConfig, env environment.ServiceEnvironment, _ *ActivityPauseDependencies) (*ActivityPause, error) {
	f := &ActivityPause{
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
