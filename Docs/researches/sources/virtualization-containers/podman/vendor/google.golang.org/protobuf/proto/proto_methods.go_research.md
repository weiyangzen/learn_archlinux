# Research: sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/proto/proto_methods.go

Source group: `group-036020-d56dcee63c9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/proto/checkinit.go`
- **Purpose:** Validates proto2 required-field initialization before/after wire operations.
- **Key symbols/config:** `CheckInitialized`, internal `checkInitialized`, `checkInitializedSlow`; fast-path via `protoMethods(m).CheckInitialized`; recursive walk across singular/list/map message fields.
- **Dependencies/integration:** Uses `protoreflect` descriptors (`RequiredNumbers`, `Fields`, `Range`) and `protoiface` method hooks; used by marshal/unmarshal when partials are disallowed.
- **Risks/study notes:** Required-field logic is proto2-specific; recursive traversal can be costly on deep/nested payloads; fast-path availability materially affects performance.

## `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/proto/decode.go`
- **Purpose:** Core unmarshaling entrypoints and option handling.
- **Key symbols/config:** `UnmarshalOptions` (`Merge`, `AllowPartial`, `DiscardUnknown`, `Resolver`, `RecursionLimit`, `NoLazyDecoding`); centralized `unmarshal`; errors `errUnknown`, `errDecode`, `errRecursionDepth`.
- **Dependencies/integration:** Uses `protowire` parsing, `protoregistry.GlobalTypes` for extension resolution, MessageSet special-case handling, and `protoiface` fast-path `Methods.Unmarshal`.
- **Risks/study notes:** `Merge=false` triggers `Reset`; recursion depth decremented in nested decode paths; unknown fields retained unless discarded; required-field check deferred unless `AllowPartial`.

## `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/proto/decode_gen.go`
- **Purpose:** Generated scalar/list decode implementations by `protoreflect.Kind`.
- **Key symbols/config:** `unmarshalScalar`, `unmarshalList`, `emptyBuf`; packed/unpacked repeated parsing; UTF-8 enforcement on strings.
- **Dependencies/integration:** Built on `protowire` consume APIs, `strs.EnforceUTF8`, and errors from internal protobuf error package.
- **Risks/study notes:** Message/group scalar decode returns byte slices that alias input (important lifetime/mutation caveat); bytes fields are copied to detach from input.

## `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/proto/doc.go`
- **Purpose:** Package-level API contract and usage map for `proto` package.
- **Key symbols/config:** Documents major operations: marshal/unmarshal/size/equal/reset/merge/clone/extensions/wrappers.
- **Dependencies/integration:** Points to related protobuf packages (`protojson`, `prototext`, `protoreflect`, `protocmp`, `dynamicpb`).
- **Risks/study notes:** Good orientation file; confirms intended semantics and proto2-only areas (required fields/extensions/optional scalar pointer patterns).

## `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/proto/encode.go`
- **Purpose:** Core marshaling logic and option orchestration.
- **Key symbols/config:** `MarshalOptions` (`AllowPartial`, `Deterministic`, `UseCachedSize`), `marshal` central path, `growcap`, speculative length helpers.
- **Dependencies/integration:** Fast-path via `protoiface.Methods.Marshal/Size`; fallback reflective traversal with field/map ordering; MessageSet branch; appends unknown fields.
- **Risks/study notes:** `UseCachedSize` has strict invariants (violations can corrupt output/panic); deterministic mode is stable within a binary but not canonical across languages/build evolution.

## `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/proto/encode_gen.go`
- **Purpose:** Generated per-kind singular encoding and kind→wire-type mapping.
- **Key symbols/config:** `wireTypes` map; `marshalSingular` handles numeric encodings, UTF-8 validation, nested message/group serialization.
- **Dependencies/integration:** Uses `protowire` append APIs and `strs.EnforceUTF8`.
- **Risks/study notes:** Invalid UTF-8 in enforced string fields errors at marshal time; group encoding requires explicit end-group tag emission.

## `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/proto/equal.go`
- **Purpose:** Message equality with protobuf semantics (not raw Go equality).
- **Key symbols/config:** `Equal(x, y)`; pointer identity short-circuit; invalid-vs-valid handling; NaN equality behavior inherited via proto value semantics.
- **Dependencies/integration:** Fast-path through `protoiface.Methods.Equal` when available; fallback to `protoreflect.Value.Equal`.
- **Risks/study notes:** Equality includes known fields, extensions, and unknowns; deterministic-byte equality implies `Equal==true`, useful for test reasoning.

## `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/proto/extension.go`
- **Purpose:** Public extension field access/mutation iteration APIs.
- **Key symbols/config:** `HasExtension`, `ClearExtension`, `GetExtension`, `SetExtension`, `RangeExtensions`; `SetExtension` treats invalid list/map/message as clear.
- **Dependencies/integration:** Operates via `protoreflect.ExtensionType` descriptors and reflective `Get/Set/Clear/Range`.
- **Risks/study notes:** Some APIs panic on invalid message/type mismatch by design; callers should ensure descriptor compatibility (only `HasExtension` is defensive).

