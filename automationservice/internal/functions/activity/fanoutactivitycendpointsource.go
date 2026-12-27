package activity

import (
	"context"

	runtimecfg "github.com/gorundebug/servicelib/runtime/config"

	temporalsource "github.com/gorundebug/servicelib/datasource/temporal"
	"github.com/gorundebug/servicelib/runtime/environment"
)

var _ temporalsource.EndpointHandler[FanoutActivityCEndpointSourceHandlerState, string, string, string, error] = (*FanoutActivityCEndpointSource)(nil)

type FanoutActivityCEndpointSourceHandlerState struct{}

// FanoutActivityCEndpointSource handles one value acquired from the Temporal endpoint before it
// enters the ordinary runtime graph.
type FanoutActivityCEndpointSource struct{}

func (ep *FanoutActivityCEndpointSource) BeginRequest(ctx context.Context, _ temporalsource.StreamContext[string, string, error]) (context.Context, FanoutActivityCEndpointSourceHandlerState, error) {
	return ctx, FanoutActivityCEndpointSourceHandlerState{}, nil
}

func (ep *FanoutActivityCEndpointSource) ConsumeMessage(ctx context.Context, sc temporalsource.StreamContext[string, string, error], _ FanoutActivityCEndpointSourceHandlerState, value string) error {
	sc.Collect(ctx, value)
	return nil
}

func (ep *FanoutActivityCEndpointSource) EndRequest(_ context.Context, _ temporalsource.StreamContext[string, string, error], _ error, _ FanoutActivityCEndpointSourceHandlerState) {
}

type FanoutActivityCEndpointSourceDependencies struct{}

func MakeFanoutActivityCEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *FanoutActivityCEndpointSourceDependencies) (*FanoutActivityCEndpointSource, error) {
	return &FanoutActivityCEndpointSource{}, nil
}
