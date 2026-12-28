package workflow

import (
	"context"

	runtimecfg "github.com/gorundebug/servicelib/runtime/config"

	temporalsource "github.com/gorundebug/servicelib/datasource/temporal"
	"github.com/gorundebug/servicelib/runtime/environment"
)

var _ temporalsource.EndpointHandler[WorkflowJobEndpointSourceHandlerState, string, string, string, error] = (*WorkflowJobEndpointSource)(nil)

type WorkflowJobEndpointSourceHandlerState struct{}

// WorkflowJobEndpointSource has this behaviour:
//
// Run one automation job as an on-demand Temporal Workflow and return its result.
// Use the stream ID as the job identity and pass the job through unchanged.
type WorkflowJobEndpointSource struct{}

func (ep *WorkflowJobEndpointSource) BeginRequest(ctx context.Context, _ temporalsource.StreamContext[string, string, error]) (context.Context, WorkflowJobEndpointSourceHandlerState, error) {
	return ctx, WorkflowJobEndpointSourceHandlerState{}, nil
}

func (ep *WorkflowJobEndpointSource) ConsumeMessage(ctx context.Context, sc temporalsource.StreamContext[string, string, error], _ WorkflowJobEndpointSourceHandlerState, value string) error {
	sc.Collect(ctx, value)
	return nil
}

func (ep *WorkflowJobEndpointSource) EndRequest(_ context.Context, _ temporalsource.StreamContext[string, string, error], _ error, _ WorkflowJobEndpointSourceHandlerState) {
}

type WorkflowJobEndpointSourceDependencies struct{}

func MakeWorkflowJobEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *WorkflowJobEndpointSourceDependencies) (*WorkflowJobEndpointSource, error) {
	return &WorkflowJobEndpointSource{}, nil
}
