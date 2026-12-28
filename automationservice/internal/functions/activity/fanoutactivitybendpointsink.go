package activity

import (
	"context"

	runtimecfg "github.com/gorundebug/servicelib/runtime/config"

	temporalsink "github.com/gorundebug/servicelib/datasink/temporal"
	"github.com/gorundebug/servicelib/runtime"
	"github.com/gorundebug/servicelib/runtime/environment"
)

var _ temporalsink.EndpointHandler[FanoutActivityBEndpointSinkHandlerState, string] = (*FanoutActivityBEndpointSink)(nil)

type FanoutActivityBEndpointSinkHandlerState struct{}

// FanoutActivityBEndpointSink has this behaviour:
//
// Run Activity B for its fan-out branch and return its result.
// Use the stream ID as the job identity and pass the job through unchanged.
type FanoutActivityBEndpointSink struct{}

func (ep *FanoutActivityBEndpointSink) GetMessageID(ctx context.Context, _ runtime.Stream, _ FanoutActivityBEndpointSinkHandlerState, _ string) string {
	if id, ok := runtime.StreamIdFromContext(ctx); ok {
		return id.GetID()
	}
	return ""
}

func (ep *FanoutActivityBEndpointSink) BeginRequest(ctx context.Context, _ runtime.Stream) (context.Context, FanoutActivityBEndpointSinkHandlerState, error) {
	return ctx, FanoutActivityBEndpointSinkHandlerState{}, nil
}

func (ep *FanoutActivityBEndpointSink) EndRequest(_ context.Context, _ runtime.Stream, _ error, _ FanoutActivityBEndpointSinkHandlerState) {
}

type FanoutActivityBEndpointSinkDependencies struct{}

func MakeFanoutActivityBEndpointSink(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *FanoutActivityBEndpointSinkDependencies) (*FanoutActivityBEndpointSink, error) {
	return &FanoutActivityBEndpointSink{}, nil
}
