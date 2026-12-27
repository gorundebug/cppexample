package activity

import (
	"context"
	"fmt"

	runtimecfg "github.com/gorundebug/servicelib/runtime/config"

	"github.com/gorundebug/servicelib/datasource"
	datasourceendpoint "github.com/gorundebug/servicelib/datasource/temporal"
	"github.com/gorundebug/servicelib/runtime"
	"github.com/gorundebug/servicelib/runtime/environment"
)

var _ runtime.ScheduleEndpointFunction[TemporalActivityScheduleSourceHandlerState, string, string, error] = (*TemporalActivityScheduleSource)(nil)

func MakeEndpointConsumerTemporalActivityScheduleSource[T, R, E any](
	stream runtime.TypedInputStream[T, R, E],
	function runtime.ScheduleEndpointFunction[TemporalActivityScheduleSourceHandlerState, T, R, E],
) (runtime.Consumer[T], error) {
	return datasource.TemporalScheduleEndpointConsumer(stream, function)
}

// TemporalActivityScheduleSource converts a scheduler trigger into zero or more values for the
// existing typed input stream.
type TemporalActivityScheduleSource struct{}

// TemporalActivityScheduleSourceHandlerState owns resources for one schedule invocation, never shared mutable state.
type TemporalActivityScheduleSourceHandlerState struct{}

// BeginRequest can read settings through the supplied stream configuration.
// Acquire per-invocation resources here and release them in EndRequest.
// A rejected BeginRequest must release resources acquired before its error.
func (f *TemporalActivityScheduleSource) BeginRequest(
	ctx context.Context,
	sc datasourceendpoint.StreamContext[string, string, error],
) (context.Context, TemporalActivityScheduleSourceHandlerState, error) {
	_ = sc
	return ctx, TemporalActivityScheduleSourceHandlerState{}, nil
}

// Create an Activity job message identifying the durable scheduled firing.
func (f *TemporalActivityScheduleSource) ConsumeMessage(
	ctx context.Context,
	sc datasourceendpoint.StreamContext[string, string, error],
	state TemporalActivityScheduleSourceHandlerState,
	trigger runtime.ScheduleTrigger,
) error {
	_ = runtime.DurableCallHeartbeat(ctx, "scheduled:"+trigger.TriggerID)
	sc.Collect(ctx, fmt.Sprintf("scheduled-activity:%s:%s", trigger.ScheduleID, trigger.TriggerID))
	return nil
}

// EndRequest follows the correlated result/error/cancellation when a result
// is bound. Without a result it completes submission, NOT downstream work.
func (f *TemporalActivityScheduleSource) EndRequest(
	_ context.Context,
	_ datasourceendpoint.StreamContext[string, string, error],
	_ error,
	_ TemporalActivityScheduleSourceHandlerState,
) {
}

// TemporalActivityScheduleSourceDependencies contains additional application-owned capabilities.
type TemporalActivityScheduleSourceDependencies struct{}

// MakeTemporalActivityScheduleSource constructs the endpoint function once during service startup.
func MakeTemporalActivityScheduleSource(
	_ context.Context, _ *runtimecfg.TemporalEndpointConfig,
	_ environment.ServiceEnvironment,
	_ *TemporalActivityScheduleSourceDependencies,
) (*TemporalActivityScheduleSource, error) {
	return &TemporalActivityScheduleSource{}, nil
}
