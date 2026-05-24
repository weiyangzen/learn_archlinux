# Research: sources/virtualization-containers/containerd/pkg/tracing/plugin/ttrpc.go

Source group: `group-028555-4ca715bb1d47`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/pkg/tracing/plugin/otlp.go`

**Purpose**
- Registers containerd tracing plugins for OpenTelemetry:
1. `TracingProcessorPlugin` (`ID: "otlp"`) that creates an OTLP exporter + `trace.BatchSpanProcessor`.
2. `InternalPlugin` (`ID: "tracing"`) that assembles span processors and installs a process-wide tracer provider.

**Important symbols / configuration**
- Env var constants: `OTEL_SDK_DISABLED`, `OTEL_EXPORTER_OTLP_*`, `OTEL_TRACES_EXPORTER`, `OTEL_SERVICE_NAME`.
- Config structs (TOML): `OTLPConfig{Endpoint, Protocol, Insecure}` and `TraceConfig{ServiceName, TraceSamplingRatio}`.
- `checkDisabled()`:
1. Parses `OTEL_SDK_DISABLED`; invalid bool returns `ErrInvalidArgument`.
2. If disabled, skips plugin via `plugin.ErrSkipPlugin`.
3. If no OTLP endpoint env set, also skips plugin.
- `newExporter(ctx)`:
1. Chooses protocol from `OTEL_EXPORTER_OTLP_TRACES_PROTOCOL` then fallback `...OTLP_PROTOCOL`.
2. 5s timeout for exporter init.
3. Supports `http/protobuf` (default) and `grpc`; other values return `ErrNotImplemented`.
- `newTracer(ctx, procs)`:
1. Sets default `OTEL_SERVICE_NAME=containerd` if absent.
2. Installs `TraceContext+Baggage` propagator.
3. Creates `trace.TracerProvider` with supplied processors and sets it globally via `otel.SetTracerProvider`.
4. Returns `io.Closer` that shuts provider down.
- Deprecation warnings:
1. `warnTraceConfig()` and `warnOTLPConfig()` emit warning-service events if legacy plugin config fields are used.

**Dependencies**
- containerd plugin framework: `plugin`, `registry`, `plugins`, warning service.
- containerd error/deprecation packages: `errdefs`, `deprecation`.
- OpenTelemetry SDK/exporters: `otel`, `otlptrace`, `otlptracehttp`, `otlptracegrpc`, `propagation`, `sdk/trace`.

**Integration role**
- This is the bridge from containerd plugin lifecycle to OTEL runtime setup.
- It enforces “env-driven” tracing configuration and treats plugin TOML config as deprecated (warning-only path).
- It wires all discovered tracing processors into one global tracer provider for the process.

**Risks / edge cases**
- Global side effects: `otel.SetTracerProvider`, `otel.SetTextMapPropagator`, and `os.Setenv` affect entire process.
- Startup behavior depends on env completeness; missing endpoint silently becomes plugin skip (`ErrSkipPlugin`), not hard failure.
- Exporter creation timeout is fixed at 5s; slow endpoint discovery/connection may fail init.
- Unsupported protocol strings hard-fail with `ErrNotImplemented`.
- Deprecated config fields still parse but only trigger warnings; could mislead operators expecting direct config effect.

**Study notes**
- Key behavior is “env-first OTEL spec compliance + plugin skip semantics.”
- Distinguish skip vs error paths carefully when debugging why tracing is absent.
- Warning plugin dependency is important for surfacing deprecation migration hints.

## `sources/virtualization-containers/containerd/pkg/tracing/plugin/ttrpc.go`

**Purpose**
- Registers a `plugins.TTRPCPlugin` named `otelttrpc` that provides OTEL interceptors for TTRPC client/server calls.

**Important symbols / configuration**
- Plugin registration in `init()` with `ID: "otelttrpc"`.
- `otelttrpcopts` type implementing:
1. `UnaryServerInterceptor() ttrpc.UnaryServerInterceptor`
2. `UnaryClientInterceptor() ttrpc.UnaryClientInterceptor`
- Both methods delegate directly to `github.com/containerd/otelttrpc` defaults.

**Dependencies**
- containerd plugin registry/types.
- `github.com/containerd/otelttrpc` for tracing interceptors.
- `github.com/containerd/ttrpc` interceptor interfaces.

**Integration role**
- Supplies transport-layer tracing hooks for TTRPC traffic.
- Complements `otlp.go` runtime provider/exporter setup: this file emits spans at RPC boundaries, while `otlp.go` handles export/provider wiring.

**Risks / edge cases**
- No local config knobs; behavior is entirely delegated to `otelttrpc` package defaults.
- If tracer provider/exporter is not configured elsewhere, interceptors may run but tracing output may be absent.

**Study notes**
- Very thin adapter plugin; core logic lives in `otelttrpc`.
- Useful as a plugin wiring point when tracing is enabled across containerd RPC paths.

