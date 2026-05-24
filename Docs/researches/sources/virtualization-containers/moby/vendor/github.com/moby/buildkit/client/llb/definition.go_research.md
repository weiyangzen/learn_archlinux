# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/llb/definition.go

Source group: `group-033550-38e7c5335297`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/llb/async.go`
- **Purpose:** Adds lazy/asynchronous state transformation (`State.Async`) with deduplicated execution and error-to-vertex adaptation.
- **Important symbols/config:** `asyncState{f, prev, g}`, `Do()`, `Vertex()/ToInput()` forwarding, `errVertex` implementing `Vertex` and always failing.
- **Dependencies:** `flightcontrol.CachedGroup[State]` for single-flight/caching; `pb` and `digest` for `Vertex` interface compatibility.
- **Integration role:** Lets image/meta resolution or other expensive state rewrites happen at marshal/resolve time without changing the `State` API shape.
- **Risks:** `Do` uses fixed key `""`; caching granularity is per `asyncState` instance, not per constraints values. If callback behavior depends on varying constraints, reuse semantics must be intentional.
- **Study notes:** Error propagation is explicit: async failure becomes `errVertex`, so later graph traversal fails consistently via `Validate/Marshal`.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/llb/definition.go`
- **Purpose:** Rehydrates a `Vertex` graph from marshaled `pb.Definition` bytes.
- **Important symbols/config:** `DefinitionOp` maps (`ops/defs/metas/sources/platforms`), `dgst/index` head pointer, `inputCache` (`bkmaps.SyncMap`) for reused child `DefinitionOp`s.
- **Dependencies:** `proto.Unmarshal`, `pb.Op`/`pb.Definition`, OCI platform spec, `errors`.
- **Integration role:** Enables round-trip: marshal LLB -> ship/store -> reconstruct LLB vertex chain for reuse/introspection.
- **Risks:** Constructor derives `dgst/index` from the last serialized op’s first input; malformed/edge definitions can fail or point unexpectedly. Shared maps across child `DefinitionOp`s require lock discipline (present via `mu`).
- **Study notes:** `Output()` returns nil for scratch (`dgst==""`), and `Inputs()` memoizes child vertices by digest+output index to avoid repeated object creation.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/llb/diff.go`
- **Purpose:** Implements filesystem diff op (`lower` vs `upper`) and user-facing `Diff()` helper.
- **Important symbols/config:** `DiffOp`, `NewDiff()` adds `pb.CapDiffOp`, `Marshal()` sets `proto.Platform=nil` (platform-agnostic op).
- **Dependencies:** `MarshalConstraints`, `deterministicMarshal`, `pb.DiffOp`.
- **Integration role:** Canonical building block for patch-style workflows; pairs with `Merge()` for cache-friendly composition.
- **Risks:** `Validate()` is no-op; semantic checks are deferred to lower layers. `Diff()` has scratch shortcuts that can mask accidental nil-output inputs.
- **Study notes:** Input indexes are assigned dynamically with `pb.Empty` sentinel when either side is scratch.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/llb/exec.go`
- **Purpose:** Core execution vertex for `State.Run`, including mounts, env/meta, network/security, secrets/SSH/CDI, and capability advertisement.
- **Important symbols/config:** `ExecOp`, `mount`, `AddMount/GetMount`, `Marshal()`, `getMountIndexFn`, `RunOption` family (`Args`, `AddMount`, `AddSecret`, `AddSSHSocket`, `WithProxy`, `ValidExitCodes`, etc.).
- **Dependencies:** `pb.ExecOp`/`pb.Meta`/`pb.Mount`, `system.DefaultPathEnv`, metadata getters from `meta.go`, deterministic marshal/cache.
- **Integration role:** Translates high-level run options into stable protobuf op + inputs/outputs; deduplicates identical mount inputs and computes output indexes.
- **Risks:** `e.mounts` is sorted in-place during marshal/input/index lookup; concurrent mutation would be unsafe. Validation relies on metadata getters returning non-empty args/cwd. Capability flags are critical; missing flags can cause backend incompatibility.
- **Study notes:** PATH defaulting is capability-gated and OS-aware; non-sandbox network/security opt-ins trigger additional caps.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/llb/fileop.go`
- **Purpose:** File mutation DSL (`Mkdir`, `Mkfile`, `Symlink`, `Rm`, `Copy`) and marshal path to `pb.FileOp`.
- **Important symbols/config:** `FileAction` linked chain, `CopyInput` polymorphism (`State` or `FileAction.WithState`), `CopyInfo`/`MkdirInfo`/`RmInfo`, `normalizePath`, `marshalState` with relative references.
- **Dependencies:** `pb.FileOp`/`pb.FileAction*`, path/filepath utils, `errors`.
- **Integration role:** Provides declarative, composable filesystem edits without running a container exec.
- **Risks:** In `FileOp.Marshal`, cap-adder loop runs before actions are built (`state.actions` initially empty), so capability collection appears ineffective from this snippet. Also `fileActionCopy.addCaps` dereferences `a.info.Mode` without nil-check when evaluating `ModeStr`.
- **Study notes:** `Copy.sourcePath` resolves relative source paths against source state dir, not destination state dir; this matters for chained copy semantics.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/llb/marshal.go`
- **Purpose:** Definition serialization helpers and generic marshal cache implementation.
- **Important symbols/config:** `Definition`/`ToPB`/`FromPB`, `Head()`, `ReadFrom/WriteTo`, `MarshalConstraints()`, `MarshalCache`.
- **Dependencies:** `pb`, `proto` deterministic marshaling, `platforms`, containerd `ErrNotFound`.
- **Integration role:** Shared plumbing used by all vertex types to produce stable bytes/digests and cache per-constraints marshal results.
- **Risks:** `MarshalCache` keys by `*Constraints` pointer identity, not value equality; equivalent-but-distinct constraint objects miss cache, and mutable pointer contents can create subtle reuse behavior.
- **Study notes:** `MarshalConstraints` clones worker filters, merges metadata, and guarantees default platform if unset.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/llb/merge.go`
- **Purpose:** Multi-input overlay merge op and helper `Merge()`.
- **Important symbols/config:** `MergeOp`, `Validate(len>=2)`, `Marshal()` with `pb.MergeOp`, helper behavior for scratch filtering.
- **Dependencies:** `pb`, deterministic marshal/cache.
- **Integration role:** Combines independent filesystem deltas, especially alongside `Diff`, to reduce cache coupling across unrelated changes.
- **Risks:** Ordering of inputs affects merge semantics/cache key; caller must preserve intended precedence.
- **Study notes:** Helper short-circuits zero/one effective input to `Scratch`/single state for simpler graphs.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/llb/meta.go`
- **Purpose:** State metadata/value system for exec context (env, dir, args, user, hostname, network/security, ulimits, platform).
- **Important symbols/config:** context-key constants, state option constructors (`AddEnv`, `Dir`, `User`, `Network`, etc.), getters (`getEnv/getDir/...`), `EnvList` persistent structure.
- **Dependencies:** `google/shlex`, `platforms.Normalize`, `pb` ulimit/net/security enums.
- **Integration role:** Decouples declarative state metadata from concrete ops; `exec.go`, `fileop.go`, `source.go` resolve these values during marshal.
- **Risks:** `shlexf` swallows parse errors (`TODO`), potentially yielding empty/partial args silently. Closure in `dirf` mutates captured `value`; reuse assumptions should be checked carefully.
- **Study notes:** `EnvList` is immutable/chain-based with lazy materialization (`sync.Once`), preserving overwrite/delete order deterministically.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/llb/resolver.go`
- **Purpose:** Small option helpers for image source resolution behavior.
- **Important symbols/config:** `WithMetaResolver`, `ResolveDigest`, `WithLayerLimit`, `WithImageChecksum`, alias `ImageMetaResolver`.
- **Dependencies:** `sourceresolver`, `digest`.
- **Integration role:** Bridges user options into `ImageInfo` fields consumed by `source.go` image constructor logic.
- **Risks:** Mostly thin setters; correctness depends on downstream enforcement in `Image(...)`.
- **Study notes:** `ResolveDigest(true)` is key for pinning tag refs to immutable digests before marshal.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/llb/source.go`
- **Purpose:** Source vertex layer for `Image`, `Git`, `Local`, `HTTP`, OCI layout/blob and related options/capability flags.
- **Important symbols/config:** `SourceOp`, `NewSource/Marshal`, constructors (`Image`, `Git`, `Local`, `HTTP`, `OCILayout`, `ImageBlob`, `OCILayoutBlob`), many option structs and `addCap`.
- **Dependencies:** `reference` parsing, `sourceresolver`, `gitutil`, `sshutil`, `apicaps`, `pb` attr/cap constants.
- **Integration role:** Entry points from external content into LLB graph; emits source identifiers + attrs that backend understands.
- **Risks:** `Image(..., metaResolver)` has async branches and one path uses `context.TODO()` for resolve call (ignores caller cancellation/deadline). `SourceOp.Marshal` mutates attrs for local unique IDs; behavior depends on op reuse/caching.
- **Study notes:** Non-platform-specific sources clear `proto.Platform`; image/OCI layout keep platform specificity. Capability tagging is pervasive and essential for feature negotiation.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/llb/sourcemap.go`
- **Purpose:** Tracks source file/range provenance and attaches it to vertex digests for diagnostics/debug UX.
- **Important symbols/config:** `SourceMap`, `SourceLocation`, `sourceMapCollector{maps,index,locations}`, `Location()` constraints option, `Marshal()` to `pb.Source`.
- **Dependencies:** `pb.Source`/`pb.Location`, digest map, optional nested state marshaling.
- **Integration role:** Enables backend/user-facing errors to reference original authoring source (e.g., Dockerfile line mappings).
- **Risks:** `equalSourceMap` compares definition tails and may index last element without fully guarding empty-definition cases when both definitions are non-nil.
- **Study notes:** Collector deduplicates maps by pointer first, then content equality fallback, then emits per-digest location arrays with source indices.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/llb/state.go`
- **Purpose:** Central immutable LLB graph API: `State`, `Output`, `Vertex`, constraints, metadata merge, marshal traversal.
- **Important symbols/config:** `State` chain (`out/prev/key/value/async`), `Marshal()`/recursive `marshal(...)`, `Run`, `File`, metadata/constraint options, `output.ToInput`.
- **Dependencies:** `pb`, `platforms`, `identity` for default local unique IDs, `apicaps`, OCI platform spec.
- **Integration role:** Orchestrates every op type into a final `Definition`; responsible for top-level synthetic head op and aggregated cap metadata.
- **Risks:** Recursive marshal relies on vertex DAG assumptions; very deep chains could stress recursion depth. Async state value resolution can hide errors until marshal-time.
- **Study notes:** `mergeMetadata` is union/override style (caps ORed, descriptions merged, export-cache replaced). `NewState(nil)` + `Dir("/")` defines scratch baseline behavior.

