# Research: sources/virtualization-containers/moby/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/marshal_httpbodyproto.go

Source group: `group-033476-c372154ae678`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/BUILD.bazel`
- **Purpose:** Bazel build definition for grpc-gateway runtime package and its tests.
- **Important symbols/configuration:** `go_library(name="runtime")`, `go_test(name="runtime_test")`, `alias(go_default_library)`, `default_visibility` public.
- **Dependencies:** Internal `//internal/httprule`, `//utilities`; gRPC, protobuf reflection/types, `google.api.httpbody`, health/status packages.
- **Integration role:** Declares the runtime as a reusable Go target and test suite coverage for context, conversion, marshaling, mux, pattern, query parsing.
- **Risks/study notes:** Dependency surface is broad; vendored upgrades can break API assumptions across grpc/protobuf versions.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/context.go`
- **Purpose:** Build/annotate request contexts with gRPC metadata, timeout, route metadata, and server metadata transport helpers.
- **Important symbols/configuration:** `AnnotateContext`, `AnnotateIncomingContext`, `DefaultContextTimeout`, metadata prefixes, `ServerMetadata`, `ServerTransportStream`, `RPCMethod`, `HTTPPathPattern`, `HTTPPattern`.
- **Dependencies:** `grpc/metadata`, `status/codes`, `grpclog`, HTTP/net utilities, base64 decoding.
- **Integration role:** Central bridge between HTTP headers/request details and gRPC metadata semantics for gateway handlers.
- **Risks:** `Authorization` pass-through is explicit; header matcher misconfiguration can forward unsafe headers; `context.WithTimeout` cancel func is discarded; binary header decoding relies on proper `-Bin` handling.
- **Study notes:** Metadata key/value validation is strict ASCII/wire-safe; `X-Forwarded-For` and `X-Forwarded-Host` are normalized and injected.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/convert.go`
- **Purpose:** String-to-proto-field conversion helpers for primitives, slices, enums, timestamps/durations, wrapper types.
- **Important symbols/configuration:** `Bool/Int32/...`, `*Slice` variants, `Bytes`, `Timestamp`, `Duration`, `Enum`, wrapper constructors like `StringValue`.
- **Dependencies:** `strconv`, `base64`, `protojson`, well-known protobuf types (`timestamp`, `duration`, `wrappers`).
- **Integration role:** Used by generated/runtime parsing paths (query/path/form) to coerce textual HTTP inputs into protobuf-compatible values.
- **Risks:** Integer parsers use base `0` in some helpers (accepts hex/octal); enum validation depends on provided map; base64 compatibility can surprise callers.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/doc.go`
- **Purpose:** Package-level documentation marker for `runtime`.
- **Important symbols/configuration:** Declares intent: helper functions used by `protoc-gen-grpc-gateway` generated servers.
- **Dependencies:** None.
- **Integration role:** Documentation only.
- **Risks/study notes:** No runtime behavior.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/errors.go`
- **Purpose:** Error model translation and default handlers for unary, stream, and routing errors.
- **Important symbols/configuration:** `ErrorHandlerFunc`, `StreamErrorHandlerFunc`, `RoutingErrorHandlerFunc`, `HTTPStatusError`, `HTTPStatusFromCode`, `DefaultHTTPErrorHandler`, `DefaultRoutingErrorHandler`.
- **Dependencies:** gRPC `status/codes`, HTTP I/O, mux callbacks (response rewriter, metadata forwarding).
- **Integration role:** Converts gRPC failures into HTTP responses with gateway-specific metadata/trailer behavior.
- **Risks:** Custom `HTTPStatusError` can override canonical mapping; fallback JSON literals are hardcoded; stream error behavior differs before/after headers are written.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/fieldmask.go`
- **Purpose:** Derive `google.protobuf.FieldMask` paths from JSON request bodies.
- **Important symbols/configuration:** `FieldMaskFromRequestBody`, `getFieldByName`, dynamic message checks (`Struct`, `Value`), Any handling requiring `@type`, BFS queue via `fieldMaskPathItem`.
- **Dependencies:** `encoding/json`, protobuf reflection, `fieldmaskpb`.
- **Integration role:** Supports PATCH-like partial update semantics where field mask inferred from provided JSON fields.
- **Risks:** Strict mismatch errors when JSON keys don’t map to message fields; `Any` without `@type` is rejected.
- **Study notes:** Output paths are sorted for deterministic results.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/handler.go`
- **Purpose:** Forward unary and streaming gRPC responses to HTTP clients, including headers/trailers and marshaling.
- **Important symbols/configuration:** `ForwardResponseStream`, `ForwardResponseMessage`, metadata/trailer forwarding helpers, `requestAcceptsTrailers`, `responseBody` hook, `errorChunk`.
- **Dependencies:** HTTP response controller flush, `httpbody.HttpBody`, marshaler interfaces, gRPC status.
- **Integration role:** Core outbound path for gateway handlers after upstream gRPC invocation.
- **Risks:** Streaming requires flush support; chunked vs content-length behavior is option-sensitive; post-header stream errors are embedded in body, not status line.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/marshal_httpbodyproto.go`
- **Purpose:** Marshaler wrapper that treats `google.api.HttpBody` as raw HTTP payload.
- **Important symbols/configuration:** `HTTPBodyMarshaler` overrides `ContentType` and `Marshal` for `*httpbody.HttpBody`.
- **Dependencies:** `googleapis/api/httpbody`.
- **Integration role:** Enables passthrough responses (binary/custom content-type) while preserving fallback marshaler behavior.
- **Risks/study notes:** Only special-cases actual `*httpbody.HttpBody`; everything else delegates.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/marshal_json.go`
- **Purpose:** Basic JSON marshaler using Go stdlib `encoding/json`.
- **Important symbols/configuration:** `JSONBuiltin` (`Marshal`, `Unmarshal`, `NewEncoder/Decoder`, `Delimiter`).
- **Dependencies:** `encoding/json`.
- **Integration role:** Optional simpler/faster JSON path for non-advanced protobuf usage.
- **Risks:** Does not support full protobuf JSON semantics (oneof/map/well-known nuances).

