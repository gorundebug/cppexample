package workflow

import (
	"context"
	"fmt"

	runtimecfg "github.com/gorundebug/servicelib/runtime/config"

	"github.com/gorundebug/servicelib/datasource"
	datasourceendpoint "github.com/gorundebug/servicelib/datasource/temporal"
	"github.com/gorundebug/servicelib/runtime"
	"github.com/gorundebug/servicelib/runtime/environment"
)

var _ runtime.ScheduleEndpointFunction[TemporalWorkflowScheduleSourceHandlerState, string, string, error] = (*TemporalWorkflowScheduleSource)(nil)

func MakeEndpointConsumerTemporalWorkflowScheduleSource[T, R, E any](
	stream runtime.TypedInputStream[T, R, E],
	function runtime.ScheduleEndpointFunction[TemporalWorkflowScheduleSourceHandlerState, T, R, E],
) (runtime.Consumer[T], error) {
	return datasource.TemporalScheduleEndpointConsumer(stream, function)
}

// TemporalWorkflowScheduleSource has this behaviour:
//
// Create a job message for the durable scheduled firing: scheduled-workflow, the schedule ID and the trigger ID,
// joined by colons.
type TemporalWorkflowScheduleSource struct{}

// TemporalWorkflowScheduleSourceHandlerState owns resources for one schedule invocation, never shared mutable state.
type TemporalWorkflowScheduleSourceHandlerState struct{}

// BeginRequest can read settings through the supplied stream configuration.
// Acquire per-invocation resources here and release them in EndRequest.
// A rejected BeginRequest must release resources acquired before its error.
func (f *TemporalWorkflowScheduleSource) BeginRequest(
	ctx context.Context,
	sc datasourceendpoint.StreamContext[string, string, error],
) (context.Context, TemporalWorkflowScheduleSourceHandlerState, error) {
	_ = sc
	return ctx, TemporalWorkflowScheduleSourceHandlerState{}, nil
}

// Create a Workflow job message identifying the durable scheduled firing.
func (f *TemporalWorkflowScheduleSource) ConsumeMessage(
	ctx context.Context,
	sc datasourceendpoint.StreamContext[string, string, error],
	state TemporalWorkflowScheduleSourceHandlerState,
	trigger runtime.ScheduleTrigger,
) error {
	sc.Collect(ctx, fmt.Sprintf("scheduled-workflow:%s:%s", trigger.ScheduleID, trigger.TriggerID))
	return nil
}

// EndRequest follows the correlated result/error/cancellation when a result
// is bound. Without a result it completes submission, NOT downstream work.
func (f *TemporalWorkflowScheduleSource) EndRequest(
	_ context.Context,
	_ datasourceendpoint.StreamContext[string, string, error],
	_ error,
	_ TemporalWorkflowScheduleSourceHandlerState,
) {
}

// TemporalWorkflowScheduleSourceDependencies contains additional application-owned capabilities.
type TemporalWorkflowScheduleSourceDependencies struct{}

// MakeTemporalWorkflowScheduleSource constructs the endpoint function once during service startup.
func MakeTemporalWorkflowScheduleSource(
	_ context.Context, _ *runtimecfg.TemporalEndpointConfig,
	_ environment.ServiceEnvironment,
	_ *TemporalWorkflowScheduleSourceDependencies,
) (*TemporalWorkflowScheduleSource, error) {
	return &TemporalWorkflowScheduleSource{}, nil
}
