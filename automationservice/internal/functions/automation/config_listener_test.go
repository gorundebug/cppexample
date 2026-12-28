package automation

import (
	"sync"
	"testing"
	"time"

	runtimecfg "github.com/gorundebug/servicelib/runtime/config"
	"github.com/gorundebug/servicelib/transformation"
	"github.com/stretchr/testify/require"

	appconfig "github.com/gorundebug/cppexample-automationservice/internal/config"
)

func TestPauseMakersObserveConfigurationReload(t *testing.T) {
	cfg := appconfig.MakeConfig()
	cfg.Streams.ActivityPause.Duration = 10
	cfg.Streams.WorkflowPause.Duration = 20
	cfg.Streams.ScheduledActivityPause.Duration = 30
	cfg.Streams.ScheduledWorkflowPause.Duration = 40
	env := &delayListenerEnvironment{}
	a, err := MakeActivityPause(t.Context(), &cfg.Streams.ActivityPause, env, nil)
	require.NoError(t, err)
	w, err := MakeWorkflowPause(t.Context(), &cfg.Streams.WorkflowPause, env, nil)
	require.NoError(t, err)
	sa, err := MakeScheduledActivityPause(t.Context(), &cfg.Streams.ScheduledActivityPause, env, nil)
	require.NoError(t, err)
	sw, err := MakeScheduledWorkflowPause(t.Context(), &cfg.Streams.ScheduledWorkflowPause, env, nil)
	require.NoError(t, err)
	functions := []transformation.DelayFunction[string]{a, w, sa, sw}
	for i, f := range functions {
		require.Equal(t, time.Duration((i+1)*10)*time.Millisecond, f.Duration(t.Context(), nil, "job"))
	}
	next := appconfig.MakeConfig()
	next.Streams.ActivityPause.Duration = 50
	next.Streams.WorkflowPause.Duration = 60
	next.Streams.ScheduledActivityPause.Duration = 70
	next.Streams.ScheduledWorkflowPause.Duration = 80
	snapshot, err := runtimecfg.NewRuntimeConfig(next)
	require.NoError(t, err)
	var readers sync.WaitGroup
	readers.Add(1)
	go func() {
		defer readers.Done()
		for range 1000 {
			for _, f := range functions {
				f.Duration(t.Context(), nil, "job")
			}
		}
	}()
	for _, listener := range env.listeners {
		require.NoError(t, listener.VerifyConfig(snapshot))
	}
	for _, listener := range env.listeners {
		listener.ApplyConfig(snapshot)
	}
	readers.Wait()
	for i, f := range functions {
		require.Equal(t, time.Duration((i+5)*10)*time.Millisecond, f.Duration(t.Context(), nil, "job"))
	}
}
