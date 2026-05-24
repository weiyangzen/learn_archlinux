## CHUNK Notes: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/semconv/v1.40.0/attribute_group.go` (chunk `00003/00003`)

### Purpose
This chunk is generated OpenTelemetry semantic-convention bindings for Go: it defines attribute keys, typed helper constructors (`func X(val ...) attribute.KeyValue`), and enum-like prebuilt values for many domains (process, RPC, service, TLS, URL, VCS, etc.).

### Important symbols / configuration
- Key constants by namespace (examples):
  - `process.*` (`ProcessCommandKey`, `ProcessPIDKey`, `ProcessStateKey`, etc.)
  - `rpc.*` (`RPCMethodKey`, `RPCResponseStatusCodeKey`, `RPCSystemNameKey`)
  - `service.*` (`ServiceNameKey`, `ServiceInstanceIDKey`, `ServiceCriticalityKey`)
  - `tls.*` (cert fields, JA3/JA3S, protocol/cipher metadata)
  - `url.*` (`URLFullKey`, `URLQueryKey`, redaction guidance in comments)
  - `vcs.*`, `user.*`, `user_agent.*`, `system.*`, `thread.*`, `telemetry.*`, etc.
- Typed helper functions wrap key creation and enforce value kind:
  - scalar: `.String(...)`, `.Int(...)`, `.Bool(...)`
  - slice: `.StringSlice(...)`
- Dynamic-key helpers:
  - `ProcessEnvironmentVariable(key, val)` → `process.environment_variable.<key>`
  - `RPCRequestMetadata(key, vals...)` / `RPCResponseMetadata(...)`
- Enum-style vars provide canonical string values:
  - e.g., `ProcessStateRunning`, `RPCSystemNameGRPC`, `ServiceCriticalityHigh`, `TLSProtocolNameTLS`, `VCSChangeStateMerged`.

### Dependencies
- Direct dependency on `go.opentelemetry.io/otel/attribute` (`attribute.Key`, `attribute.KeyValue`).
- No business logic or runtime I/O in this chunk; pure constant/value construction.

### Integration role
- Acts as the canonical vocabulary layer for instrumentation code in containerd’s vendored OTel stack.
- Reduces typo/cardinality drift by centralizing attribute names and recommended enum values.
- Bridges resource/span/log/metric instrumentation to OTel semconv version `v1.40.0`.

### Risks
- Many fields are marked **Development** or **Release_Candidate**: names/semantics can change across semconv upgrades.
- High-cardinality / sensitive data risk if callers misuse fields:
  - `process.command_args`, `process.command_line`, env vars, URL query/original, cert identities, user identifiers.
- Dynamic suffix attributes (`...<key>`) can explode cardinality if unbounded keys are used.
- Vendored snapshot may diverge from upstream semconv guidance if not periodically refreshed.

### Study notes
- This file is mostly machine-generated mapping code; meaningful behavior comes from how instrumentation chooses which attributes to emit.
- The comments encode important policy (sanitization/redaction expectations, cardinality cautions, fallback rules like `service.name`), so they are operationally significant even without executable logic.
- Since this is final chunk only, earlier namespaces and any file-level generation headers are not visible here.
