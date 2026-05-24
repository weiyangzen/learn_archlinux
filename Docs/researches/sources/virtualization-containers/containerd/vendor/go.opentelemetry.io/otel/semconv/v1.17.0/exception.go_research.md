# Research: sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/semconv/v1.17.0/exception.go

Source group: `group-029087-c4d79b4685ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/semconv/v1.17.0/README.md`
- **Purpose:** Minimal package marker for semconv module version `v1.17.0`, with pkg.go.dev link.
- **Important symbols/configuration:** No code symbols; version identity is the key signal.
- **Dependencies:** None.
- **Integration role:** Human-facing entry point in vendored OpenTelemetry semantic conventions package.
- **Risks:** Easy to misread as documentation source; real semantics live in generated `.go` files.
- **Study notes:** Treat as metadata only.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/semconv/v1.17.0/doc.go`
- **Purpose:** Defines package-level documentation and import path for `semconv`.
- **Important symbols/configuration:** `package semconv // import "go.opentelemetry.io/otel/semconv/v1.17.0"`.
- **Dependencies:** None directly.
- **Integration role:** Anchors Go package docs and clarifies this package maps to OpenTelemetry spec `v1.17.0`.
- **Risks:** None operational; but version wording can become stale if files are copied incorrectly.
- **Study notes:** Confirms this entire directory is a versioned semantic-convention snapshot.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/semconv/v1.17.0/event.go`
- **Purpose:** Generated semantic-convention attributes for events (feature flags, message events, exception escape flag).
- **Important symbols/configuration:**  
  - Keys like `FeatureFlagKeyKey`, `MessageTypeKey`, `ExceptionEscapedKey`.  
  - Enum-like values such as `MessageTypeSent/Received`.  
  - Helper constructors (`FeatureFlagKey(...)`, `MessageID(...)`, etc.) returning `attribute.KeyValue`.
- **Dependencies:** `go.opentelemetry.io/otel/attribute`.
- **Integration role:** Used by instrumentation to emit standardized event attributes on spans/logs without raw string literals.
- **Risks:**  
  - No runtime enforcement of required/recommended levels.  
  - Potential cardinality/privacy issues if values are unbounded or user-derived.  
  - File is generated (`DO NOT EDIT`), so local edits will be overwritten.
- **Study notes:** Prefer helper funcs/constants over ad-hoc keys to keep telemetry query-compatible.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/semconv/v1.17.0/exception.go`
- **Purpose:** Defines canonical span event name for exception events.
- **Important symbols/configuration:** `ExceptionEventName = "exception"`.
- **Dependencies:** None.
- **Integration role:** Central constant to avoid mismatched exception event names across instrumentation points.
- **Risks:** If code mixes this with custom names, exception analytics fragment.
- **Study notes:** Pair with exception attribute keys in `trace.go`/`event.go`.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/semconv/v1.17.0/http.go`
- **Purpose:** Convenience predefined values for HTTP scheme semantic attribute.
- **Important symbols/configuration:** `HTTPSchemeHTTP`, `HTTPSchemeHTTPS` built from `HTTPSchemeKey`.
- **Dependencies:** Indirect dependency on `HTTPSchemeKey` declared in `trace.go`.
- **Integration role:** Provides canonical `http`/`https` values for server/client span attributes.
- **Risks:** Using raw strings elsewhere can introduce drift (`HTTP` vs `http`).
- **Study notes:** This file is intentionally tiny; it complements the larger HTTP semconv definitions in `trace.go`.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/semconv/v1.17.0/resource.go`
- **Purpose:** Large generated catalog of **resource-level** semantic conventions plus helper constructors.
- **Important symbols/configuration:**  
  - Resource domains include browser, cloud, AWS ECS/EKS/logs, container, deployment, device, FaaS resource attrs, host, Kubernetes object attrs, OS/process/runtime/service/telemetry SDK/webengine, and OTEL scope/library compatibility keys.  
  - Pattern: `XKey = attribute.Key("...")`, enum-like vars (`CloudProviderAWS`, `OSTypeLinux`, `TelemetrySDKLanguageGo`), and helper funcs (`ServiceName(...)`, `ContainerID(...)`).
- **Dependencies:** `go.opentelemetry.io/otel/attribute`.
- **Integration role:** Standardizes resource identity metadata attached to telemetry producers/exporters in containerd’s vendored OTEL stack.
- **Risks:**  
  - High-cardinality identifiers (`service.instance.id`, pod/container IDs) can inflate metric label/cardinality costs.  
  - Sensitive fields (`device.id`, process command/args) may carry privacy/compliance risk.  
  - Includes deprecated keys (`otel.library.*`) that should be phased out in favor of `otel.scope.*`.  
  - Generated file; direct edits are brittle.
- **Study notes:** Focus first on required/high-value resource attrs (`service.name`, `os.type`, cloud/provider IDs), then add optional attributes deliberately.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/semconv/v1.17.0/schema.go`
- **Purpose:** Publishes schema URL matching this semconv package version.
- **Important symbols/configuration:** `SchemaURL = "https://opentelemetry.io/schemas/1.17.0"`.
- **Dependencies:** None.
- **Integration role:** Enables schema-aware backends/transformers to interpret attribute meaning/version correctly.
- **Risks:** Version mismatch between emitted attrs and `SchemaURL` breaks schema translation assumptions.
- **Study notes:** Keep schema URL and semconv package version aligned during upgrades.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/semconv/v1.17.0/trace.go`
- **Purpose:** Very large generated catalog of **span/log/event attribute** conventions across many protocols/domains.
- **Important symbols/configuration:**  
  - Exception/event attrs (`ExceptionTypeKey`, `EventNameKey`), CloudEvents, OpenTracing shim.  
  - DB conventions (`DBSystem*`, statement/operation, Cassandra/Redis/Mongo/SQL specific keys).  
  - FaaS span attrs (trigger/execution/document/timer/invoked function).  
  - Network attrs (`net.*` transport/sock/peer/host/carrier).  
  - HTTP client/server attrs (`http.method`, `http.url`, `http.route`, status/flavor/content lengths).  
  - Messaging attrs (generic + RabbitMQ/Kafka/RocketMQ).  
  - RPC attrs (generic/gRPC/JSON-RPC).  
  - Helper funcs for each key and enum-like prebuilt `KeyValue` vars.
- **Dependencies:** `go.opentelemetry.io/otel/attribute`.
- **Integration role:** Core vocabulary used by instrumentation code to describe span operations consistently across services and backends.
- **Risks:**  
  - Attribute overload/high cardinality (`http.url`, SQL statements, message keys) can cause storage/query blowups.  
  - Sensitive data exposure risk (`db.statement`, `enduser.id`, headers-derived fields).  
  - Required/recommended constraints are documented but not programmatically enforced.  
  - Deprecation and spec evolution can cause semantic drift if mixed with newer semconv versions.
- **Study notes:** Adopt conservative defaults: sanitize statements/URLs, prefer low-cardinality fields (`http.route`, operation types), and stick to constants/helpers to minimize naming errors.

