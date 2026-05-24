# Research: sources/virtualization-containers/containerd/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/marshal_httpbodyproto.go

Source group: `group-028892-ba36f44135ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/BUILD.bazel`
- **Purpose:** Bazel build definition for the `runtime` Go package and its unit/fuzz-style tests in vendored grpc-gateway v2.
- **Important symbols/config:** `go_library(name="runtime")`, `go_test(name="runtime_test")`, public package visibility, and alias `go_default_library`.
- **Dependencies:** Internal `//internal/httprule`, `//utilities`; gRPC core/status/metadata/health packages; protobuf reflection/protojson/WKT packages; `httpbody`; test-only `cmp`, `protocmp`, `errdetails`, example protos.
- **Integration role:** Declares the full runtime surface used by generated gateway stubs (muxing, marshalling, query parsing, context/metadata, error forwarding).
- **Risks:** Vendored Bazel deps can drift from containerd’s primary module graph; dual JSON stacks (`protojson` + stdlib) increase behavior variance across call paths.
- **Study notes:** The `srcs` list is a high-confidence map of runtime subsystems worth reading in dependency order (`marshaler*` -> `mux` -> `handler/errors` -> `query/pattern`).

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/context.go`
- **Purpose:** Converts HTTP request context/headers into gRPC metadata and stores gateway-specific routing/server-metadata values in `context.Context`.
- **Important symbols/config:** `AnnotateContext`, `AnnotateIncomingContext`, `DefaultContextTimeout`, `MetadataHeaderPrefix`, `MetadataPrefix`, `MetadataTrailerPrefix`, `ServerMetadata`, `ServerTransportStream`, `RPCMethod`, `HTTPPathPattern`, `HTTPPattern`.
- **Dependencies:** `grpc/metadata`, `grpc/status/codes`, `grpclog`, `net/http`, `textproto`, base64/time parsing.
- **Integration role:** Core bridge between REST ingress and gRPC metadata plane; also supports generated handlers calling `grpc.SendHeader`/trailers outside native gRPC server transport.
- **Risks:** Header forwarding mistakes can leak or drop auth/context; binary header decode errors become `InvalidArgument`; timeout parsing failures reject requests; malformed header filtering relies on matcher correctness.
- **Study notes:** Validation is byte-oriented and gRPC-wire-aware; `Authorization` is intentionally passed through unprefixed for compatibility.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/convert.go`
- **Purpose:** String-to-protobuf-field conversion helpers for primitives, slices, enums, bytes, timestamps/durations, and wrapper WKTs.
- **Important symbols/config:** `Bool/Int*/Uint*/Float*`, `Bytes`, `Timestamp`, `Duration`, `Enum`, `*Slice`, wrapper constructors (`StringValue`, `Int32Value`, etc.).
- **Dependencies:** `strconv`, `strings`, `base64`, `protojson`, protobuf WKT packages.
- **Integration role:** Used by query/path population and non-proto JSON handling paths to normalize text inputs into typed values.
- **Risks:** Base64 mode ambiguity (`StdEncoding` then URL encoding fallback) may hide client inconsistencies; enum conversion accepts numeric aliases and can mask typo intent.
- **Study notes:** `Timestamp`/`Duration` parse via `protojson.Unmarshal`, aligning behavior with protobuf JSON semantics instead of ad-hoc parsing.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/doc.go`
- **Purpose:** Package doc stub defining `runtime` as helper layer for `protoc-gen-grpc-gateway` output.
- **Important symbols/config:** Package-level Go doc only.
- **Dependencies:** None beyond package declaration.
- **Integration role:** Signals this package is generated-code runtime support, not app business logic.
- **Risks:** None directly; documentation is minimal.
- **Study notes:** Real behavior contracts live in `mux.go`, `handler.go`, `query.go`, and marshaller files.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/errors.go`
- **Purpose:** Error translation and response-writing logic for unary, stream, and routing failures.
- **Important symbols/config:** `ErrorHandlerFunc`, `StreamErrorHandlerFunc`, `RoutingErrorHandlerFunc`, `HTTPStatusError`, `HTTPStatusFromCode`, `DefaultHTTPErrorHandler`, `DefaultRoutingErrorHandler`.
- **Dependencies:** `grpc/status/codes`, `grpclog`, HTTP and I/O packages.
- **Integration role:** Central policy point converting gRPC status + metadata/trailers into HTTP status/body/headers.
- **Risks:** Incorrect custom handlers can break trailer semantics or emit non-proto-compatible error shapes; fallback strings are hardcoded JSON.
- **Study notes:** Supports explicit HTTP override via `HTTPStatusError`, mainly for edge routing cases where default gRPC-to-HTTP mapping is insufficient.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/fieldmask.go`
- **Purpose:** Derives `google.protobuf.FieldMask` paths from JSON request bodies.
- **Important symbols/config:** `FieldMaskFromRequestBody`, `buildPathsBlindly`, dynamic type checks for `Struct`, `Value`, and special handling for `Any`.
- **Dependencies:** `encoding/json`, protobuf reflection API, `fieldmaskpb`.
- **Integration role:** Supports PATCH/update semantics where field presence in JSON controls update mask generation.
- **Risks:** Strict mismatch errors on unknown fields; map/object traversal assumptions can reject structurally valid but schema-divergent payloads.
- **Study notes:** Repeated/map fields intentionally terminate path descent per protobuf field mask rules; output is sorted for determinism.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/handler.go`
- **Purpose:** Forwards gRPC responses (unary and stream) to HTTP responses, including metadata/trailers and rewrite hooks.
- **Important symbols/config:** `ForwardResponseMessage`, `ForwardResponseStream`, `handleForwardResponse*`, `responseBody` interface, `requestAcceptsTrailers`.
- **Dependencies:** `httpbody` proto, gRPC status/codes/logging, `proto`, HTTP runtime.
- **Integration role:** Final egress adapter from gateway internal call results to wire-level HTTP behavior.
- **Risks:** Streaming error handling differs pre/post first chunk; misconfigured rewriter/marshaler can corrupt response shape; chunked vs content-length settings must remain consistent.
- **Study notes:** Stream framing defaults to newline unless marshaler implements `Delimited`; stream content type can be specialized via `StreamContentType`.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/marshal_httpbodyproto.go`
- **Purpose:** Marshaler decorator that treats `google.api.HttpBody` as raw HTTP payload.
- **Important symbols/config:** `HTTPBodyMarshaler`, overridden `ContentType` and `Marshal`.
- **Dependencies:** `googleapis/api/httpbody`.
- **Integration role:** Enables passthrough-style endpoints (binary/custom media) while preserving fallback marshaler for normal proto messages.
- **Risks:** If upstream emits `HttpBody` unexpectedly, response bypasses normal JSON envelope/shape.
- **Study notes:** Unmarshal is inherited from wrapped marshaler; specialization is outbound-centric.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/marshal_json.go`
- **Purpose:** Basic JSON marshaler using Go stdlib `encoding/json`.
- **Important symbols/config:** `JSONBuiltin` with `Marshal`, `Unmarshal`, streaming encoder/decoder, newline `Delimiter`.
- **Dependencies:** stdlib JSON and I/O only.
- **Integration role:** Simpler/faster alternative for non-advanced proto needs.
- **Risks:** Explicitly lacks full protobuf JSON feature parity (not suitable for oneof/map/advanced proto semantics).
- **Study notes:** Useful as optional marshaler mapping in registry, not default in this package.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/marshal_jsonpb.go`
- **Purpose:** Full-featured protobuf-aware JSON marshaler/unmarshaler built on `protojson`, with reflection fallbacks for non-proto fields.
- **Important symbols/config:** `JSONPb`, `marshalTo`, `marshalNonProtoField`, `DecoderWrapper`, `decodeJSONPb`, `decodeNonProtoField`, `convFromType`.
- **Dependencies:** `protojson`, `proto`, `reflect`, stdlib JSON.
- **Integration role:** Default JSON engine in gateway runtime, including mixed structures encountered in wrappers/maps/slices.
- **Risks:** Reflection-heavy non-proto paths are complex and error-prone; symbolic enum decode for non-proto enums is intentionally unsupported.
- **Study notes:** Handles map key conversion by kind via shared converters (`String`, `Int32`, etc.), tying this file to `convert.go`.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/marshal_proto.go`
- **Purpose:** Binary protobuf marshaller (`application/octet-stream`) for raw proto payloads.
- **Important symbols/config:** `ProtoMarshaller` implementing `Marshaler`, plus stream `NewDecoder`/`NewEncoder`.
- **Dependencies:** protobuf `proto` package and stdlib I/O.
- **Integration role:** Alternate MIME route when clients need binary protobuf instead of JSON.
- **Risks:** Decoder reads full body (`io.ReadAll`), so large payloads can increase memory pressure.
- **Study notes:** Rejects non-`proto.Message` values early, preventing silent data corruption.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/marshaler.go`
- **Purpose:** Core interfaces/adapters for marshal/unmarshal/encode/decode and stream metadata capabilities.
- **Important symbols/config:** `Marshaler`, `Decoder`, `Encoder`, `DecoderFunc`, `EncoderFunc`, `Delimited`, `StreamContentType`.
- **Dependencies:** stdlib `io`.
- **Integration role:** Contract surface used by mux/handlers/registry and all concrete marshalers.
- **Risks:** Interface misuse (wrong pointer/value in `Unmarshal`) propagates runtime failures; behavior consistency depends on each implementation.
- **Study notes:** `Delimited` and `StreamContentType` are optional extension points checked dynamically in stream forwarding.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/marshaler_registry.go`
- **Purpose:** MIME-type registry and request-time selection logic for inbound/outbound marshalers.
- **Important symbols/config:** `MIMEWildcard`, `defaultMarshaler` (`HTTPBodyMarshaler` wrapping `JSONPb` with `EmitUnpopulated` + `DiscardUnknown`), `MarshalerForRequest`, `WithMarshalerOption`.
- **Dependencies:** `mime.ParseMediaType`, `http` headers, `protojson`, `grpclog`.
- **Integration role:** Governs content negotiation and default behavior for all gateway routes.
- **Risks:** `Accept` matching is exact-string lookup (no quality-factor negotiation); malformed content-type logs and falls back, which can hide client bugs.
- **Study notes:** Outbound defaults to inbound if no explicit `Accept` match; wildcard registry entry is mandatory fallback.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/mux.go`
- **Purpose:** HTTP request multiplexer and option hub for grpc-gateway runtime.
- **Important symbols/config:** `ServeMux`, `ServeMuxOption`, unescaping modes, header matchers, metadata/error hooks, middleware chain, health endpoint options, `ServeHTTP`.
- **Dependencies:** internal `httprule` compiler, gRPC health/status/metadata, regex/path utilities, proto.
- **Integration role:** Main control plane wiring routing, request preprocessing, matcher policies, and handler invocation.
- **Risks:** Unescaping mode changes can alter route matching and param decoding; fallback POST->GET logic has edge-case security/behavior implications if misunderstood.
- **Study notes:** `ServeHTTP` distinguishes malformed escape sequences (`MalformedSequenceError`) from ordinary no-match; custom options can significantly change generated OpenAPI/runtime parity.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/pattern.go`
- **Purpose:** Compiled path-template engine for matching/capturing HTTP route params with verb and unescaping semantics.
- **Important symbols/config:** `Pattern`, `NewPattern`, `MatchAndEscape`, `ErrNotMatch`, `ErrInvalidPattern`, `MalformedSequenceError`, opcodes from `utilities`.
- **Dependencies:** grpc-gateway `utilities` opcode model, `grpclog`, string/strconv helpers.
- **Integration role:** Runtime matcher used by `ServeMux` for fast route dispatch and param binding.
- **Risks:** Invalid opcode programs fail at init; malformed `%` escapes become explicit errors; unescape mode selection materially affects matching outcomes.
- **Study notes:** `pushM` deep-wildcard logic tracks `tailLen` to preserve fixed suffix matching; legacy mode skips per-component unescape.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/proto2_convert.go`
- **Purpose:** Proto2-style pointer conversion helpers layered over primitive parsers.
- **Important symbols/config:** `StringP`, `BoolP`, `Float*P`, `Int*P`, `Uint*P`.
- **Dependencies:** protobuf `proto` pointer constructors and `convert.go` parsing helpers.
- **Integration role:** Compatibility helpers for generated code expecting pointer scalar fields.
- **Risks:** Parsing behavior inherits from primitive converters; errors surface directly.
- **Study notes:** Minimal logic file; mostly ergonomic wrappers.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/runtime/query.go`
- **Purpose:** Parses URL query parameters into protobuf messages using reflection and WKT-aware coercion.
- **Important symbols/config:** `QueryParameterParser`, `DefaultQueryParser`, `PopulateQueryParameters`, `PopulateFieldFromPath`, `normalizeFieldPath`, `parseField`, `parseMessage`, global `currentQueryParser`.
- **Dependencies:** grpc-gateway `utilities.DoubleArray` filters, protobuf reflect/registry/protojson, WKT packages (`timestamp`, `duration`, `struct`, `fieldmask`, wrappers).
- **Integration role:** Inbound request binding path for GET/query-style fields and nested structures.
- **Risks:** Global parser override (`SetQueryParameterParser`) is process-wide mutable state; unsupported message types error out; oneof collision checks can reject ambiguous requests.
- **Study notes:** Supports map syntax via `key[value]` normalization; unknown fields are logged and ignored rather than hard-failing, favoring compatibility.

