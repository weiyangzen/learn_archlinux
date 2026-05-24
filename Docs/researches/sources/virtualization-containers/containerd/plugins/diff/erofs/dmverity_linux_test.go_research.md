# Research: sources/virtualization-containers/containerd/plugins/diff/erofs/dmverity_linux_test.go

Source group: `group-028563-a9f8bb1d2a62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `compare_linux.go`
- **Purpose**: Linux implementation of `erofsDiff.Compare`; computes a filesystem diff tar from `lower` vs `upper`, optionally compresses it, and commits it to containerd content store as a layer blob.
- **Important symbols/config**:
  - `writeDiff(...)`: mounts lower snapshot temp, streams change tar via `archive.ChangeWriter` + `fs.DiffDirChanges`.
  - `Compare(...)`: parses `diff.Config` opts, applies `epoch.FromContext` fallback, selects media/compression (`uncompressed`, `gzip`, `zstd`), writes content, commits, and returns descriptor.
  - `uniqueRef()`: fallback content ref (`UnixNano` + random bytes).
  - Label handling: sets `labels.LabelUncompressed` digest when compressed.
- **Dependencies**:
  - containerd core: `content`, `diff`, `mount`, `archive`, `compression`, `labels`.
  - `continuity/fs` for overlay-style diff walking.
  - `erofsutils.MountsToLayer` to resolve upper mount path.
  - OCI types + digest libs.
- **Integration role**: comparer half of EROFS differ plugin; produces OCI-compatible layer artifacts for storage/distribution regardless of EROFS apply path.
- **Risks/edge cases**:
  - Potential nil-map bug: later code reads `config.Labels[labels.LabelUncompressed]` even when uncompressed path may leave `config.Labels == nil`.
  - `compressed.Close()` error is ignored.
  - Existing digest path (`ErrAlreadyExists`) updates missing uncompressed label post-commit; correctness depends on label presence in current run.
- **Study notes**:
  - Media type gate is strict; unsupported types return `ErrNotImplemented`.
  - Cleanup logic is careful: truncate for reused ref, abort only for newly generated refs.

### `compare_other.go`
- **Purpose**: non-Linux stub for `Compare`.
- **Important symbols/config**:
  - Build tag `!linux`.
  - `Compare(...)` returns `emptyDesc, errdefs.ErrNotImplemented`.
- **Dependencies**: minimal (`errdefs`, `diff`, `mount`, OCI descriptor).
- **Integration role**: keeps package buildable cross-platform while explicitly disabling compare functionality outside Linux.
- **Risks**: callers must handle runtime `ErrNotImplemented` on non-Linux.
- **Study notes**: mirrors Linux API surface to satisfy interface parity.

### `differ.go`
- **Purpose**: defines EROFS differ type/options and implements `Apply`; supports native EROFS layers and tar-based OCI layers converted into EROFS.
- **Important symbols/config**:
  - `erofsDiff` fields:
    - `mkfsExtraOpts` for `mkfs.erofs`.
    - `enableTarIndex`: tar index mode instead of full tar->EROFS conversion.
    - `enableDmverity`: append dm-verity formatting after layer creation.
  - Options: `WithMkfsOptions`, `WithTarIndexMode`, `WithDmverity`.
  - `NewErofsDiffer(...)`: applies opts + `erofsutils.AddDefaultMkfsOpts`.
  - `Apply(...)` flow:
    - Detect native EROFS media type (`erofsutils.IsErofsMediaType`), handle `+zstd` suffix.
    - Fast path copy for uncompressed native EROFS blob.
    - Processor chain decode to plain layer stream.
    - Build deterministic UUID (`uuid.NewSHA1`) from source digest.
    - Native compressed copy OR tar index OR tar conversion.
    - Optional dm-verity formatting.
    - Return descriptor for consumed stream (`readCounter` + canonical digester).
- **Dependencies**:
  - containerd: `content`, `diff`, `images`, `mount`.
  - internal `erofsutils` conversion/index helpers.
  - `uuid`, OCI digest/spec, filesystem I/O.
- **Integration role**: primary applier half of plugin; bridges incoming layer media types into local `layer.erofs` blob format for snapshot/layer consumption.
- **Risks/edge cases**:
  - Only `+zstd` EROFS suffix accepted; other suffixes hard-fail.
  - `uuid.NewSHA1` is deterministic (desired for reproducibility) but SHA1 is non-cryptographic.
  - Depends on external processors and `mkfs.erofs` tooling behavior via helpers.
- **Study notes**:
  - For native uncompressed EROFS, avoids re-encode/decompress for performance (`io.Copy` fast path).
  - Returned media type differs by input path (native keeps base EROFS type, tar path returns OCI layer type).

### `dmverity_linux.go`
- **Purpose**: Linux dm-verity post-processing for generated `layer.erofs`.
- **Important symbols/config**:
  - `getDmverityOptions()`:
    - defaults from `dmverity.DefaultDmverityOptions()`.
    - forces `DataBlockSize`/`HashBlockSize` to `512` in tar-index mode; otherwise default `4096`.
  - `formatDmverityLayer(...)`:
    - idempotency guard: skip if metadata file already exists.
    - computes block-aligned `hashOffset` + `DataBlocks`.
    - gets hash-tree size (`verity.GetHashTreeSize`), pre-extends file (`os.Truncate`) for superblock+tree.
    - ensures non-empty UUID for superblock mode.
    - runs `dmverity.Format(...)`.
    - writes metadata JSON with `{RootHash, HashOffset}` to companion metadata path.
- **Dependencies**:
  - `containerd/go-dmverity` (`utils`, `verity`) and internal `containerd/internal/dmverity`.
  - `uuid`, `os`, `json`, logging.
- **Integration role**: optional integrity-hardening stage after EROFS blob creation in `Apply`.
- **Risks/edge cases**:
  - In-place file mutation/expansion; failures mid-process could leave partial state.
  - Correctness depends on metadata file presence for idempotency; missing/corrupt metadata may trigger reformat attempts.
- **Study notes**:
  - Comment clarifies subtle but critical offset choice: metadata stores original superblock location, not post-superblock hash-tree start.

### `dmverity_linux_test.go`
- **Purpose**: validates dm-verity option selection and formatting behavior on Linux.
- **Important symbols/config**:
  - `TestGetDmverityOptions`: asserts `512` blocks in tar-index mode, `4096` otherwise.
  - `TestFormatDmverityLayer` subtests:
    - creates metadata/root hash.
    - idempotent re-run behavior.
    - block-size-specific hash offsets.
    - error path for missing file.
    - rounding behavior for non-aligned file sizes.
  - Environment gate: skips if `dmverity.IsSupported()` false.
- **Dependencies**:
  - `testing`, `testify` (`assert/require`), `logtest`.
  - internal `dmverity` metadata helpers.
- **Integration role**: regression safety net for dm-verity math/idempotency assumptions used by `Apply`.
- **Risks/gaps**:
  - No explicit corruption/recovery tests for malformed metadata file.
  - Focused on metadata/hashOffset outcomes; less coverage of full verity-open/read lifecycle.
- **Study notes**:
  - Hash offset expectations demonstrate alignment contract directly (e.g., 5000-byte file -> 8192 offset at 4K blocks).

### `dmverity_other.go`
- **Purpose**: non-Linux stub for dm-verity formatting.
- **Important symbols/config**:
  - Build tag `!linux`.
  - `formatDmverityLayer(...)` always errors with platform-specific message.
- **Dependencies**: only `context`, `fmt`.
- **Integration role**: preserves cross-platform build while clearly rejecting unsupported dm-verity operation.
- **Risks**: if `enableDmverity` is set on non-Linux, `Apply` will fail at formatting stage.
- **Study notes**: complements Linux implementation with explicit behavior rather than silent no-op.

