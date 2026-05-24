# Research: sources/virtualization-containers/skopeo/vendor/github.com/sylabs/sif/v2/pkg/sif/descriptor_input.go

Source group: `group-037420-8ff728f88627`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `add.go`
- Purpose: Adds one new SIF data object plus descriptor into an existing `FileImage`, then persists descriptor table and global header.
- Important symbols/configuration: `AddOpt`, `OptAddDeterministic`, `OptAddWithTime`, `FileImage.AddObject`; default modification time is `time.Now()` unless image is deterministic (`isDeterministic()`), then zero time.
- Dependencies: `DescriptorInput`, `FileImage.writeDataObject`, `writeDescriptors`, `writeHeader`.
- Integration role: Mutation entrypoint for append-like object insertion in the SIF lifecycle.
- Risks/study notes: First free descriptor is found by linear scan; capacity enforcement is deferred to `writeDataObject`. Header `ModifiedAt` is written after descriptor/object writes, so failed late writes can leave partial on-disk mutation.

### `arch.go`
- Purpose: Encodes/decodes CPU architecture between Go arch strings and compact SIF header representation (`archType`).
- Important symbols/configuration: `hdrArch*` constants, `getSIFArch`, `(archType).GoArch`.
- Dependencies: Used by partition metadata and header architecture fields.
- Integration role: Normalizes arch identity at SIF boundary.
- Risks/study notes: Unknown archs silently map to `hdrArchUnknown` / `"unknown"`; map is rebuilt per call (small cost, but repeated allocation pattern).

### `buffer.go`
- Purpose: In-memory `ReadWriter` implementation for SIF operations (supports `ReaderAt`, `WriteSeeker`, `Truncate`).
- Important symbols/configuration: `Buffer{buf,pos}`, `ReadAt`, `Write`, `Seek`, `Truncate`, `Bytes`, `Len`; custom errors for negative offsets/positions and invalid whence.
- Dependencies: `io` interfaces; can back `CreateContainer`/`LoadContainer` without filesystem I/O.
- Integration role: Test/embedded storage backend for SIF read-write logic.
- Risks/study notes: Not concurrency-safe; `Bytes()` exposes internal slice alias; seeking far beyond end then writing grows buffer with zero-filled gap.

### `create.go`
- Purpose: Creates new SIF images, writes header/descriptors/data, and provides path-based constructor.
- Important symbols/configuration: `nextAligned`, `writeDataObjectAt`, `createOpts` + `CreateOpt*`, defaults in `CreateContainer` (`descriptorsOffset=4096`, `descriptorCapacity=48`, random UUID, `time.Now()`), deterministic override options.
- Dependencies: `encoding/binary`, `uuid`, `io`, `os`, `math`; relies on `DescriptorInput.fillDescriptor`.
- Integration role: Primary image initialization path; also shared data-write machinery used by later mutations (`writeDataObject`).
- Risks/study notes: Descriptor capacity must be `< MaxUint32`; primary partition uniqueness enforced during write; `CreateContainerAtPath` uses mode `0o755` and removes file on creation failure.

### `delete.go`
- Purpose: Deletes one or many objects by selector, with optional zeroing and tail compaction.
- Important symbols/configuration: `DeleteOpt`, `OptDeleteZero`, `OptDeleteCompact`, `OptDeleteDeterministic`, `DeleteObject`, `DeleteObjects`; `zeroReader` for overwrite.
- Dependencies: Selection layer (`withDescriptors`, `WithID`), descriptor/header persistence (`writeDescriptors`, `writeHeader`), `rw.Truncate`.
- Integration role: Core object-removal mutation API.
- Risks/study notes: “Compact” only recomputes end-of-data and truncates file tail; internal holes are not relocated/defragmented. Deleting a primary system partition resets header arch to unknown.

