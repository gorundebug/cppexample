package activity

import (
	"context"

	runtimecfg "github.com/gorundebug/servicelib/runtime/config"

	temporalsink "github.com/gorundebug/servicelib/datasink/temporal"
	"github.com/gorundebug/servicelib/runtime"
	"github.com/gorundebug/servicelib/runtime/environment"
)

var _ temporalsink.EndpointHandler[FanoutActivityAEndpointSinkHandlerState, string] = (*FanoutActivityAEndpointSink)(nil)

type FanoutActivityAEndpointSinkHandlerState struct{}

// FanoutActivityAEndpointSink has this behaviour:
//
// Run Activity A before the Workflow splits into two branches and return its result.
// Use the stream ID as the job identity and pass the job through unchanged.
type FanoutActivityAEndpointSink struct{}

func (ep *FanoutActivityAEndpointSink) GetMessageID(ctx context.Context, _ runtime.Stream, _ FanoutActivityAEndpointSinkHandlerState, _ string) string {
	if id, ok := runtime.StreamIdFromContext(ctx); ok {
		return id.GetID()
	}
	return ""
}

func (ep *FanoutActivityAEndpointSink) BeginRequest(ctx context.Context, _ runtime.Stream) (context.Context, FanoutActivityAEndpointSinkHandlerState, error) {
	return ctx, FanoutActivityAEndpointSinkHandlerState{}, nil
}

func (ep *FanoutActivityAEndpointSink) EndRequest(_ context.Context, _ runtime.Stream, _ error, _ FanoutActivityAEndpointSinkHandlerState) {
}

type FanoutActivityAEndpointSinkDependencies struct{}

func MakeFanoutActivityAEndpointSink(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *FanoutActivityAEndpointSinkDependencies) (*FanoutActivityAEndpointSink, error) {
	return &FanoutActivityAEndpointSink{}, nil
}
