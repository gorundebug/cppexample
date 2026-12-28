package automation

import (
	"context"
	"testing"
	"time"

	"github.com/stretchr/testify/assert"
	"github.com/stretchr/testify/require"

	"github.com/gorundebug/servicelib/runtime"
	runtimecfg "github.com/gorundebug/servicelib/runtime/config"
	"github.com/gorundebug/servicelib/runtime/environment"
	"github.com/gorundebug/servicelib/runtime/environment/log"
)

// Apply the ordinary local Delay while processing an on-demand Temporal Activity.

type delayListenerEnvironment struct {
	environment.ServiceEnvironment
	listeners []environment.ConfigListener
	logger    errorLogger
}

func (e *delayListenerEnvironment) Log() log.Logger { return &e.logger }

// errorLogger records the errors passed to Error.
type errorLogger struct {
	log.NoopLogger
	errors []error
}

func (l *errorLogger) Error(_ context.Context, _ string, fields ...log.Field) {
	for _, field := range fields {
		if err := field.ErrorVal(); err != nil {
			l.errors = append(l.errors, err)
		}
	}
}

func (e *delayListenerEnvironment) RegisterConfigListener(listener environment.ConfigListener) {
	e.listeners = append(e.listeners, listener)
}

func TestActivityPause_Duration(t *testing.T) {
	f, err := MakeActivityPause(t.Context(), &runtimecfg.DelayStreamConfig{
		ID:       1,
		Duration: 25,
	}, &delayListenerEnvironment{}, nil)
	assert.NoError(t, err)
	result := f.Duration(t.Context(), nil, "job")
	assert.Equal(t, 25*time.Millisecond, result)
}

func TestActivityPause_DelayError(t *testing.T) {
	env := &delayListenerEnvironment{}
	f, err := MakeActivityPause(t.Context(), &runtimecfg.DelayStreamConfig{
		ID: 1,
	}, env, nil)
	require.NoError(t, err)
	// The value is dropped, but the cause of the failure is logged.
	f.DelayError(t.Context(), nil, "job", context.DeadlineExceeded, runtime.CollectFunc[string](func(context.Context, string) {
		t.Fatal("a failed delay must drop the value")
	}))
	require.Len(t, env.logger.errors, 1)
	require.ErrorIs(t, env.logger.errors[0], context.DeadlineExceeded)
}
