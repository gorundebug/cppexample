package activity

import (
	"context"

	runtimecfg "github.com/gorundebug/servicelib/runtime/config"

	temporalsink "github.com/gorundebug/servicelib/datasink/temporal"
	"github.com/gorundebug/servicelib/runtime"
	"github.com/gorundebug/servicelib/runtime/environment"
)

var _ temporalsink.EndpointHandler[ActivityJobEndpointSinkHandlerState, string] = (*ActivityJobEndpointSink)(nil)

type ActivityJobEndpointSinkHandlerState struct{}

// ActivityJobEndpointSink has this behaviour:
//
// Run one automation job as an on-demand Temporal Activity and return its result.
// Use the stream ID as the job identity and pass the job through unchanged.
type ActivityJobEndpointSink struct{}

func (ep *ActivityJobEndpointSink) GetMessageID(ctx context.Context, _ runtime.Stream, _ ActivityJobEndpointSinkHandlerState, _ string) string {
	if id, ok := runtime.StreamIdFromContext(ctx); ok {
		return id.GetID()
	}
	return ""
}

func (ep *ActivityJobEndpointSink) BeginRequest(ctx context.Context, _ runtime.Stream) (context.Context, ActivityJobEndpointSinkHandlerState, error) {
	return ctx, ActivityJobEndpointSinkHandlerState{}, nil
}

func (ep *ActivityJobEndpointSink) EndRequest(_ context.Context, _ runtime.Stream, _ error, _ ActivityJobEndpointSinkHandlerState) {
}

type ActivityJobEndpointSinkDependencies struct{}

func MakeActivityJobEndpointSink(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *ActivityJobEndpointSinkDependencies) (*ActivityJobEndpointSink, error) {
	return &ActivityJobEndpointSink{}, nil
}
