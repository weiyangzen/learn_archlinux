# Research: sources/virtualization-containers/buildah/vendor/github.com/sylabs/sif/v2/pkg/sif/descriptor_input.go

Source group: `group-027845-fdde6188830b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/github.com/sylabs/sif/v2/pkg/sif/add.go`
- **Purpose:** Adds one new SIF data object plus descriptor, then persists descriptor table and global header updates.
- **Important symbols/config:** `addOpts`, `AddOpt`, `OptAddDeterministic`, `OptAddWithTime`, `(*FileImage).AddObject`.
- **Dependencies:** `time` for default mod time, `fmt` for wrapped errors; relies on `f.writeDataObject`, `f.writeDescriptors`, `f.writeHeader`.
- **Integration role:** Mutation entrypoint used after container load/create; coordinates descriptor slot selection and file-level `ModifiedAt`.
- **Risks:** No concurrency protection; first-free descriptor scan depends on in-memory `f.rds` state; if capacity exhausted, failure comes indirectly from `writeDataObject`.
- **Study notes:** Determinism behavior is centralized here: non-deterministic images default to `time.Now()`, deterministic images default to zero time unless overridden.

## `sources/virtualization-containers/buildah/vendor/github.com/sylabs/sif/v2/pkg/sif/arch.go`
- **Purpose:** Converts between Go runtime arch strings and compact SIF header arch codes.
- **Important symbols/config:** `archType`, `hdrArch*` constants, `getSIFArch`, `(archType).GoArch`.
- **Dependencies:** None beyond package-local types/constants.
- **Integration role:** Used when writing/reading partition metadata and global header architecture.
- **Risks:** Unknown arch silently maps to `unknown`; map literals are rebuilt per call (minor alloc overhead).
- **Study notes:** Header stores architecture as a fixed 3-byte token, not raw Go arch string.

## `sources/virtualization-containers/buildah/vendor/github.com/sylabs/sif/v2/pkg/sif/buffer.go`
- **Purpose:** In-memory `ReadWriter` implementation for SIF operations without filesystem I/O.
- **Important symbols/config:** `Buffer`, `NewBuffer`, `ReadAt`, `Write`, `Seek`, `Truncate`, `Bytes`, `Len`; errors for negative offset/position and invalid whence.
- **Dependencies:** `io`, `errors`.
- **Integration role:** Drop-in backend for `CreateContainer` / `LoadContainer` via `ReadWriter` interface.
- **Risks:** Not thread-safe; `Bytes()` exposes backing slice; `Truncate` does not clamp `pos` (later writes can regrow buffer).
- **Study notes:** Behavior mimics file-like random access closely enough for tests and in-memory transformations.

## `sources/virtualization-containers/buildah/vendor/github.com/sylabs/sif/v2/pkg/sif/create.go`
- **Purpose:** Core container creation path and low-level write routines for data objects, descriptors, and header.
- **Important symbols/config:** `nextAligned`, `writeDataObjectAt`, `(*FileImage).writeDataObject`, `createOpts` + `CreateOpt` family, `createContainer`, `CreateContainer`, `CreateContainerAtPath`; defaults: descriptor offset `4096`, capacity `48`, random UUID, current time.
- **Dependencies:** `encoding/binary`, `io`, `math`, `os`, `time`, `github.com/google/uuid`.
- **Integration role:** Foundation for initial SIF layout, descriptor capacity management, primary partition/arch initialization, and persistence order.
- **Risks:** Negative descriptor capacity is not explicitly validated; write path is non-transactional (partial writes possible on failure); `CreateContainerAtPath` uses mode `0o755` (exec bit may be unnecessary).
- **Study notes:** `DataSize` is recomputed from descriptors before each add, then incremented by padded size; alignment and overflow handling are explicit.

## `sources/virtualization-containers/buildah/vendor/github.com/sylabs/sif/v2/pkg/sif/delete.go`
- **Purpose:** Deletes selected objects, optionally zeroes payload bytes and optionally compacts trailing file space.
- **Important symbols/config:** `zeroReader`, `(*FileImage).zero`, `deleteOpts`, `DeleteOpt` family, `DeleteObject`, `DeleteObjects`.
- **Dependencies:** `io`, `time`, `fmt`; selector/internals from `select.go`.
- **Integration role:** Primary removal API; updates descriptor free count, header mod time, and primary-arch reset when needed.
- **Risks:** `minIDs` map is not recomputed after deletions, which can skew later `relativeID` calculations; compaction only truncates file end (no hole packing); non-atomic descriptor/header writes.
- **Study notes:** Deletion is descriptor reset (`rawDescriptor{}`) plus optional data wipe, not full in-place reorganization.

## `sources/virtualization-containers/buildah/vendor/github.com/sylabs/sif/v2/pkg/sif/descriptor.go`
- **Purpose:** Defines on-disk descriptor model, typed metadata codecs, and public descriptor accessors/readers.
- **Important symbols/config:** `rawDescriptor`, metadata structs (`partition`, `signature`, `cryptoMessage`, `sbom`, `ociBlob`), `Descriptor` methods (`PartitionMetadata`, `SignatureMetadata`, `OCIBlobDigest`, `GetIntegrityReader`, etc.), `setName`, `setExtra`.
- **Dependencies:** `encoding/binary`, `encoding`, `crypto/*`, `hash`, `io`, `time`, `github.com/google/go-containerregistry/pkg/v1`.
- **Integration role:** Central schema translation layer between raw bytes and typed SIF object semantics.
- **Risks:** Metadata unmarshalling relies on caller-provided unmarshaler handling fixed-width padded fields; `GetIntegrityReader` panics if binary encoding unexpectedly fails (assumed impossible with `bytes.Buffer`).
- **Study notes:** OCI blob support can compute digest during write (`io.TeeReader`) and later persist/recover via descriptor `Extra` bytes.

