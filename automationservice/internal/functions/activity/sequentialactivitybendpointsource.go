package activity

import (
	"context"

	runtimecfg "github.com/gorundebug/servicelib/runtime/config"

	temporalsource "github.com/gorundebug/servicelib/datasource/temporal"
	"github.com/gorundebug/servicelib/runtime/environment"
)

var _ temporalsource.EndpointHandler[SequentialActivityBEndpointSourceHandlerState, string, string, string, error] = (*SequentialActivityBEndpointSource)(nil)

type SequentialActivityBEndpointSourceHandlerState struct{}

// SequentialActivityBEndpointSource has this behaviour:
//
// Run sequential Activity B on the result of Activity A and return its result.
// Use the stream ID as the job identity and pass the job through unchanged.
type SequentialActivityBEndpointSource struct{}

func (ep *SequentialActivityBEndpointSource) BeginRequest(ctx context.Context, _ temporalsource.StreamContext[string, string, error]) (context.Context, SequentialActivityBEndpointSourceHandlerState, error) {
	return ctx, SequentialActivityBEndpointSourceHandlerState{}, nil
}

func (ep *SequentialActivityBEndpointSource) ConsumeMessage(ctx context.Context, sc temporalsource.StreamContext[string, string, error], _ SequentialActivityBEndpointSourceHandlerState, value string) error {
	sc.Collect(ctx, value)
	return nil
}

func (ep *SequentialActivityBEndpointSource) EndRequest(_ context.Context, _ temporalsource.StreamContext[string, string, error], _ error, _ SequentialActivityBEndpointSourceHandlerState) {
}

type SequentialActivityBEndpointSourceDependencies struct{}

func MakeSequentialActivityBEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *SequentialActivityBEndpointSourceDependencies) (*SequentialActivityBEndpointSource, error) {
	return &SequentialActivityBEndpointSource{}, nil
}
