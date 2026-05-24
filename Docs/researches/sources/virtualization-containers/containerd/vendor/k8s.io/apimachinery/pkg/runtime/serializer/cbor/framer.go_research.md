# Research: sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/runtime/serializer/cbor/framer.go

Source group: `group-029333-2d39eef91e14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/runtime/serializer/cbor/cbor.go`

- **Purpose:** Implements Kubernetes runtime serializer/decoder for CBOR, including type recognition, GVK resolution, strict-vs-lax decode behavior, unstructured handling, and serializer metadata registration.
- **Important symbols/config:**
  - `Serializer` interface embeds `runtime.Serializer`, `runtime.NondeterministicEncoder`, `recognizer.RecognizingDecoder`, plus private method to prevent external impls.
  - Options pattern: `Strict(bool)` (unknown-field strict errors), `Transcode(bool)` (default `true`, converts raw CBOR-backed `RawExtension`/`FieldsV1` to JSON bytes).
  - `NewSerializer`, `newSerializer`: construct serializer with default `transcode=true`.
  - `Encode`/`EncodeNondeterministic`: always prepend self-described CBOR tag `0xd9d9f7`, then marshal via selected mode.
  - `Decode`: resolves actual GVK via `metaFactory.Interpret`, applies defaults (`gvkWithDefaults`), creates/reuses object, unmarshals, optional `transcodeRawTypes`.
  - `unmarshal`: special path for `runtime.Unstructured`, especially `*unstructured.UnstructuredList` to emulate `UnstructuredJSONScheme` behavior.
  - `RecognizesData`: magic-number sniffing via `selfDescribedCBOR`.
  - `NewSerializerInfo`: registers media type `application/cbor`, strict serializer, and stream serializer with framer.
- **Dependencies:**
  - K8s apimachinery runtime stack: `runtime`, `schema`, `metav1`, `unstructured`, `recognizer`.
  - Internal CBOR mode config: `serializer/cbor/internal/modes`.
  - CBOR implementation: `github.com/fxamacker/cbor/v2`.
- **Integration role:** Drop-in CBOR alternative to JSON serializer in Kubernetes machinery, preserving expected object lifecycle (type meta discovery, strict decode semantics, stream framing compatibility, legacy raw JSON assumptions via transcoding).
- **Risks/edge cases:**
  - Strict mode only surfaces `UnknownFieldError` as strict warning+fallback; duplicate CBOR map keys are treated as hard decode failures, not strict warnings.
  - `UnknownFieldError` location is noted ambiguous (index-only), limiting diagnostics.
  - Unstructured list heuristic (`kind` singularization via trimming `List`) may be surprising if kind naming deviates.
  - Decode relies on valid/available `apiVersion`+`kind`; missing fields produce explicit runtime errors.
- **Study notes:** Key behavior pivots are option defaults (`transcode=true`) and the unstructured/list compatibility shim; these are critical when comparing CBOR behavior to JSON path behavior in existing controllers/components.

## `sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/runtime/serializer/cbor/framer.go`

- **Purpose:** Provides streaming frame support for CBOR using RFC 8742 CBOR Sequences, where each frame is one self-delimiting CBOR data item.
- **Important symbols/config:**
  - `NewFramer()` returns `runtime.Framer`.
  - `framer.NewFrameReader`: wraps input with `cbor.Decoder`.
  - `framer.NewFrameWriter`: returns writer unchanged (no extra delimiters required).
  - `frameReader.Read`: decodes one CBOR item into `dst`; handles oversized frames via `overflow` buffer and returns `io.ErrShortBuffer` until drained.
- **Dependencies:**
  - `runtime.Framer` from apimachinery runtime.
  - `fxamacker/cbor` decoder and `RawMessage`.
- **Integration role:** Used by `NewSerializerInfo().StreamSerializer` in `cbor.go` to support streaming protocols/watch-like pipelines that need frame-by-frame decoding.
- **Risks/edge cases:**
  - Callers must correctly handle `io.ErrShortBuffer` and repeated reads to consume large frames.
  - Frame reader assumes decoder boundaries are trustworthy CBOR item boundaries; malformed input fails at decode.
- **Study notes:** The overflow design is the main contract nuance; writer side is intentionally minimal because CBOR sequence framing is intrinsic to encoded items.

## `sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/runtime/serializer/cbor/raw.go`

- **Purpose:** Implements reflective traversal/transcoding so decoded objects containing `runtime.RawExtension` or `metav1.FieldsV1` are rewritten to JSON raw bytes for compatibility with existing JSON-assuming code.
- **Important symbols/config:**
  - `rawTypeTranscodeFuncs`: type-specific handlers for `runtime.RawExtension` and `metav1.FieldsV1`.
  - `transcodeRawTypes(v interface{})`: entry point; no-op on `nil`.
  - `transcoders` cache: memoizes per-`reflect.Type` transcoder with RW lock.
  - Recursive `getTranscoderLocked`: builds transcoders for arrays/interfaces/maps/pointers/slices/structs; uses placeholder caching early to break cycles.
  - `noop` transcoder: fast no-op for irrelevant types.
- **Dependencies:**
  - Reflection (`reflect`) and synchronization (`sync`).
  - K8s types: `runtime.RawExtension`, `metav1.FieldsV1`.
- **Integration role:** Invoked from `serializer.Decode` when `Transcode(true)` (default), preserving historical expectation that raw extension payload bytes are JSON-encoded.
- **Risks/edge cases:**
  - Reflection-heavy traversal may add overhead on deep/large object graphs.
  - Map handling iterates keys and values and may touch dynamic interface contents; behavior depends on runtime shapes.
  - Transcoding skipped for non-addressable values (`CanAddr()==false`) and nil raw payloads by design.
- **Study notes:** The cycle-safe cache pattern (`map[reflect.Type]**transcoder`) is central; it prevents recursive type graphs from stack overflow during transcoder construction.

