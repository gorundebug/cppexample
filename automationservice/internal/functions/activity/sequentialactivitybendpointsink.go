package activity

import (
	"context"

	runtimecfg "github.com/gorundebug/servicelib/runtime/config"

	temporalsink "github.com/gorundebug/servicelib/datasink/temporal"
	"github.com/gorundebug/servicelib/runtime"
	"github.com/gorundebug/servicelib/runtime/environment"
)

var _ temporalsink.EndpointHandler[SequentialActivityBEndpointSinkHandlerState, string] = (*SequentialActivityBEndpointSink)(nil)

type SequentialActivityBEndpointSinkHandlerState struct{}

// SequentialActivityBEndpointSink controls application identity and lifecycle for submissions to the
// symmetric Temporal endpoint. Serialization and retries remain framework-owned.
type SequentialActivityBEndpointSink struct{}

func (ep *SequentialActivityBEndpointSink) GetMessageID(ctx context.Context, _ runtime.Stream, _ SequentialActivityBEndpointSinkHandlerState, _ string) string {
	if id, ok := runtime.StreamIdFromContext(ctx); ok {
		return id.GetID()
	}
	return ""
}

func (ep *SequentialActivityBEndpointSink) BeginRequest(ctx context.Context, _ runtime.Stream) (context.Context, SequentialActivityBEndpointSinkHandlerState, error) {
	return ctx, SequentialActivityBEndpointSinkHandlerState{}, nil
}

func (ep *SequentialActivityBEndpointSink) EndRequest(_ context.Context, _ runtime.Stream, _ error, _ SequentialActivityBEndpointSinkHandlerState) {
}

type SequentialActivityBEndpointSinkDependencies struct{}

func MakeSequentialActivityBEndpointSink(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *SequentialActivityBEndpointSinkDependencies) (*SequentialActivityBEndpointSink, error) {
	return &SequentialActivityBEndpointSink{}, nil
}