### FILE: `sources/virtualization-containers/moby/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/marshal_jsonpb.go`
- **Purpose:** Full-featured protobuf-aware JSON marshaler/unmarshaler built on `protojson`, with reflection fallback for non-proto fields.
- **Important symbols/configuration:** `JSONPb`, `marshalTo`, `marshalNonProtoField`, `DecoderWrapper`, `decodeNonProtoField`, `convFromType`.
- **Dependencies:** `protojson`, `proto`, `reflect`, stdlib JSON.
- **Integration role:** Default JSON engine for gateway; supports protobuf semantics and mixed field types in generated wrappers.
- **Risks:** Reflection-heavy path can be complex/perf-sensitive; symbolic enum decode for non-proto fields is unsupported; map-key conversion supports limited kinds.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/marshal_proto.go`
- **Purpose:** Binary protobuf marshaler (`application/octet-stream`).
- **Important symbols/configuration:** `ProtoMarshaller` with strict `proto.Message` checks in marshal/unmarshal.
- **Dependencies:** `google.golang.org/protobuf/proto`, `io`.
- **Integration role:** Alternative content type for raw protobuf transport through gateway.
- **Risks/study notes:** Non-proto values hard-fail; decoder reads full stream into memory (`io.ReadAll`).

### FILE: `sources/virtualization-containers/moby/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/marshaler.go`
- **Purpose:** Defines marshaling abstraction interfaces used across runtime.
- **Important symbols/configuration:** `Marshaler`, `Decoder`, `Encoder`, adapters `DecoderFunc`/`EncoderFunc`, optional `Delimited`, `StreamContentType`.
- **Dependencies:** `io`.
- **Integration role:** Contract layer enabling pluggable serialization formats for request/response handling.
- **Risks/study notes:** Implementers must ensure pointer semantics and stream behavior align with gateway expectations.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/marshaler_registry.go`
- **Purpose:** MIME-type to marshaler registry and request-time marshaler selection.
- **Important symbols/configuration:** `MIMEWildcard`, `defaultMarshaler` (`HTTPBodyMarshaler` + `JSONPb{EmitUnpopulated,DiscardUnknown}`), `MarshalerForRequest`, `WithMarshalerOption`.
- **Dependencies:** `mime.ParseMediaType`, HTTP headers, grpc logging.
- **Integration role:** Chooses inbound/outbound marshalers from `Content-Type` and `Accept`.
- **Risks:** `Accept` matching is exact string (no q-value/content negotiation parsing); malformed content-type only logs and falls back.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/mux.go`
- **Purpose:** HTTP router/multiplexer and option surface for grpc-gateway runtime.
- **Important symbols/configuration:** `ServeMux`, `ServeMuxOption` set (`With*` family), unescaping modes, header matchers, middleware chaining, health endpoint helpers, `ServeHTTP`.
- **Dependencies:** `httprule` compiler, gRPC health client, metadata/status/proto.
- **Integration role:** Central request dispatch: path matching, method fallback behavior, context annotation, error routing, response options.
- **Risks:** Global `currentQueryParser` is mutable process-wide; POST->GET fallback and `X-HTTP-Method-Override` change semantics; future default unescaping mode change may alter routing compatibility.
- **Study notes:** Handler ordering prepends new handlers, so later registrations take precedence.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/pattern.go`
- **Purpose:** Pattern VM for compiled HTTP template matching, variable capture, and controlled unescaping.
- **Important symbols/configuration:** `Pattern`, `NewPattern`, `MatchAndEscape`, `MalformedSequenceError`, unescape modes and RFC6570-reserved handling.
- **Dependencies:** `utilities.OpCode`, grpc logging.
- **Integration role:** Executes compiled route opcodes produced from `google.api.http` rules to bind path params.
- **Risks:** Invalid opcode/program detection is strict; escape handling differs by mode and can change match outputs; malformed `%` sequences become explicit errors.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/proto2_convert.go`
- **Purpose:** Proto2-style pointer conversion helpers for scalar query/path values.
- **Important symbols/configuration:** `StringP`, `BoolP`, `Float64P`, `Int32P`, `Uint64P`, etc.
- **Dependencies:** Reuses converters in `convert.go`, returns pointers via `proto.*` constructors.
- **Integration role:** Supports generated code that still needs pointer-valued scalar fields.
- **Risks/study notes:** Thin wrappers; parsing behavior inherits all converter quirks.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/query.go`
- **Purpose:** Reflective parser mapping URL query parameters into protobuf messages.
- **Important symbols/configuration:** `QueryParameterParser`, global `currentQueryParser`, `DefaultQueryParser.Parse`, `PopulateFieldFromPath`, `parseField`, `parseMessage`.
- **Dependencies:** protobuf reflection/registry, well-known types (`timestamp/duration/wrappers/struct/fieldmask`), `utilities.DoubleArray` filter.
- **Integration role:** Main inbound query binding path used by generated handlers; supports nested fields, lists, maps, oneof checks.
- **Risks:** Unknown fields are silently ignored (info log only); map parsing expects key/value pair encoding style; unsupported message types hard-fail; enum parsing depends on global type registration.
- **Study notes:** `normalizeFieldPath` reconciles JSON vs proto field naming before mutation, reducing naming mismatch issues.

