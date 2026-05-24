# Research: sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/runtime/serializer/negotiated_codec.go

Source group: `group-029332-280bc80fbc3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/runtime/serializer/codec_factory.go`

### Purpose
Builds and exposes Kubernetes API machinery codec/serializer plumbing for JSON, YAML, and Protobuf, plus version-converting (or non-converting) wrappers used by callers during encode/decode negotiation.

### Important Symbols / Configuration
- `newSerializersForScheme(...)`
  - Constructs default serializer set:
    - JSON (`runtime.ContentTypeJSON`) with optional strict/pretty/streaming settings.
    - YAML (`runtime.ContentTypeYAML`) with strict variant.
    - Protobuf (`runtime.ContentTypeProtobuf`) with stream framer.
  - Appends custom serializers from `CodecFactoryOptions.serializers`.
- `CodecFactory`
  - Core fields: `scheme`, `universal` decoder (`recognizer.NewDecoder(...)`), `accepts` media types, `legacySerializer`.
- `CodecFactoryOptions` + mutators
  - `Strict`, `Pretty` (default true), streaming toggles (`...ToJSON`, `...ToProtobuf`), and `WithSerializer(...)`.
- `NewCodecFactory(...)` / `newCodecFactory(...)`
  - Applies mutators, builds serializer list, deduplicates accepted media types by `MediaType`, picks JSON as legacy serializer fallback.
- Versioned codec methods
  - `LegacyCodec(...)` (deprecated): always JSON encode path + universal decode.
  - `UniversalDeserializer()`: no conversion/defaulting.
  - `UniversalDecoder(...)`: conversion/defaulting via versioning codec.
  - `CodecForVersions(...)`, `DecoderToVersion(...)`, `EncoderForVersion(...)`.
- `WithoutConversionCodecFactory`
  - Overrides version methods to avoid conversion (`runtime.WithVersionEncoder`, `runtime.WithoutVersionDecoder`).

### Dependencies
- `k8s.io/apimachinery/pkg/runtime` and `schema`
- Serializer implementations:
  - `serializer/json`
  - `serializer/protobuf`
  - `serializer/recognizer`
  - `serializer/versioning`

### Integration Role
Acts as the central serializer negotiation factory in API machinery paths: content-type handling, wire-format encode/decode, and group-version conversion behavior for clients/servers/components using this vendored package.

### Risks / Sharp Edges
- Protobuf strict decoding is explicitly unsupported; strict path falls back to normal serializer.
- `LegacyCodec` is deprecated but still present; easy for old call sites to retain non-negotiated behavior.
- `CodecForVersions` nil-backcompat defaults (`encode -> DisabledGroupVersioner`, `decode -> InternalGroupVersioner`) can hide unintended conversion assumptions.
- `accepts` deduplicates by media type string; if multiple serializers share type, later entries are silently ignored for advertised support.
- If JSON serializer is absent, `legacySerializer` falls back to first serializer, which may alter expected legacy semantics.

### Study Notes
- Read this with `versioning.NewDefaultingCodecForScheme` to understand where defaulting/conversion actually occurs.
- Track how `recognizer.NewDecoder` probes decoders in order for multi-format input.
- Map call sites of `LegacyCodec` vs `CodecForVersions` to identify migration progress to negotiated serializers.

---

## `sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/runtime/serializer/negotiated_codec.go`

### Purpose
Provides a minimal `runtime.NegotiatedSerializer` wrapper around a single `runtime.SerializerInfo`, effectively disabling any version transformation logic in wrapper methods.

### Important Symbols / Configuration
- `negotiatedSerializerWrapper`
  - Stores one `runtime.SerializerInfo`.
- `NegotiatedSerializerWrapper(info)`
  - Constructor returning `runtime.NegotiatedSerializer`.
- Methods:
  - `SupportedMediaTypes()` returns only the wrapped serializer info.
  - `EncoderForVersion(...)` returns input encoder unchanged.
  - `DecoderToVersion(...)` returns input decoder unchanged.

### Dependencies
- `k8s.io/apimachinery/pkg/runtime` only.

### Integration Role
Adapter for components that need a `NegotiatedSerializer` interface but already have a concrete serializer and do not want this layer to perform conversion/version targeting.

### Risks / Sharp Edges
- Version arguments are ignored in both encoder/decoder methods; callers expecting conversion/version pinning will not get it.
- Supports exactly one media type, so it is unsuitable where content negotiation across multiple formats is required.

### Study Notes
- Compare with `CodecFactory.WithoutConversion()` behavior: both avoid conversion, but this file is a lightweight single-serializer adapter, while `CodecFactory` still carries broader media-type machinery.

