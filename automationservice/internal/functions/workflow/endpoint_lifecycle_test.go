package workflow

import (
	"context"
	"errors"
	"testing"

	sink "github.com/gorundebug/servicelib/datasink/temporal"
	source "github.com/gorundebug/servicelib/datasource/temporal"
	"github.com/gorundebug/servicelib/runtime"
	cfg "github.com/gorundebug/servicelib/runtime/config"
	"github.com/gorundebug/servicelib/runtime/environment"
	"github.com/stretchr/testify/require"

	"github.com/gorundebug/cppexample-automationservice/internal/scheduletest"
)

func checkEndpointSource[S, R any, H source.EndpointHandler[S, string, string, R, error], D any](t *testing.T, makeHandler func(context.Context, *cfg.TemporalEndpointConfig, environment.ServiceEnvironment, *D) (H, error)) {
	t.Helper()
	ctx := runtime.WithStreamId(t.Context(), "job-42")
	var values []string
	sc := scheduletest.NewContext[R](t, runtime.CollectFunc[string](func(actual context.Context, value string) {
		require.Equal(t, ctx, actual)
		values = append(values, value)
	}))
	handler, err := makeHandler(ctx, &cfg.TemporalEndpointConfig{}, sc.Stream.GetEnvironment(), nil)
	require.NoError(t, err)
	work, state, err := handler.BeginRequest(ctx, sc)
	require.NoError(t, err)
	require.Equal(t, ctx, work)
	require.NoError(t, handler.ConsumeMessage(work, sc, state, "canonical-job"))
	handler.EndRequest(work, sc, nil, state)
	require.Equal(t, []string{"canonical-job"}, values)
	work, state, err = handler.BeginRequest(ctx, sc)
	require.NoError(t, err)
	handler.EndRequest(work, sc, errors.New("upstream failure"), state)
	require.Len(t, values, 1)
}

func checkEndpointSink[S any, H sink.EndpointHandler[S, string], D any](t *testing.T, makeHandler func(context.Context, *cfg.TemporalEndpointConfig, environment.ServiceEnvironment, *D) (H, error)) {
	t.Helper()
	ctx := runtime.WithStreamId(t.Context(), "job-42")
	sc := scheduletest.NewContext[string](t, runtime.CollectFunc[string](func(context.Context, string) { t.Fatal("unexpected output") }))
	handler, err := makeHandler(ctx, &cfg.TemporalEndpointConfig{}, sc.Stream.GetEnvironment(), nil)
	require.NoError(t, err)
	for _, failure := range []error{nil, errors.New("submission failed")} {
		work, state, err := handler.BeginRequest(ctx, sc.Stream)
		require.NoError(t, err)
		require.Equal(t, ctx, work)
		require.Equal(t, "job-42", handler.GetMessageID(work, sc.Stream, state, "canonical-job"))
		require.Empty(t, handler.GetMessageID(t.Context(), sc.Stream, state, "canonical-job"))
		handler.EndRequest(work, sc.Stream, failure, state)
	}
}

func TestTemporalEndpointsPreserveLifecycleAndIdentity(t *testing.T) {
	t.Run("WorkflowJobEndpointSource", func(t *testing.T) {
		checkEndpointSource[WorkflowJobEndpointSourceHandlerState, string](t, MakeWorkflowJobEndpointSource)
	})
	t.Run("WorkflowJobEndpointSink", func(t *testing.T) {
		checkEndpointSink[WorkflowJobEndpointSinkHandlerState](t, MakeWorkflowJobEndpointSink)
	})
	t.Run("FanoutWorkflowJobEndpointSource", func(t *testing.T) {
		checkEndpointSource[FanoutWorkflowJobEndpointSourceHandlerState, any](t, MakeFanoutWorkflowJobEndpointSource)
	})
	t.Run("FanoutWorkflowJobEndpointSink", func(t *testing.T) {
		checkEndpointSink[FanoutWorkflowJobEndpointSinkHandlerState](t, MakeFanoutWorkflowJobEndpointSink)
	})
}
