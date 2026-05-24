# Research: sources/virtualization-containers/moby/daemon/internal/image/store_test.go

Source group: `group-032456-666da40bb2a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/moby/daemon/internal/image/fs.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/internal/image/fs.go)
- Purpose: Filesystem-backed `StoreBackend` for image config blobs and per-image metadata.
- Important symbols/configuration: `StoreBackend` interface; `fs` struct (`root`, `RWMutex`); fixed dirs `content/sha256` and `metadata/sha256`; `Set` uses `digest.FromBytes` + `atomicwriter.WriteFile`; `Get` verifies content hash matches requested digest.
- Dependencies: `os`/`filepath`; `github.com/opencontainers/go-digest`; `github.com/moby/sys/atomicwriter`; containerd logger for invalid digest entries during walk.
- Integration role: Persistence layer used by higher-level image `store` for create/get/delete, parent linkage, and flags (`lastUpdated`, `builtLocally`).
- Risks: Per-process mutex does not protect against external writers; `Delete` mixes `RemoveAll` and `Remove` and may expose race-y not-found behavior under concurrent deletes; metadata key is raw path component (no explicit sanitization here).
- Study notes: Strong integrity check on reads; currently only canonical sha256 walked/restored.

### [sources/virtualization-containers/moby/daemon/internal/image/fs_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/internal/image/fs_test.go)
- Purpose: Validates filesystem backend correctness and error behavior.
- Important symbols/configuration: `defaultFSStoreBackend`; tests for corruption detection (`TestFSGetInvalidData`), invalid root/setup, walker filtering, metadata lifecycle, empty data rejection, delete semantics.
- Dependencies: `gotest.tools` assertions; `opencontainers/go-digest`; stdlib crypto/hash for independent digest verification.
- Integration role: Locks in backend contract expected by `store` (`Get`/`Set`/`Walk`/metadata methods).
- Risks: Focuses mostly single-process behavior; no explicit concurrent access tests.
- Study notes: Useful map of intended error strings/wrapping (many upper-layer tests rely on these messages).

### [sources/virtualization-containers/moby/daemon/internal/image/image.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/internal/image/image.go)
- Purpose: Core image model types and constructors/helpers for parsing, cloning, and child image derivation.
- Important symbols/configuration: `ID` (digest alias), `V1Image`, `Image`, `Details`; `NewFromJSON` requires non-nil `RootFS`; `MarshalJSON` canonicalizes top-level key ordering via map roundtrip; `NewChildImage` appends diffID/history unless empty layer.
- Dependencies: OCI spec types (`ocispec`), Docker container config type, internal `layer` package.
- Integration role: Data model consumed by `store` create/get/restore paths and by export/load abstractions.
- Risks: `Clone` assumes `RootFS` non-nil (would panic if violated); `NewChildImage` dereferences `child.ContainerConfig` without nil guard.
- Study notes: `rawJSON` caches original bytes for immutability expectations; `computedID` is distinct from legacy V1 `ID` field.

### [sources/virtualization-containers/moby/daemon/internal/image/image_os.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/internal/image/image_os.go)
- Purpose: Host OS compatibility gate.
- Important symbols/configuration: `CheckOS(os string)` uses case-insensitive compare against `runtime.GOOS`; wraps mismatch as `errdefs.InvalidParameter`.
- Dependencies: `runtime`, `strings`, internal `errdefs`.
- Integration role: Called during image restore/create before layer retrieval.
- Risks: Strict host-match policy; no cross-OS tolerance in this path.
- Study notes: Error type shaping matters for API-level classification.

### [sources/virtualization-containers/moby/daemon/internal/image/image_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/internal/image/image_test.go)
- Purpose: Verifies image JSON parsing, marshal key order stability, runtime defaults, and child-image behavior.
- Important symbols/configuration: `sampleImageJSON`; `TestMarshalKeyOrder`; `TestNewChildImageFromImageWithRootFS` checks rootfs copy-not-mutate and history append.
- Dependencies: `gotest.tools`, `go-cmp`, container/layer packages.
- Integration role: Protects serialization compatibility and builder-related image mutation semantics.
- Risks: Nil `ContainerConfig`/`RootFS` edge cases are not exercised.
- Study notes: Confirms default OS fallback to host when unset.

### [sources/virtualization-containers/moby/daemon/internal/image/rootfs.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/internal/image/rootfs.go)
- Purpose: Minimal RootFS model for layer-based images.
- Important symbols/configuration: `TypeLayers`; `RootFS{Type, DiffIDs}`; `Append`, `Clone`, `ChainID`.
- Dependencies: internal `layer` types and OCI `identity.ChainID`.
- Integration role: Used by image creation/restoration to bind image config to layer-store chain IDs.
- Risks: No validation on append order/content; correctness depends on upstream config integrity.
- Study notes: `Clone` uses `slices.Clone`, preventing shared backing-array mutation bugs.

### [sources/virtualization-containers/moby/daemon/internal/image/store.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/internal/image/store.go)
- Purpose: In-memory + persistent image index coordinating config storage, parent/child graph, digest lookup, and layer retain/release.
- Important symbols/configuration: `Store` interface; `store` fields (`images`, `fs`, `digestSet`, `lss`); `restore` two-pass load (images then child links); metadata keys `parent`, `lastUpdated`, `builtLocally`; `Search` via digest prefixes.
- Dependencies: `StoreBackend`, layer store (`LayerGetReleaser`), `digestset`, `errdefs`, containerd log.
- Integration role: Main daemon-side image registry abstraction used for CRUD, search, and lifecycle bookkeeping.
- Risks: Some filesystem-operation errors are ignored (`fs.Delete`, `DeleteMetadata` in delete flow); `imagesMap` holds read lock while calling `Get` (re-enters backend IO); parent metadata returned as raw bytes cast to `ID` with TODO validation.
- Study notes: `Create` enforces history non-empty-layer count vs `rootfs.diff_ids`; OS check blocks incompatible images from layer binding/restoration.

### [sources/virtualization-containers/moby/daemon/internal/image/store_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/internal/image/store_test.go)
- Purpose: Validates store lifecycle: create/restore/search/delete/parenting/lastUpdated/len.
- Important symbols/configuration: `defaultImageStore`; `mockLayerGetReleaser`; restore test includes intentionally invalid JSON blob to confirm skip-with-log behavior.
- Dependencies: `gotest.tools`; `containerd/errdefs` classifiers; internal layer package.
- Integration role: Defines observable store API behavior and error typing across common flows.
- Risks: Mock layer store always succeeds, so layer failure paths and release side effects are not deeply covered.
- Study notes: Confirms digest-prefix search behavior pre/post delete and parent reset logic when reparenting.

