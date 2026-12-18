package automation

import (
	"context"
	"testing"
	"time"

	"github.com/stretchr/testify/assert"

	"github.com/gorundebug/servicelib/runtime"
	runtimecfg "github.com/gorundebug/servicelib/runtime/config"
	"github.com/gorundebug/servicelib/runtime/environment"
)

// Apply the ordinary local Delay while processing an on-demand Temporal Activity.

type delayListenerEnvironment struct {
	environment.ServiceEnvironment
	listeners []environment.ConfigListener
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
	f := &ActivityPause{}
	f.DelayError(context.Background(), nil, "job", context.DeadlineExceeded, runtime.CollectFunc[string](func(context.Context, string) {
		t.Fatal("delay error must drop the value")
	}))
}
