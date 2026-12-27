package automation

import (
	"context"
	"testing"

	"github.com/gorundebug/servicelib/runtime"
	"github.com/stretchr/testify/require"
)

func TestProcessFanoutActivityB_Map(t *testing.T) {
	ctx := context.Background()
	var collected []string
	out := runtime.CollectFunc[string](func(actualCtx context.Context, result string) {
		require.Equal(t, ctx, actualCtx)
		collected = append(collected, result)
	})
	(&ProcessFanoutActivityB{}).Map(ctx, nil, "job-1", out)
	require.Equal(t, []string{"fanout:b:job-1"}, collected)
}
