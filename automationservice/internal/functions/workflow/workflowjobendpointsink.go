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

// WorkflowJobEndpointSink controls application identity and lifecycle for submissions to the
// symmetric Temporal endpoint. Serialization and retries remain framework-owned.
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