## `sources/virtualization-containers/buildah/vendor/github.com/sylabs/sif/v2/pkg/sif/descriptor_input.go`
- **Purpose:** Builder/config layer for new object descriptors before writing into a SIF image.
- **Important symbols/config:** `descriptorOpts`, `DescriptorInputOpt` family (`OptGroupID`, `OptLinkedID`, `OptPartitionMetadata`, `OptSignatureMetadata`, etc.), `DescriptorInput`, `NewDescriptorInput`, `fillDescriptor`, `DefaultObjectGroup = 1`, `unexpectedDataTypeError`.
- **Dependencies:** `io`, `time`, `encoding`, `crypto`, package-local metadata types.
- **Integration role:** Validates type-specific metadata and default behaviors (grouping, alignment, OCI digest capture) used by creation/add paths.
- **Risks:** `OptObjectAlignment` has no sanity checks; typo in `errUnknownArchitcture` name suggests low-impact maintenance rough edge; custom `OptMetadata` can bypass stricter typed option checks.
- **Study notes:** For `DataOCIRootIndex`/`DataOCIBlob`, input reader is wrapped with `io.TeeReader` so digest is accumulated transparently during object write.

## `sources/virtualization-containers/buildah/vendor/github.com/sylabs/sif/v2/pkg/sif/load.go`
- **Purpose:** Loads SIF from `ReadWriter` or path, validates header/version, reads descriptor table, and initializes runtime indexes.
- **Important symbols/config:** `isValidSif`, `loadContainer`, `populateMinIDs`, `loadOpts` + `LoadOpt` family, `LoadContainerFromPath`, `LoadContainer`, `UnloadContainer`.
- **Dependencies:** `encoding/binary`, `io`, `os`, `errors`, `fmt`.
- **Integration role:** Entrypoint for existing images; sets `minIDs` needed by descriptor-relative integrity logic.
- **Risks:** Validation checks magic/version only (no deeper structural validation here); path loader defaults to `os.O_RDWR` which may be broader than read-only use cases.
- **Study notes:** `closeOnUnload` semantics differ slightly by constructor but are normalized before returning `FileImage`.

## `sources/virtualization-containers/buildah/vendor/github.com/sylabs/sif/v2/pkg/sif/select.go`
- **Purpose:** Descriptor query/selection framework and common selectors for ID/type/group/partition/digest.
- **Important symbols/config:** Errors (`ErrNoObjects`, `ErrObjectNotFound`, etc.), `DescriptorSelectorFunc`, selector constructors (`WithID`, `WithGroupID`, `WithPartitionType`, `WithOCIBlobDigest`), `GetDescriptor(s)`, `withDescriptors`, `WithDescriptors`.
- **Dependencies:** `errors`, `fmt`, OCI hash type from `go-containerregistry/v1`.
- **Integration role:** Shared filtering primitive used by read and mutation APIs (`delete`, `set`, add checks).
- **Risks:** `descriptorFromRaw` uses `minIDs` map state; stale map can impact `relativeID`; `WithDescriptors` stops at first `fn(d)==true` by design, which is easy to misread.
- **Study notes:** `multiSelectorFunc` is AND-composition of selectors; selector errors short-circuit iteration.

## `sources/virtualization-containers/buildah/vendor/github.com/sylabs/sif/v2/pkg/sif/set.go`
- **Purpose:** Mutates existing descriptor metadata and partition primacy; updates descriptor and header modification timestamps.
- **Important symbols/config:** `setOpts`, `SetOpt` family, `SetPrimPart`, `SetMetadata`, `SetOCIBlobDigest`, `errNotPartition`, `errNotSystem`.
- **Dependencies:** `time`, `encoding`, `errors`, `fmt`, OCI hash type.
- **Integration role:** Post-creation edit API for metadata and primary system partition state.
- **Risks:** Two-step persistence (descriptors then header) can leave partial state on write failure; no explicit synchronization for concurrent mutation.
- **Study notes:** `SetPrimPart` demotes existing primary system partition before promoting target and updates global header `Arch` accordingly.

## `sources/virtualization-containers/buildah/vendor/github.com/sylabs/sif/v2/pkg/sif/sif.go`
- **Purpose:** Core SIF model definitions: constants, enums, header layout, `ReadWriter` contract, and `FileImage` getters.
- **Important symbols/config:** Header magic/version constants, `DataType`/`FSType`/`PartType`/`FormatType`/`MessageType`/`SBOMFormat`, `header`, `FileImage`, `isDeterministic`.
- **Dependencies:** `bytes`, `io`, `time`, `fmt`, `github.com/google/uuid`.
- **Integration role:** Structural backbone used by every other file in this package.
- **Risks:** `descrGroupMask`-based encoding is subtle and easy to misuse in external extensions; deterministic detection depends strictly on nil UUID + zero timestamps.
- **Study notes:** Integrity reader for header intentionally covers launch script, magic, version, and UUID only, matching SIF integrity design boundaries.

