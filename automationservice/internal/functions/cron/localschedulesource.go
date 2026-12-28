package cron

import (
	"context"
	"fmt"

	runtimecfg "github.com/gorundebug/servicelib/runtime/config"

	"github.com/gorundebug/servicelib/datasource"
	datasourceendpoint "github.com/gorundebug/servicelib/datasource/cron"
	"github.com/gorundebug/servicelib/runtime"
	"github.com/gorundebug/servicelib/runtime/environment"
)

var _ runtime.ScheduleEndpointFunction[LocalScheduleSourceHandlerState, string, any, error] = (*LocalScheduleSource)(nil)

func MakeEndpointConsumerLocalScheduleSource[T, R, E any](
	stream runtime.TypedInputStream[T, R, E],
	function runtime.ScheduleEndpointFunction[LocalScheduleSourceHandlerState, T, R, E],
) (runtime.Consumer[T], error) {
	return datasource.GocronEndpointConsumer(stream, function)
}

// LocalScheduleSource has this behaviour:
//
// Create a job message for the local scheduled firing: the word local, the schedule ID and the trigger ID, joined by
// colons.
type LocalScheduleSource struct{}

// LocalScheduleSourceHandlerState owns resources for one schedule invocation, never shared mutable state.
type LocalScheduleSourceHandlerState struct{}

// BeginRequest can read settings through the supplied stream configuration.
// Acquire per-invocation resources here and release them in EndRequest.
// A rejected BeginRequest must release resources acquired before its error.
func (f *LocalScheduleSource) BeginRequest(
	ctx context.Context,
	sc datasourceendpoint.StreamContext[string, any, error],
) (context.Context, LocalScheduleSourceHandlerState, error) {
	_ = sc
	return ctx, LocalScheduleSourceHandlerState{}, nil
}

// Create a job message identifying the local scheduled firing.
func (f *LocalScheduleSource) ConsumeMessage(
	ctx context.Context,
	sc datasourceendpoint.StreamContext[string, any, error],
	state LocalScheduleSourceHandlerState,
	trigger runtime.ScheduleTrigger,
) error {
	sc.Collect(ctx, fmt.Sprintf("local:%s:%s", trigger.ScheduleID, trigger.TriggerID))
	return nil
}

// EndRequest follows the correlated result/error/cancellation when a result
// is bound. Without a result it completes submission, NOT downstream work.
func (f *LocalScheduleSource) EndRequest(
	_ context.Context,
	_ datasourceendpoint.StreamContext[string, any, error],
	_ error,
	_ LocalScheduleSourceHandlerState,
) {
}

// LocalScheduleSourceDependencies contains additional application-owned capabilities.
type LocalScheduleSourceDependencies struct{}

// MakeLocalScheduleSource constructs the endpoint function once during service startup.
func MakeLocalScheduleSource(
	_ context.Context, _ *runtimecfg.CronEndpointConfig,
	_ environment.ServiceEnvironment,
	_ *LocalScheduleSourceDependencies,
) (*LocalScheduleSource, error) {
	return &LocalScheduleSource{}, nil
}
