# Research: sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/internal/errorhandler/errorhandler.go

Source group: `group-037447-7f6aacf648d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/internal/errorhandler/errorhandler.go`

### Purpose
Implements OpenTelemetry’s internal **global error handler** mechanism without importing other OTel packages (to avoid import cycles). It provides a default logger-backed handler and controlled global override behavior.

### Important symbols and configuration
- `type ErrorHandler interface { Handle(error) }`  
  Core contract for irrecoverable/internal OTel errors.
- `type ErrDelegator struct { delegate atomic.Pointer[ErrorHandler] }`  
  Default handler wrapper. If `delegate` is set, forwards to it; otherwise logs with `log.Print`.
- `func (d *ErrDelegator) Handle(err error)`  
  Runtime behavior: delegate if configured, else STDERR logging.
- `func (d *ErrDelegator) setDelegate(eh ErrorHandler)`  
  Stores delegate atomically.
- `var globalErrorHandler = defaultErrorHandler()` (`*atomic.Value`)  
  Holds current global handler in `errorHandlerHolder`.
- `var delegateErrorHandlerOnce sync.Once`  
  Ensures delegation wiring from the default delegator occurs only once.
- `GetErrorHandler()`  
  Returns current global handler.
- `SetErrorHandler(h ErrorHandler)`  
  Sets global handler; first call also rewires previously returned default delegator instances to forward to `h`.
- Self-delegation guard in `SetErrorHandler`  
  Prevents configuring default `ErrDelegator` to delegate to itself and logs warning.

### Dependencies
- Standard library only: `errors`, `log`, `sync`, `sync/atomic`.
- No external/OpenTelemetry package dependencies by design.

### Integration role
This is foundational internal infra used across OTel components to report non-recoverable errors consistently. The delegation strategy preserves behavior for earlier handler references:
- Pre-override callers holding default delegator instances can still route to the first custom handler.
- Later global replacements update `GetErrorHandler()` results but do not retroactively rewire old instances (explicitly documented behavior).

### Risks and edge cases
- **Non-intuitive multi-set behavior:** only first `SetErrorHandler` affects prior delegator instances; subsequent sets may cause mixed routing depending on who cached which handler.
- **Potential nil handler usage:** no explicit nil guard for `SetErrorHandler(nil)`; storing nil interface as handler could panic on `Handle` if invoked via nil concrete target.
- **Atomic pointer to interface pattern:** safe here but subtle; maintainers must preserve interface/value semantics carefully.
- **Logging fallback only:** default behavior logs, no buffering/retry/metrics.

### Study notes
- `atomic.Value` + wrapper struct (`errorHandlerHolder`) avoids type instability issues when storing interfaces atomically.
- `sync.Once` is central to “first override rewires defaults” contract.
- vendored location suggests downstream project (`skopeo`) inherits this exact OTel error-routing behavior.

