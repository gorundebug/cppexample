package activity

import (
	"context"

	runtimecfg "github.com/gorundebug/servicelib/runtime/config"

	temporalsource "github.com/gorundebug/servicelib/datasource/temporal"
	"github.com/gorundebug/servicelib/runtime/environment"
)

var _ temporalsource.EndpointHandler[FanoutActivityBEndpointSourceHandlerState, string, string, string, error] = (*FanoutActivityBEndpointSource)(nil)

type FanoutActivityBEndpointSourceHandlerState struct{}

// FanoutActivityBEndpointSource has this behaviour:
//
// Run Activity B for its fan-out branch and return its result.
// Use the stream ID as the job identity and pass the job through unchanged.
type FanoutActivityBEndpointSource struct{}

func (ep *FanoutActivityBEndpointSource) BeginRequest(ctx context.Context, _ temporalsource.StreamContext[string, string, error]) (context.Context, FanoutActivityBEndpointSourceHandlerState, error) {
	return ctx, FanoutActivityBEndpointSourceHandlerState{}, nil
}

func (ep *FanoutActivityBEndpointSource) ConsumeMessage(ctx context.Context, sc temporalsource.StreamContext[string, string, error], _ FanoutActivityBEndpointSourceHandlerState, value string) error {
	sc.Collect(ctx, value)
	return nil
}

func (ep *FanoutActivityBEndpointSource) EndRequest(_ context.Context, _ temporalsource.StreamContext[string, string, error], _ error, _ FanoutActivityBEndpointSourceHandlerState) {
}

type FanoutActivityBEndpointSourceDependencies struct{}

func MakeFanoutActivityBEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *FanoutActivityBEndpointSourceDependencies) (*FanoutActivityBEndpointSource, error) {
	return &FanoutActivityBEndpointSource{}, nil
}
