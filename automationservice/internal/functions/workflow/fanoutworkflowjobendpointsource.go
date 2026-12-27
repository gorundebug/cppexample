package workflow

import (
	"context"

	runtimecfg "github.com/gorundebug/servicelib/runtime/config"

	temporalsource "github.com/gorundebug/servicelib/datasource/temporal"
	"github.com/gorundebug/servicelib/runtime/environment"
)

var _ temporalsource.EndpointHandler[FanoutWorkflowJobEndpointSourceHandlerState, string, string, any, error] = (*FanoutWorkflowJobEndpointSource)(nil)

type FanoutWorkflowJobEndpointSourceHandlerState struct{}

// FanoutWorkflowJobEndpointSource handles one value acquired from the Temporal endpoint before it
// enters the ordinary runtime graph.
type FanoutWorkflowJobEndpointSource struct{}

func (ep *FanoutWorkflowJobEndpointSource) BeginRequest(ctx context.Context, _ temporalsource.StreamContext[string, any, error]) (context.Context, FanoutWorkflowJobEndpointSourceHandlerState, error) {
	return ctx, FanoutWorkflowJobEndpointSourceHandlerState{}, nil
}

func (ep *FanoutWorkflowJobEndpointSource) ConsumeMessage(ctx context.Context, sc temporalsource.StreamContext[string, any, error], _ FanoutWorkflowJobEndpointSourceHandlerState, value string) error {
	sc.Collect(ctx, value)
	return nil
}

func (ep *FanoutWorkflowJobEndpointSource) EndRequest(_ context.Context, _ temporalsource.StreamContext[string, any, error], _ error, _ FanoutWorkflowJobEndpointSourceHandlerState) {
}

type FanoutWorkflowJobEndpointSourceDependencies struct{}

func MakeFanoutWorkflowJobEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *FanoutWorkflowJobEndpointSourceDependencies) (*FanoutWorkflowJobEndpointSource, error) {
	return &FanoutWorkflowJobEndpointSource{}, nil
}