## `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/proto/merge.go`
- **Purpose:** Deep merge and clone semantics for protobuf messages.
- **Key symbols/config:** `Merge`, `Clone`, generic `CloneOf`, internal `mergeOptions` (`mergeMessage`, `mergeList`, `mergeMap`, `cloneBytes`).
- **Dependencies/integration:** Uses `protoiface.Methods.Merge` fast-path when complete; reflective fallback merges messages recursively, appends lists, replaces map entries, appends unknown bytes.
- **Risks/study notes:** Descriptor mismatch panics; bytes are explicitly copied to avoid aliasing; behavior matches “unmarshal with merge” semantics.

## `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/proto/messageset.go`
- **Purpose:** Legacy MessageSet wire-format size/marshal/unmarshal support.
- **Key symbols/config:** `sizeMessageSet`, `marshalMessageSet`, `unmarshalMessageSet`; gated by `flags.ProtoLegacy`.
- **Dependencies/integration:** Uses internal `messageset` helpers, extension resolution via `Resolver`, deterministic ordering by field number when requested.
- **Risks/study notes:** Disabled unless legacy flag enabled; unknown/unsupported extensions are preserved as unknown field bytes.

## `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/proto/proto.go`
- **Purpose:** Core type aliases and package-level error sentinel.
- **Key symbols/config:** `type Message = protoreflect.ProtoMessage`, `var Error`, `MessageName`.
- **Dependencies/integration:** Bridges package API to `protoreflect`; `Error` enables `errors.Is(err, proto.Error)` checks across module errors.
- **Risks/study notes:** `MessageName(nil)` returns empty name; this file establishes top-level compatibility expectations (v2 interface).

## `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/proto/proto_methods.go`
- **Purpose:** Build-tagged fast-path enablement (`!protoreflect`).
- **Key symbols/config:** `hasProtoMethods = true`; `protoMethods` returns `m.ProtoMethods()`.
- **Dependencies/integration:** Central switch point used throughout encode/decode/size/equal/reset/merge for optimized method dispatch.
- **Risks/study notes:** Behavior differs by build tag; performance and some method routing depend on whether fast-path is compiled in.

## `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/proto/proto_reflect.go`
- **Purpose:** Build-tagged fast-path disablement (`protoreflect` mode).
- **Key symbols/config:** `hasProtoMethods = false`; `protoMethods` always `nil`.
- **Dependencies/integration:** Forces all core operations onto reflective slow paths.
- **Risks/study notes:** Useful for reflection-focused builds/testing; expect lower performance and no generated-method shortcuts.

## `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/proto/reset.go`
- **Purpose:** Clears message contents to zero/population-empty state.
- **Key symbols/config:** `Reset`, internal `resetMessage`; fast-path uses concrete `Reset()` when available and fast methods enabled.
- **Dependencies/integration:** Reflective fallback clears known fields, extension fields (via `Range`), and unknown fields.
- **Risks/study notes:** Panics on invalid messages in reflective path; reset semantics intentionally drop all unknown/extension data.

## `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/proto/size.go`
- **Purpose:** Computes encoded wire size without necessarily marshaling.
- **Key symbols/config:** `Size`, `MarshalOptions.Size`, internal `size`/`sizeMessageSlow` and field/list/map size helpers.
- **Dependencies/integration:** Uses fast `Methods.Size` when present; fallback can call `Methods.Marshal` length; handles MessageSet specially.
- **Risks/study notes:** Lazy-decoded/non-minimal wire inputs may make reported size exceed actual marshal bytes (documented caveat).

## `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/proto/size_gen.go`
- **Purpose:** Generated per-kind scalar size computation.
- **Key symbols/config:** `sizeSingular(num, kind, v)` handles scalar/message/group size formulas.
- **Dependencies/integration:** Used by `sizeField`, `sizeList`, and `sizeMap` in `size.go`.
- **Risks/study notes:** Returns `0` on unknown kind (defensive fallback); message/group sizing recurses through `o.size`.

## `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/proto/wrapperopaque.go`
- **Purpose:** Generic helpers for Opaque API and oneof/presence migration patterns.
- **Key symbols/config:** `ValueOrNil`, `ValueOrDefault`, `ValueOrDefaultBytes`.
- **Dependencies/integration:** Works with generated getters/hasers/builders and `proto.Message` type constraints.
- **Risks/study notes:** Encodes presence via nil/non-nil conventions; `ValueOrDefault` intentionally materializes empty message pointers to preserve “set but empty” semantics.

## `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/proto/wrappers.go`
- **Purpose:** Simple scalar pointer constructors (proto2 optional convenience).
- **Key symbols/config:** `Bool`, `Int32`, `Int64`, `Float32`, `Float64`, `Uint32`, `Uint64`, `String`.
- **Dependencies/integration:** No external dependencies; frequently used in message construction code.
- **Risks/study notes:** Trivial utilities, but still relevant in codebases mixing older optional-field patterns with newer APIs.