### `descriptor.go`
- Purpose: Defines on-disk descriptor structure, typed metadata encoding/decoding, and high-level `Descriptor` accessors/readers.
- Important symbols/configuration: `rawDescriptor`, metadata structs (`partition`, `signature`, `cryptoMessage`, `sbom`, `ociBlob`), `setName`, `setExtra`, typed metadata methods (`PartitionMetadata`, `SignatureMetadata`, `OCIBlobDigest`), integrity readers.
- Dependencies: `encoding/binary`, `encoding` interfaces, `crypto` hashes, OCI hash type (`go-containerregistry/v1`), `io`.
- Integration role: Central schema bridge between raw descriptor bytes and strongly-typed API behavior.
- Risks/study notes: Strict data-type checks via `unexpectedDataTypeError`; extra/name size overflows are guarded; `GetIntegrityReader` panics on impossible binary write failure (intentional assumption).

### `descriptor_input.go`
- Purpose: Builds validated descriptor inputs for new objects and fills raw descriptors during write.
- Important symbols/configuration: `DescriptorInput`, `descriptorOpts`, option set (`OptGroupID`, `OptLinkedID`, `OptPartitionMetadata`, `OptSignatureMetadata`, etc.), `DefaultObjectGroup=1`, `NewDescriptorInput`, `fillDescriptor`.
- Dependencies: Metadata structs from `descriptor.go`, arch conversion (`getSIFArch`), hash mapping (`sifHashType`), `io.TeeReader` for OCI digest accumulation.
- Integration role: Input contract for create/add paths; concentrates object-level policy defaults.
- Risks/study notes: Defaults are significant (`DataPartition` alignment 4096, grouped unless `OptNoGroup`). For OCI objects, automatic digest metadata is attached unless overridden by later metadata options.

### `load.go`
- Purpose: Loads existing SIF images from path or generic `ReadWriter`, validates header, reads descriptor table, and manages unload/close behavior.
- Important symbols/configuration: `isValidSif` (magic/version exact match), `loadContainer`, `populateMinIDs`, `LoadContainerFromPath`, `LoadContainer`, `UnloadContainer`.
- Dependencies: `encoding/binary`, `io.NewSectionReader`, `os`.
- Integration role: Entry point for opening images prior to select/set/add/delete workflows.
- Risks/study notes: Version check is strict equality to `CurrentVersion`; malformed headers can drive large descriptor allocation (`DescriptorsTotal`) before deeper sanity checks.

### `select.go`
- Purpose: Descriptor query/selection framework with reusable selector functions and error semantics.
- Important symbols/configuration: selector errors (`ErrNoObjects`, `ErrObjectNotFound`, etc.), selectors (`WithID`, `WithGroupID`, `WithPartitionType`, `WithOCIBlobDigest`), `GetDescriptor(s)`, `withDescriptors`, `multiSelectorFunc`.
- Dependencies: `Descriptor`/`rawDescriptor`, OCI hash type.
- Integration role: Shared filtering substrate for read APIs and mutation APIs (`delete`, `set`, etc.).
- Risks/study notes: Selectors validate IDs/group IDs and can return hard errors during iteration. `WithDescriptors` is stop-on-first-true convenience and intentionally discards internal abort error.

### `set.go`
- Purpose: Updates object metadata/state in place (primary partition, generic metadata, OCI blob digest) and persists changes.
- Important symbols/configuration: `SetOpt`, `OptSetDeterministic`, `SetPrimPart`, `SetMetadata`, `SetOCIBlobDigest`.
- Dependencies: Selector layer (`getDescriptor`, `WithID`, `WithPartitionType`), descriptor metadata encoders, header/descriptor writers.
- Integration role: In-place mutator APIs complementary to add/delete.
- Risks/study notes: `SetMetadata` accepts arbitrary marshaler without type-specific validation; caller can write incompatible metadata. `SetPrimPart` enforces partition-type rules and updates global header arch.

### `sif.go`
- Purpose: Core package model: SIF constants/enums, header layout, `FileImage` structure, and basic getters/introspection.
- Important symbols/configuration: `DataType`, `FSType`, `PartType`, `FormatType`, `MessageType`, `SBOMFormat`, `header`, `FileImage`, `ReadWriter`, `isDeterministic`.
- Dependencies: `uuid`, `io`, `bytes`, `time`.
- Integration role: Foundation for all other files; defines wire-level and API-level primitives used across create/load/select/mutate flows.
- Risks/study notes: Determinism check requires UUID nil and zero creation/modification timestamps; this directly drives default timestamp behavior in add/delete/set paths.

