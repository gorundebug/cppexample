package workflow

import (
	"context"

	runtimecfg "github.com/gorundebug/servicelib/runtime/config"

	temporalsink "github.com/gorundebug/servicelib/datasink/temporal"
	"github.com/gorundebug/servicelib/runtime"
	"github.com/gorundebug/servicelib/runtime/environment"
)

var _ temporalsink.EndpointHandler[WorkflowJobEndpointSinkHandlerState, string] = (*WorkflowJobEndpointSink)(nil)

type WorkflowJobEndpointSinkHandlerState struct{}

// WorkflowJobEndpointSink has this behaviour:
//
// Run one automation job as an on-demand Temporal Workflow and return its result.
// Use the stream ID as the job identity and pass the job through unchanged.
type WorkflowJobEndpointSink struct{}

func (ep *WorkflowJobEndpointSink) GetMessageID(ctx context.Context, _ runtime.Stream, _ WorkflowJobEndpointSinkHandlerState, _ string) string {
	if id, ok := runtime.StreamIdFromContext(ctx); ok {
		return id.GetID()
	}
	return ""
}

func (ep *WorkflowJobEndpointSink) BeginRequest(ctx context.Context, _ runtime.Stream) (context.Context, WorkflowJobEndpointSinkHandlerState, error) {
	return ctx, WorkflowJobEndpointSinkHandlerState{}, nil
}

func (ep *WorkflowJobEndpointSink) EndRequest(_ context.Context, _ runtime.Stream, _ error, _ WorkflowJobEndpointSinkHandlerState) {
}

type WorkflowJobEndpointSinkDependencies struct{}

func MakeWorkflowJobEndpointSink(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *WorkflowJobEndpointSinkDependencies) (*WorkflowJobEndpointSink, error) {
	return &WorkflowJobEndpointSink{}, nil
}
