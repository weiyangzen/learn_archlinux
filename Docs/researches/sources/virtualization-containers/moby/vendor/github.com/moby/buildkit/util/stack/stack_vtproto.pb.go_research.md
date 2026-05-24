# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/stack/stack_vtproto.pb.go

Source group: `group-033696-2aea6198e6e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/stack/compress.go`
- **Purpose:** Deduplicates and trims collected stack traces so error output is shorter and less repetitive.
- **Important symbols/config:**
  - `compressStacks(st []*Stack) []*Stack`: sorts by descending frame depth, then removes fully duplicated stacks and trims shared suffix frames.
  - `subFrames(a, b []*Frame) int`: counts matching frames from the end (common tail depth minus one).
  - `(*Frame).Equal(*Frame) bool`: equality by `File`, `Line`, `Name`.
- **Dependencies:** Go `slices` package (`SortFunc`, `Equal`) and local `Stack`/`Frame` types.
- **Integration role:** Called by `Traces` in `stack.go` as a final normalization step before formatting/printing.
- **Risks:**
  - `compressStacks` mutates input stack/frame slices in place (`st.Frames = ...`), which can surprise callers if they reuse originals.
  - Tail-trimming logic uses `maxIdx > 0`; single-frame overlap is intentionally not trimmed.
- **Study notes:** The algorithm optimizes for keeping the deepest stack as baseline and compacting others against it and previously kept outputs.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/stack/stack.go`
- **Purpose:** Captures, wraps, normalizes, and formats stack traces for errors in BuildKit.
- **Important symbols/config:**
  - `init()`: registers `*Stack` with `typeurl` (`stack.Stack+json`) and initializes helper-function registry.
  - `SetVersionInfo(v, r)`: sets package-level `version`/`revision` injected into captured stacks.
  - `Helper()`: marks call sites to be excluded from converted traces.
  - `Enable(err)`: adds `pkg/errors` stack if missing locally.
  - `Traces(err)` + `traces(err)`: walks wrapped/joined errors, extracts first available stack(s), then compresses.
  - `Formatter(err) fmt.Formatter`: `%+v` prints message + process/version/cmdline + frames.
  - `convertStack(errors.StackTrace) *Stack`: converts `pkg/errors` frames into protobuf `Stack`.
  - `Wrap(err, s)` / `withStackError`: attaches explicit `*Stack`.
- **Dependencies:** stdlib (`runtime`, `os`, `fmt`, `sync`, etc.), `github.com/pkg/errors`, `github.com/containerd/typeurl/v2`, and local protobuf types.
- **Integration role:** Central API used by callers to ensure errors carry structured stack metadata and are renderable in a compact multi-stack format.
- **Risks:**
  - Global mutable state (`helpers`, `version`, `revision`) may be overwritten by late callers; `version/revision` are not mutex-protected.
  - `traces` only takes first non-empty stack in `Unwrap() []error`, potentially hiding parallel branch context.
  - Parsing `MarshalText()` output from `pkg/errors` frames is format-sensitive.
- **Study notes:** This package bridges legacy `pkg/errors` stack traces into a stable protobuf model while preserving Go error wrapping semantics.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/stack/stack.pb.go`
- **Purpose:** Generated protobuf runtime types/descriptors for `Stack` and `Frame`.
- **Important symbols/config:**
  - `type Stack` fields: `Frames`, `Cmdline`, `Pid`, `Version`, `Revision`.
  - `type Frame` fields: `Name`, `File`, `Line`.
  - Generated methods: `Reset`, `ProtoReflect`, getters, descriptor bootstrap (`TypeBuilder`).
- **Dependencies:** `google.golang.org/protobuf` runtime (`protoreflect`, `protoimpl`) plus `reflect/sync/unsafe`.
- **Integration role:** Data model used by `stack.go` for in-memory representation and serialization compatibility.
- **Risks:**
  - Generated file; manual edits will be lost.
  - Uses `unsafe` internally via generated descriptor handling (normal for modern protobuf codegen).
- **Study notes:** Field tags and descriptor content define wire compatibility contract; changes should be made in `.proto` then regenerated.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/stack/stack.proto`
- **Purpose:** Source schema for structured stack traces.
- **Important symbols/config:**
  - `message Stack`: repeated `frames`, repeated `cmdline`, `pid`, `version`, `revision`.
  - `message Frame`: `Name`, `File`, `Line`.
  - `option go_package = "github.com/moby/buildkit/util/stack"`.
- **Dependencies:** Proto3 syntax and Go protobuf codegen pipeline.
- **Integration role:** Single source of truth for stack wire format consumed by generated `stack.pb.go` and vtproto extensions.
- **Risks:**
  - Field renumbering/removal would break compatibility.
  - Mixed field naming style (`Name/File/Line` capitalized) is unusual in proto and should be preserved carefully for compatibility.
- **Study notes:** Additive evolution (new fields with new numbers) is the safe path; keep existing numbers/types stable.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/stack/stack_vtproto.pb.go`
- **Purpose:** Generated high-performance protobuf helpers (vtprotobuf) for clone/equality/marshal/unmarshal/size operations.
- **Important symbols/config:**
  - `CloneVT`, `EqualVT`, `MarshalVT`, `MarshalToSizedBufferVT`, `SizeVT`, `UnmarshalVT` on both `Stack` and `Frame`.
  - Preserves `unknownFields` during clone/marshal/unmarshal for forward compatibility.
- **Dependencies:** `github.com/planetscale/vtprotobuf/protohelpers`, `google.golang.org/protobuf` runtime, stdlib `fmt/io`.
- **Integration role:** Performance-oriented serialization path for the same schema as `stack.pb.go`, reducing allocs and improving throughput.
- **Risks:**
  - Generated code complexity is high; debugging malformed wire input can be harder.
  - Manual edits are non-persistent and unsafe.
- **Study notes:** Wire-type checks and bounds checks in `UnmarshalVT` are key robustness points; behavior should match canonical protobuf semantics while being faster.

