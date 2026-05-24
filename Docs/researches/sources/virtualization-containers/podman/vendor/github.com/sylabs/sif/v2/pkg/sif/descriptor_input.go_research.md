# Research: sources/virtualization-containers/podman/vendor/github.com/sylabs/sif/v2/pkg/sif/descriptor_input.go

Source group: `group-035502-d33d07ad8b52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/sylabs/sif/v2/pkg/sif/add.go`
- **Purpose:** Adds one new data object into an existing `FileImage`, updates descriptor table, then persists header/descriptors.
- **Important symbols/config:** `addOpts`, `AddOpt`, `OptAddDeterministic`, `OptAddWithTime`, `(*FileImage).AddObject`.
- **Dependencies:** `time.Now()` for default mtime, internal `f.isDeterministic()`, `f.writeDataObject`, `f.writeDescriptors`, `f.writeHeader`.
- **Integration role:** Mutation entrypoint for append-like object insertion using first free descriptor slot.
- **Risks:** Linear scan for free descriptor; fails with capacity exhaustion via downstream error. Metadata timestamps depend on deterministic mode and options; caller can unintentionally break reproducibility.
- **Study notes:** `ModifiedAt` is set after descriptor/data write, then header flushed last; ordering matters for crash consistency reasoning.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/sylabs/sif/v2/pkg/sif/arch.go`
- **Purpose:** Maps Go runtime arch strings to SIF header arch encoding and back.
- **Important symbols/config:** `archType [3]byte`, constants `hdrArch*`, `getSIFArch`, `(archType).GoArch`.
- **Dependencies:** None external; pure mapping logic.
- **Integration role:** Used in partition metadata encoding and header `Arch` tracking for primary system partition.
- **Risks:** Unknown arch falls back to `hdrArchUnknown`/`"unknown"`; new Go arch values require map updates.
- **Study notes:** Mapping tables are rebuilt each call (small overhead, acceptable at this scale).

## FILE: `sources/virtualization-containers/podman/vendor/github.com/sylabs/sif/v2/pkg/sif/buffer.go`
- **Purpose:** In-memory `ReadWriter`/`Truncate` backend for SIF operations (test or non-file usage).
- **Important symbols/config:** `Buffer{buf,pos}`, `ReadAt`, `Write`, `Seek`, `Truncate`, `Bytes`, `Len`; errors for negative offset/position and invalid whence.
- **Dependencies:** `io` interfaces and EOF semantics.
- **Integration role:** Implements package `ReadWriter` contract consumed by container create/load/edit paths.
- **Risks:** Not concurrency-safe; `Bytes()` exposes mutable slice view; position can exceed current length until next write (intentional but worth noting).
- **Study notes:** `Write` auto-grows with zero padding, matching file-like sparse extension behavior at logical level.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/sylabs/sif/v2/pkg/sif/create.go`
- **Purpose:** Core container creation flow, initial descriptor allocation, object writing, header/descriptors persistence.
- **Important symbols/config:** `nextAligned`, `writeDataObjectAt`, `(*FileImage).writeDataObject`, `createOpts` + `CreateOpt` variants, `createContainer`, `CreateContainer`, `CreateContainerAtPath`.
- **Dependencies:** `encoding/binary`, `math`, `os`, `time`, `github.com/google/uuid`; internal selector logic (`GetDescriptors`) for primary partition uniqueness.
- **Integration role:** Main constructor for valid on-disk/in-memory SIF layout, including initial object population and deterministic/reproducible modes.
- **Risks:** Descriptor capacity hard-limited (`< MaxUint32`); alignment overflow guarded; single primary partition enforced only through write path; partial-write crash safety not transactional.
- **Study notes:** Default descriptor table starts at offset `4096`, default capacity `48`; deterministic option zeroes UUID/time fields for reproducible artifacts.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/sylabs/sif/v2/pkg/sif/delete.go`
- **Purpose:** Deletes objects by ID/selector, optionally zeroes object payload and compacts trailing data region.
- **Important symbols/config:** `DeleteOpt` family (`OptDeleteZero`, `OptDeleteCompact`, deterministic/time opts), `DeleteObject`, `DeleteObjects`, `zeroReader`, `(*FileImage).zero`.
- **Dependencies:** Descriptor iteration via `withDescriptors`, storage truncate via `rw.Truncate`, timestamp logic.
- **Integration role:** Mutation path for removing descriptors and maintaining header counters/arch state.
- **Risks:** “Compact” only truncates end-of-data based on highest remaining object end; it does not repack internal holes. Zeroing may be expensive for large objects.
- **Study notes:** Removing a primary partition resets global header arch to unknown, preserving semantic consistency.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/sylabs/sif/v2/pkg/sif/descriptor.go`
- **Purpose:** Defines on-disk descriptor structure, metadata codecs, and public `Descriptor` accessors/readers.
- **Important symbols/config:** `rawDescriptor`, metadata structs (`partition`, `signature`, `cryptoMessage`, `sbom`, `ociBlob`), marshal adapters (`binaryMarshaler`, `binaryUnmarshaler`), `Descriptor` methods (`PartitionMetadata`, `SignatureMetadata`, `OCIBlobDigest`, `GetIntegrityReader`, etc.).
- **Dependencies:** `encoding/binary`, `crypto/*`, `hash`, `io`, `github.com/google/go-containerregistry/pkg/v1`.
- **Integration role:** Central schema/translation layer between raw bytes and typed SIF object metadata.
- **Risks:** `GetIntegrityReader` panics if binary encoding into buffer fails (expected impossible here). Metadata size constraints (`Name`, `Extra`) hard-fail on overflow.
- **Study notes:** OCI blob digest is accumulated lazily via hasher and serialized into descriptor `Extra`; null-terminated extra fields are handled on unmarshal.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/sylabs/sif/v2/pkg/sif/descriptor_input.go`
- **Purpose:** Builds validated `DescriptorInput` objects and option-driven metadata for new data objects.
- **Important symbols/config:** `descriptorOpts`, `DescriptorInputOpt`, group/link/alignment/name/time/metadata options, typed metadata options (`OptPartitionMetadata`, `OptSignatureMetadata`, etc.), `NewDescriptorInput`, `fillDescriptor`.
- **Dependencies:** `crypto`, `encoding`, `io`, `time`; uses arch mapping (`getSIFArch`) and metadata types from `descriptor.go`.
- **Integration role:** Front-door normalization/validation before object write in create/add paths.
- **Risks:** Type/option mismatch handled at runtime (`unexpectedDataTypeError`); unknown arch rejected; typo in error var name (`errUnknownArchitcture`) is cosmetic but may affect grep/discoverability.
- **Study notes:** Defaults are opinionated: group `1`, partition alignment `4096`, OCI object readers wrapped with `io.TeeReader` to compute digest while writing.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/sylabs/sif/v2/pkg/sif/load.go`
- **Purpose:** Loads SIF from `ReadWriter` or path, validates header/version, reads descriptor table, initializes group min-ID map.
- **Important symbols/config:** `isValidSif`, `loadContainer`, `LoadOpt` (`OptLoadWithFlag`, `OptLoadWithCloseOnUnload`), `LoadContainerFromPath`, `LoadContainer`, `UnloadContainer`.
- **Dependencies:** `encoding/binary`, `os`, `io`; internal `CurrentVersion`, `hdrMagic`.
- **Integration role:** Entrypoint for opening existing images for query/mutation.
- **Risks:** Strict version equality rejects unknown/newer versions; relies on descriptor counts/sizes from header without extra structural sanity checks in this file.
- **Study notes:** `LoadContainerFromPath` currently forces `closeOnUnload=true` regardless of `OptLoadWithCloseOnUnload` (path-based API behavior differs from `LoadContainer`).

