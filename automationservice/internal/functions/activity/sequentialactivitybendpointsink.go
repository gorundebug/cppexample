package activity

import (
	"context"

	runtimecfg "github.com/gorundebug/servicelib/runtime/config"

	temporalsink "github.com/gorundebug/servicelib/datasink/temporal"
	"github.com/gorundebug/servicelib/runtime"
	"github.com/gorundebug/servicelib/runtime/environment"
)

var _ temporalsink.EndpointHandler[SequentialActivityBEndpointSinkHandlerState, string] = (*SequentialActivityBEndpointSink)(nil)

type SequentialActivityBEndpointSinkHandlerState struct{}

// SequentialActivityBEndpointSink has this behaviour:
//
// Run sequential Activity B on the result of Activity A and return its result.
// Use the stream ID as the job identity and pass the job through unchanged.
type SequentialActivityBEndpointSink struct{}

func (ep *SequentialActivityBEndpointSink) GetMessageID(ctx context.Context, _ runtime.Stream, _ SequentialActivityBEndpointSinkHandlerState, _ string) string {
	if id, ok := runtime.StreamIdFromContext(ctx); ok {
		return id.GetID()
	}
	return ""
}

func (ep *SequentialActivityBEndpointSink) BeginRequest(ctx context.Context, _ runtime.Stream) (context.Context, SequentialActivityBEndpointSinkHandlerState, error) {
	return ctx, SequentialActivityBEndpointSinkHandlerState{}, nil
}

func (ep *SequentialActivityBEndpointSink) EndRequest(_ context.Context, _ runtime.Stream, _ error, _ SequentialActivityBEndpointSinkHandlerState) {
}

type SequentialActivityBEndpointSinkDependencies struct{}

func MakeSequentialActivityBEndpointSink(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *SequentialActivityBEndpointSinkDependencies) (*SequentialActivityBEndpointSink, error) {
	return &SequentialActivityBEndpointSink{}, nil
}
