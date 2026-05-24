# Research: sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/pkg/ociwclayer/export.go

Source group: `group-032931-cfb7ace4699d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/pkg/ociwclayer/doc.go`
- **Purpose:** Package-level declaration: `ociwclayer` handles import/export between Windows container layer disk format and OCI tar format.
- **Important symbols/config:** No logic; just package contract.
- **Dependencies:** None in this file.
- **Integration role:** Entry-point documentation for the Windows layer serialization bridge used by higher-level image/layer workflows.
- **Risks:** None directly; behavior is defined in `import.go`/`export.go`.
- **Study notes:** Treat this as the package intent anchor when reading the concrete import/export implementations.

## `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/pkg/ociwclayer/export.go`
- **Purpose:** Export an on-disk Windows layer into OCI-compatible tar stream.
- **Important symbols/config:**
  - `//go:build windows`: Windows-only implementation.
  - `ExportLayerToTar(ctx, w, path, parentLayerPaths)`: lifecycle wrapper (`ActivateLayer` -> `PrepareLayer`/`UnprepareLayer` -> `NewLayerReader` -> tar write).
  - `writeTarFromLayer(...)`: core iteration and tar emission.
  - Whiteout generation when `fileInfo == nil`: emits `.wh.<basename>` in same directory.
  - Hardlink handling via `LinkInfo()` and `linkRecords map[[16]byte]string`.
- **Dependencies:**
  - `internal/wclayer` for layer mount/read semantics.
  - `go-winio/backuptar` for backup-stream to tar conversion.
  - `archive/tar`, `context`, `io`, `filepath`.
- **Integration role:** Converts Windows layer diff representation into OCI transport format expected by image distribution/build pipelines.
- **Risks:**
  - Caller must ensure layer is not already mounted; misuse may fail/contend.
  - Context cancellation checked per-entry, not during a single large file copy.
  - Hardlink tar headers force `Mode = 0644`; may diverge from original metadata expectations.
  - `DeactivateLayer` is deferred and error ignored; cleanup failures are silent.
- **Study notes:**
  - Verify how `wclayer.Next()` encodes deletions (`fileInfo == nil`) and whether all deletion cases map cleanly to OCI whiteouts.
  - Check downstream consumers’ assumptions on hardlink mode/metadata fidelity.

## `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/pkg/ociwclayer/import.go`
- **Purpose:** Import OCI tar layer into Windows layer storage format, including special handling for files mutated by layer import internals.
- **Important symbols/config:**
  - `//go:build windows`.
  - `const WhiteoutPrefix = ".wh."`.
  - `mutatedFiles` map with UtilityVM BCD/BCD.LOG* paths -> local backup filenames.
  - `ImportLayerFromTar(...)`: creates layer dir, opens `wclayer.NewLayerWriter`, delegates to `writeLayerFromTar`, returns total file size.
  - `writeLayerFromTar(...)`: interprets tar entries:
    - `.wh.*` => `w.Remove(...)`.
    - `tar.TypeLink` => `w.AddLink(...)`.
    - regular entries => `backuptar.FileInfoFromHeader` + `w.Add(...)` + stream write helper.
  - `writeBackupStreamFromTarAndSaveMutatedFiles(...)`: multiplexes stream to layer writer and optional BCD backup file.
- **Dependencies:**
  - `internal/wclayer` for write/remove/link primitives.
  - `go-winio` + `go-winio/backuptar` for Windows backup-stream handling.
  - `archive/tar`, `bufio`, filesystem/path packages.
- **Integration role:** Inverse of export path; reconstructs Windows layer diff from OCI tar during image pull/unpack or cache population.
- **Risks:**
  - `os.MkdirAll(path, 0)` uses mode `0`; on Windows this may be mostly ignored, but it is unusual and worth validating for portability/intent.
  - Mutated-file backup logic depends on exact tar header names matching `mutatedFiles` keys.
  - Backup artifacts (`bcd*.bak`) are written under `root`; lifecycle/cleanup is not handled here.
  - Context cancellation is per-entry loop, similar granularity limitation as export.
- **Study notes:**
  - Follow `internal/wclayer` to confirm path safety guarantees (CodeQL comments indicate safefile binding).
  - Trace who consumes/removes the `.bak` files to ensure no long-term residue or leakage.
  - Compare total size accounting (`size` from tar header conversion) with actual on-disk/resulting stream size semantics.