## FILE: `sources/virtualization-containers/podman/vendor/github.com/sylabs/sif/v2/pkg/sif/select.go`
- **Purpose:** Descriptor selection/filtering framework and common selectors for querying objects.
- **Important symbols/config:** Errors (`ErrNoObjects`, `ErrObjectNotFound`, etc.), `DescriptorSelectorFunc`, selector builders (`WithID`, `WithGroupID`, `WithPartitionType`, `WithOCIBlobDigest`), `GetDescriptor(s)`, internal `withDescriptors`.
- **Dependencies:** Internal `Descriptor` model and metadata methods; OCI hash type `v1.Hash`.
- **Integration role:** Shared query substrate used by create/set/delete and likely higher-level APIs.
- **Risks:** Selection is linear scan across descriptor table; nil selector rejected; error semantics depend on wrapped errors.
- **Study notes:** `relativeID` is derived from per-group minimum ID (`minIDs`) and used in descriptor integrity calculation, so `populateMinIDs` correctness is important.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/sylabs/sif/v2/pkg/sif/set.go`
- **Purpose:** Mutates existing descriptor metadata/state (primary partition, generic metadata, OCI digest) with timestamp updates.
- **Important symbols/config:** `SetOpt` family, `SetPrimPart`, `SetMetadata`, `SetOCIBlobDigest`, errors `errNotPartition`, `errNotSystem`.
- **Dependencies:** Selector path (`getDescriptor`, `WithID`, `WithPartitionType`), metadata marshal/unmarshal, OCI hash `v1.Hash`.
- **Integration role:** Post-creation edit API for metadata and primary-partition semantics.
- **Risks:** Not transactional across descriptor/header writes; callers must handle partial failure scenarios. `SetPrimPart` toggles existing primary to system first, then sets new primary.
- **Study notes:** Deterministic mode propagates zero timestamp behavior here too, preserving reproducible modification outputs.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/sylabs/sif/v2/pkg/sif/sif.go`
- **Purpose:** Package core types/constants for SIF format: header schema, enums, `FileImage`, and base getters.
- **Important symbols/config:** Header constants (`hdrLaunchLen`, `hdrMagic`, version bytes), enum types (`DataType`, `FSType`, `PartType`, `FormatType`, `MessageType`, `SBOMFormat`), `ReadWriter` interface, `FileImage`, `isDeterministic`.
- **Dependencies:** `github.com/google/uuid`, `io`, `time`.
- **Integration role:** Foundational model used by all create/load/select/add/delete/set operations.
- **Risks:** `ReadWriter` requires `Truncate`; custom backends must implement full contract. Determinism check couples UUID+timestamps assumptions.
- **Study notes:** Integrity-protected header fields intentionally exclude mutable counters/offset-derived fields, matching signature stability expectations for selected core identity fields.

