package activity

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

func checkEndpointSource[S any, H source.EndpointHandler[S, string, string, string, error], D any](t *testing.T, makeHandler func(context.Context, *cfg.TemporalEndpointConfig, environment.ServiceEnvironment, *D) (H, error)) {
	t.Helper()
	ctx := runtime.WithStreamId(t.Context(), "job-42")
	var values []string
	sc := scheduletest.NewContext[string](t, runtime.CollectFunc[string](func(actual context.Context, value string) {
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
	t.Run("ActivityJobEndpointSource", func(t *testing.T) {
		checkEndpointSource[ActivityJobEndpointSourceHandlerState](t, MakeActivityJobEndpointSource)
	})
	t.Run("ActivityJobEndpointSink", func(t *testing.T) {
		checkEndpointSink[ActivityJobEndpointSinkHandlerState](t, MakeActivityJobEndpointSink)
	})
	t.Run("FanoutActivityAEndpointSource", func(t *testing.T) {
		checkEndpointSource[FanoutActivityAEndpointSourceHandlerState](t, MakeFanoutActivityAEndpointSource)
	})
	t.Run("FanoutActivityAEndpointSink", func(t *testing.T) {
		checkEndpointSink[FanoutActivityAEndpointSinkHandlerState](t, MakeFanoutActivityAEndpointSink)
	})
	t.Run("FanoutActivityBEndpointSource", func(t *testing.T) {
		checkEndpointSource[FanoutActivityBEndpointSourceHandlerState](t, MakeFanoutActivityBEndpointSource)
	})
	t.Run("FanoutActivityBEndpointSink", func(t *testing.T) {
		checkEndpointSink[FanoutActivityBEndpointSinkHandlerState](t, MakeFanoutActivityBEndpointSink)
	})
	t.Run("FanoutActivityCEndpointSource", func(t *testing.T) {
		checkEndpointSource[FanoutActivityCEndpointSourceHandlerState](t, MakeFanoutActivityCEndpointSource)
	})
	t.Run("FanoutActivityCEndpointSink", func(t *testing.T) {
		checkEndpointSink[FanoutActivityCEndpointSinkHandlerState](t, MakeFanoutActivityCEndpointSink)
	})
	t.Run("SequentialActivityAEndpointSource", func(t *testing.T) {
		checkEndpointSource[SequentialActivityAEndpointSourceHandlerState](t, MakeSequentialActivityAEndpointSource)
	})
	t.Run("SequentialActivityAEndpointSink", func(t *testing.T) {
		checkEndpointSink[SequentialActivityAEndpointSinkHandlerState](t, MakeSequentialActivityAEndpointSink)
	})
	t.Run("SequentialActivityBEndpointSource", func(t *testing.T) {
		checkEndpointSource[SequentialActivityBEndpointSourceHandlerState](t, MakeSequentialActivityBEndpointSource)
	})
	t.Run("SequentialActivityBEndpointSink", func(t *testing.T) {
		checkEndpointSink[SequentialActivityBEndpointSinkHandlerState](t, MakeSequentialActivityBEndpointSink)
	})
}
