# Research: sources/virtualization-containers/podman/vendor/github.com/moby/buildkit/util/stack/stack_vtproto.pb.go

Source group: `group-035328-9f04d7ceeffd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/github.com/moby/buildkit/util/stack/compress.go`
- **Purpose:** Deduplicates/compresses multiple captured stacks by removing repeated tail frames and skipping exact duplicates.
- **Important symbols/config:** `compressStacks`, `subFrames`, `(*Frame).Equal`; uses `slices.SortFunc` to process longer stacks first.
- **Dependencies:** Go stdlib `slices`; local `Stack`/`Frame` types.
- **Integration role:** Called by `Traces()` in `stack.go` to reduce noisy repeated traces before formatting/transport.
- **Risks:** Mutates input stacks in place (`st.Frames = ...`), so callers sharing references can observe side effects; matching logic is O(n² * frame-depth); `subFrames` returns “matches-1” style index, which is easy to misread/off-by-one during maintenance.
- **Study notes:** Validate expected behavior with table tests for 0/1/full/partial suffix matches and mixed `Pid/Version/Cmdline`.

## `sources/virtualization-containers/podman/vendor/github.com/moby/buildkit/util/stack/stack.go`
- **Purpose:** Core stack-trace utilities for wrapping errors, extracting trace data, formatting traces, and attaching process/build metadata.
- **Important symbols/config:**  
  - `SetVersionInfo(v, r)` sets global `version`/`revision`.  
  - `Helper()` records helper functions to omit from traces.  
  - `Enable(err)` adds `errors.WithStack` when no local stack exists.  
  - `Wrap(err, *Stack)` attaches explicit stack via `withStackError`.  
  - `Traces`/`traces` collect stacks from wrapped/joined errors and compress them.  
  - `Formatter(err)` implements `%+v` pretty-print with stack frames.
- **Dependencies:** `github.com/pkg/errors`, `github.com/containerd/typeurl/v2`, runtime/os/strconv/strings/sync from stdlib.
- **Integration role:** Bridge between runtime/pkg-errors stack capture and protobuf `Stack` model; provides human-readable output and type registration for serialization (`typeurl.Register` in `init`).
- **Risks:**  
  - Global `version`/`revision` are unsynchronized (potential data race if set/read concurrently).  
  - `traces` intentionally keeps only first non-empty stack from `Unwrap() []error` (can hide sibling error stacks).  
  - `hasLocalStackTrace` only checks `errors.StackTrace`, not custom `StackTrace() *Stack`, so behavior can be surprising for custom wrappers.  
  - `convertStack` depends on `errors.Frame.MarshalText()` format parsing.
- **Study notes:** Check call sites of `SetVersionInfo`, `Enable`, and `%+v` formatting to confirm intended concurrency and multi-error visibility.

## `sources/virtualization-containers/podman/vendor/github.com/moby/buildkit/util/stack/stack.pb.go`
- **Purpose:** Canonical protobuf-generated Go types and descriptors for `Stack` and `Frame`.
- **Important symbols/config:** Message structs (`Stack`, `Frame`), getters, descriptor/init plumbing, raw descriptor gzip path.
- **Dependencies:** `google.golang.org/protobuf` runtime (`protoreflect`, `protoimpl`) plus `reflect/sync/unsafe`.
- **Integration role:** Defines wire-compatible schema implementation used across serialization boundaries; base type that `typeurl` registration and vtproto extensions operate on.
- **Risks:** Generated file (`DO NOT EDIT`); regen drift risk if `stack.proto`, `protoc`, or plugin versions change.
- **Study notes:** Field naming in proto (`Name`, `File`, `Line`) yields capitalized field identifiers, which may differ from usual lowercase proto style expectations.

## `sources/virtualization-containers/podman/vendor/github.com/moby/buildkit/util/stack/stack.proto`
- **Purpose:** Source-of-truth schema for stack payloads.
- **Important symbols/config:**  
  - `Stack { repeated Frame frames; repeated string cmdline; int32 pid; string version; string revision }`  
  - `Frame { string Name; string File; int32 Line }`  
  - `option go_package = "github.com/moby/buildkit/util/stack"`.
- **Dependencies:** Proto3 syntax/toolchain.
- **Integration role:** Drives generation of both standard protobuf code (`stack.pb.go`) and vtprotobuf optimized code (`stack_vtproto.pb.go`).
- **Risks:** Schema changes affect wire compatibility; uppercase proto field names are unusual and should be changed only with compatibility planning.
- **Study notes:** Treat as authoritative; regenerate both generated files together after edits.

## `sources/virtualization-containers/podman/vendor/github.com/moby/buildkit/util/stack/stack_vtproto.pb.go`
- **Purpose:** vtprotobuf-generated fast-path methods for clone/equality/marshal/size/unmarshal.
- **Important symbols/config:** `CloneVT`, `EqualVT`, `MarshalVT`, `MarshalToSizedBufferVT`, `SizeVT`, `UnmarshalVT` for both `Stack` and `Frame`.
- **Dependencies:** `github.com/planetscale/vtprotobuf/protohelpers`, `google.golang.org/protobuf/proto` and `protoimpl`.
- **Integration role:** Performance-oriented serialization path for same `Stack`/`Frame` schema, reducing allocations and improving throughput in hot paths.
- **Risks:** Generated file (`DO NOT EDIT`); must stay version-aligned with `stack.proto` and `stack.pb.go`; decoding paths append slices and preserve unknown fields, so malformed/high-volume inputs can still drive memory growth.
- **Study notes:** If performance tuning is needed, benchmark call sites to confirm VT methods are actually used instead of default protobuf marshal/unmarshal.

