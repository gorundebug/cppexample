package workflow

import (
	"context"

	runtimecfg "github.com/gorundebug/servicelib/runtime/config"

	temporalsink "github.com/gorundebug/servicelib/datasink/temporal"
	"github.com/gorundebug/servicelib/runtime"
	"github.com/gorundebug/servicelib/runtime/environment"
)

var _ temporalsink.EndpointHandler[FanoutWorkflowJobEndpointSinkHandlerState, string] = (*FanoutWorkflowJobEndpointSink)(nil)

type FanoutWorkflowJobEndpointSinkHandlerState struct{}

// FanoutWorkflowJobEndpointSink has this behaviour:
//
// Start one automation job as a fan-out Temporal Workflow, which returns no result.
// Use the stream ID as the job identity and pass the job through unchanged.
type FanoutWorkflowJobEndpointSink struct{}

func (ep *FanoutWorkflowJobEndpointSink) GetMessageID(ctx context.Context, _ runtime.Stream, _ FanoutWorkflowJobEndpointSinkHandlerState, _ string) string {
	if id, ok := runtime.StreamIdFromContext(ctx); ok {
		return id.GetID()
	}
	return ""
}

func (ep *FanoutWorkflowJobEndpointSink) BeginRequest(ctx context.Context, _ runtime.Stream) (context.Context, FanoutWorkflowJobEndpointSinkHandlerState, error) {
	return ctx, FanoutWorkflowJobEndpointSinkHandlerState{}, nil
}

func (ep *FanoutWorkflowJobEndpointSink) EndRequest(_ context.Context, _ runtime.Stream, _ error, _ FanoutWorkflowJobEndpointSinkHandlerState) {
}

type FanoutWorkflowJobEndpointSinkDependencies struct{}

func MakeFanoutWorkflowJobEndpointSink(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *FanoutWorkflowJobEndpointSinkDependencies) (*FanoutWorkflowJobEndpointSink, error) {
	return &FanoutWorkflowJobEndpointSink{}, nil
}
