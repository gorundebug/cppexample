package activity

import (
	"context"

	runtimecfg "github.com/gorundebug/servicelib/runtime/config"

	temporalsink "github.com/gorundebug/servicelib/datasink/temporal"
	"github.com/gorundebug/servicelib/runtime"
	"github.com/gorundebug/servicelib/runtime/environment"
)

var _ temporalsink.EndpointHandler[FanoutActivityBEndpointSinkHandlerState, string] = (*FanoutActivityBEndpointSink)(nil)

type FanoutActivityBEndpointSinkHandlerState struct{}

// FanoutActivityBEndpointSink controls application identity and lifecycle for submissions to the
// symmetric Temporal endpoint. Serialization and retries remain framework-owned.
type FanoutActivityBEndpointSink struct{}

func (ep *FanoutActivityBEndpointSink) GetMessageID(ctx context.Context, _ runtime.Stream, _ FanoutActivityBEndpointSinkHandlerState, _ string) string {
	if id, ok := runtime.StreamIdFromContext(ctx); ok {
		return id.GetID()
	}
	return ""
}

func (ep *FanoutActivityBEndpointSink) BeginRequest(ctx context.Context, _ runtime.Stream) (context.Context, FanoutActivityBEndpointSinkHandlerState, error) {
	return ctx, FanoutActivityBEndpointSinkHandlerState{}, nil
}

func (ep *FanoutActivityBEndpointSink) EndRequest(_ context.Context, _ runtime.Stream, _ error, _ FanoutActivityBEndpointSinkHandlerState) {
}

type FanoutActivityBEndpointSinkDependencies struct{}

func MakeFanoutActivityBEndpointSink(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *FanoutActivityBEndpointSinkDependencies) (*FanoutActivityBEndpointSink, error) {
	return &FanoutActivityBEndpointSink{}, nil
}
