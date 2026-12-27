package activity

import (
	"context"

	runtimecfg "github.com/gorundebug/servicelib/runtime/config"

	temporalsource "github.com/gorundebug/servicelib/datasource/temporal"
	"github.com/gorundebug/servicelib/runtime/environment"
)

var _ temporalsource.EndpointHandler[FanoutActivityAEndpointSourceHandlerState, string, string, string, error] = (*FanoutActivityAEndpointSource)(nil)

type FanoutActivityAEndpointSourceHandlerState struct{}

// FanoutActivityAEndpointSource handles one value acquired from the Temporal endpoint before it
// enters the ordinary runtime graph.
type FanoutActivityAEndpointSource struct{}

func (ep *FanoutActivityAEndpointSource) BeginRequest(ctx context.Context, _ temporalsource.StreamContext[string, string, error]) (context.Context, FanoutActivityAEndpointSourceHandlerState, error) {
	return ctx, FanoutActivityAEndpointSourceHandlerState{}, nil
}

func (ep *FanoutActivityAEndpointSource) ConsumeMessage(ctx context.Context, sc temporalsource.StreamContext[string, string, error], _ FanoutActivityAEndpointSourceHandlerState, value string) error {
	sc.Collect(ctx, value)
	return nil
}

func (ep *FanoutActivityAEndpointSource) EndRequest(_ context.Context, _ temporalsource.StreamContext[string, string, error], _ error, _ FanoutActivityAEndpointSourceHandlerState) {
}

type FanoutActivityAEndpointSourceDependencies struct{}

func MakeFanoutActivityAEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *FanoutActivityAEndpointSourceDependencies) (*FanoutActivityAEndpointSource, error) {
	return &FanoutActivityAEndpointSource{}, nil
}
