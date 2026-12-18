package automation

import (
	"context"
	"testing"
	"time"

	"github.com/stretchr/testify/assert"

	runtimecfg "github.com/gorundebug/servicelib/runtime/config"
)

// Apply the ordinary local Delay inside an Activity started by Temporal Schedule.

func TestScheduledActivityPause_Duration(t *testing.T) {
	f, err := MakeScheduledActivityPause(t.Context(), &runtimecfg.DelayStreamConfig{
		ID:       1,
		Duration: 30,
	}, &delayListenerEnvironment{}, nil)
	assert.NoError(t, err)
	result := f.Duration(t.Context(), nil, "job")
	assert.Equal(t, 30*time.Millisecond, result)
}

func TestScheduledActivityPause_DelayError(t *testing.T) {
	f := &ScheduledActivityPause{}
	f.DelayError(context.Background(), nil, "job", context.DeadlineExceeded, nil)
}
