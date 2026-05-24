# Research: sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/util/intstr/zz_generated.model_name.go

Source group: `group-029347-e0c3843e430b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/util/intstr/generated.pb.go`
- **Purpose:** Generated gogo-protobuf wire codec for `IntOrString` (`Marshal`, `Unmarshal`, `Size`, skip/varint helpers, decode errors).
- **Important symbols/config:** `MarshalToSizedBuffer`, `Unmarshal`, `encodeVarintGenerated`, `skipGenerated`, and error sentinels (`ErrInvalidLengthGenerated`, `ErrIntOverflowGenerated`, `ErrUnexpectedEndOfGroupGenerated`).
- **Dependencies:** Standard `fmt`, `io`, `math/bits`; depends on `IntOrString` and `Type` definitions from `intstr.go`.
- **Integration role:** Provides protobuf binary compatibility for vendored Kubernetes API machinery types when containerd/K8s components exchange protobuf payloads.
- **Risks:** Generated code should not be hand-edited; optional proto fields are scalar (no presence bits), so wire-level “set vs default” semantics are limited; malformed input paths rely on strict bounds checks and return decode errors.
- **Study notes:** Field tags are fixed: `1=Type`, `2=IntVal`, `3=StrVal`; unknown fields are skipped via `skipGenerated` for forward/backward compatibility.

## FILE: `sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/util/intstr/generated.proto`
- **Purpose:** Source protobuf schema used to generate `generated.pb.go`.
- **Important symbols/config:** `syntax = "proto2"`, `option go_package = "k8s.io/apimachinery/pkg/util/intstr"`, message `IntOrString` with fields `type` (int64), `intVal` (int32), `strVal` (string), plus Kubernetes generator annotations.
- **Dependencies:** Consumed by Kubernetes codegen (`go-to-protobuf`/gogo toolchain).
- **Integration role:** Canonical serialization contract for this type across components/languages.
- **Risks:** Manual edits can desync generated artifacts; field numbers/types are wire-compatibility critical.
- **Study notes:** Comments confirm intended semantic: represents either integer or string (often used in API fields accepting both forms).

## FILE: `sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/util/intstr/instr_fuzz.go`
- **Purpose:** Fuzz/random-fill support for `IntOrString`.
- **Important symbols/config:** Build tag `//go:build !notest`; method `RandFill(c randfill.Continue)`; compile-time interface assertion `var _ randfill.NativeSelfFiller = &IntOrString{}`.
- **Dependencies:** `sigs.k8s.io/randfill`.
- **Integration role:** Ensures fuzzing/test data generation respects internal invariants (`Type` matches populated value branch).
- **Risks:** Not included under `notest` builds; fuzz behavior only as good as branch logic (currently simple and deterministic by random bool).
- **Study notes:** Explicitly zeroes the non-active field (`StrVal` or `IntVal`) to keep object shape consistent.

## FILE: `sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/util/intstr/intstr.go`
- **Purpose:** Core implementation of `IntOrString`: constructors, parsing, JSON/CBOR encode/decode, string/int accessors, OpenAPI hooks, and percent-scaling utilities.
- **Important symbols/config:** `type IntOrString`, enum `Type` (`Int`, `String`), constructors (`FromInt`, `FromInt32`, `FromString`, `Parse`), marshal/unmarshal methods, `GetScaledValueFromIntOrPercent` (safe), `GetValueFromIntOrPercent` (deprecated legacy), internal parsers (`getIntOrPercentValue*`).
- **Dependencies:** `encoding/json`, `math`, `strconv`, `strings`, `runtime/debug`, `k8s.io/klog/v2`, `k8s.io/apimachinery/pkg/runtime/serializer/cbor/direct`.
- **Integration role:** Shared utility type used across Kubernetes-style APIs where fields accept either numeric literal or symbolic/percentage string; also drives generated OpenAPI schema/type metadata.
- **Risks:** `UnmarshalJSON` indexes `value[0]` without empty-input guard; `FromInt` logs overflow but still truncates to `int32`; `IntValue()` silently returns `0` on invalid numeric string; deprecated percent parser is permissive (removes `%` anywhere).
- **Study notes:** Prefer `FromInt32` and `GetScaledValueFromIntOrPercent`; safe parser requires `%` suffix for string percentages and rejects plain numeric strings.

## FILE: `sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/util/intstr/zz_generated.model_name.go`
- **Purpose:** Generated OpenAPI helper exposing canonical model name.
- **Important symbols/config:** `OpenAPIModelName() string` returns `"io.k8s.apimachinery.pkg.util.intstr.IntOrString"`.
- **Dependencies:** None beyond local `IntOrString` type.
- **Integration role:** Consistent model naming for OpenAPI generation/registration pipelines.
- **Risks:** Generated file; changing string can break schema references.
- **Study notes:** Pairs with other OpenAPI methods in `intstr.go` (`OpenAPISchemaType`, format, oneOf types).

