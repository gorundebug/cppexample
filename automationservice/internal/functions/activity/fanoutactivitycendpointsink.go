package activity

import (
	"context"

	runtimecfg "github.com/gorundebug/servicelib/runtime/config"

	temporalsink "github.com/gorundebug/servicelib/datasink/temporal"
	"github.com/gorundebug/servicelib/runtime"
	"github.com/gorundebug/servicelib/runtime/environment"
)

var _ temporalsink.EndpointHandler[FanoutActivityCEndpointSinkHandlerState, string] = (*FanoutActivityCEndpointSink)(nil)

type FanoutActivityCEndpointSinkHandlerState struct{}

// FanoutActivityCEndpointSink has this behaviour:
//
// Run Activity C for its fan-out branch and return its result.
// Use the stream ID as the job identity and pass the job through unchanged.
type FanoutActivityCEndpointSink struct{}

func (ep *FanoutActivityCEndpointSink) GetMessageID(ctx context.Context, _ runtime.Stream, _ FanoutActivityCEndpointSinkHandlerState, _ string) string {
	if id, ok := runtime.StreamIdFromContext(ctx); ok {
		return id.GetID()
	}
	return ""
}

func (ep *FanoutActivityCEndpointSink) BeginRequest(ctx context.Context, _ runtime.Stream) (context.Context, FanoutActivityCEndpointSinkHandlerState, error) {
	return ctx, FanoutActivityCEndpointSinkHandlerState{}, nil
}

func (ep *FanoutActivityCEndpointSink) EndRequest(_ context.Context, _ runtime.Stream, _ error, _ FanoutActivityCEndpointSinkHandlerState) {
}

type FanoutActivityCEndpointSinkDependencies struct{}

func MakeFanoutActivityCEndpointSink(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *FanoutActivityCEndpointSinkDependencies) (*FanoutActivityCEndpointSink, error) {
	return &FanoutActivityCEndpointSink{}, nil
}
