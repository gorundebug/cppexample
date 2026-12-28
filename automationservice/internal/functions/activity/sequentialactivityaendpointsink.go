package activity

import (
	"context"

	runtimecfg "github.com/gorundebug/servicelib/runtime/config"

	temporalsink "github.com/gorundebug/servicelib/datasink/temporal"
	"github.com/gorundebug/servicelib/runtime"
	"github.com/gorundebug/servicelib/runtime/environment"
)

var _ temporalsink.EndpointHandler[SequentialActivityAEndpointSinkHandlerState, string] = (*SequentialActivityAEndpointSink)(nil)

type SequentialActivityAEndpointSinkHandlerState struct{}

// SequentialActivityAEndpointSink has this behaviour:
//
// Run sequential Activity A for one Workflow job and return its result.
// Use the stream ID as the job identity and pass the job through unchanged.
type SequentialActivityAEndpointSink struct{}

func (ep *SequentialActivityAEndpointSink) GetMessageID(ctx context.Context, _ runtime.Stream, _ SequentialActivityAEndpointSinkHandlerState, _ string) string {
	if id, ok := runtime.StreamIdFromContext(ctx); ok {
		return id.GetID()
	}
	return ""
}

func (ep *SequentialActivityAEndpointSink) BeginRequest(ctx context.Context, _ runtime.Stream) (context.Context, SequentialActivityAEndpointSinkHandlerState, error) {
	return ctx, SequentialActivityAEndpointSinkHandlerState{}, nil
}

func (ep *SequentialActivityAEndpointSink) EndRequest(_ context.Context, _ runtime.Stream, _ error, _ SequentialActivityAEndpointSinkHandlerState) {
}

type SequentialActivityAEndpointSinkDependencies struct{}

func MakeSequentialActivityAEndpointSink(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *SequentialActivityAEndpointSinkDependencies) (*SequentialActivityAEndpointSink, error) {
	return &SequentialActivityAEndpointSink{}, nil
}
