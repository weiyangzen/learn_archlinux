# Research: sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/pkg/ociwclayer/export.go

Source group: `group-028691-a030425a2bef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/pkg/ociwclayer/doc.go`

**Purpose**
- Declares package scope: `ociwclayer` handles import/export between Windows container layer on-disk format and OCI tar format.

**Important symbols/configuration**
- Package declaration only; no runtime symbols.

**Dependencies**
- None in this file.

**Integration role**
- Acts as package-level documentation for consumers in `hcsshim`/containerd vendored code.

**Risks**
- No executable logic; risk is documentation drift if behavior changes elsewhere.

**Study notes**
- Real behavior is implemented in `import.go` and `export.go`; this file defines intent boundary.


### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/pkg/ociwclayer/export.go`

**Purpose**
- Exports a Windows container layer into OCI tar stream format.

**Important symbols/configuration**
- `ExportLayerToTar(ctx, w, path, parentLayerPaths)`:
  - Activates/deactivates layer.
  - Prepares/unprepares layer before reading (initialization guarantee).
  - Uses `wclayer.NewLayerReader` and streams into tar.
- `writeTarFromLayer(...)`:
  - Handles cancellation via `ctx.Done()`.
  - Emits whiteout entries when `fileInfo == nil` using `WhiteoutPrefix`.
  - Preserves hardlinks by tracking `fileID` in `linkRecords`.
  - Uses `backuptar.WriteTarFileFromBackupStream` for file payload/metadata.

**Dependencies**
- `github.com/Microsoft/hcsshim/internal/wclayer` for layer lifecycle and read API.
- `github.com/Microsoft/go-winio/backuptar` for backup-stream-to-tar conversion.
- `archive/tar`, `context`, `filepath`, `io`, `errors`.

**Integration role**
- Bridge from Windows layer semantics (including deletions and NTFS link identity) to OCI-compatible tar representation consumed by registries/image tooling.

**Risks**
- Layer must not already be mounted (documented precondition).
- Hardlink handling depends on `FileID` correctness; mismatch could duplicate data or lose link structure.
- Whiteout naming must stay OCI-compatible; any divergence breaks deletion semantics in downstream unpackers.
- Errors during stream write can leave partial output; caller must treat as non-atomic.

**Study notes**
- Close/error ordering is careful (`err` from write preferred, then close error).
- `t.Close()` at end is required to flush tar trailer; failure propagates.


### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/pkg/ociwclayer/import.go`

**Purpose**
- Imports OCI tar layer content into Windows layer format using `wclayer.LayerWriter`.

**Important symbols/configuration**
- `const WhiteoutPrefix = ".wh."` for deletion markers.
- `mutatedFiles` map:
  - Specific UtilityVM BCD/BCD.LOG* files are backed up during import because import mutates them.
- `ImportLayerFromTar(ctx, r, path, parentLayerPaths)`:
  - Ensures target path exists.
  - Creates `LayerWriter`, writes from tar, closes writer, returns total file size.
- `writeLayerFromTar(...)`:
  - Iterates tar headers with context cancellation checks.
  - Whiteouts -> `w.Remove(...)`.
  - Hardlinks (`tar.TypeLink`) -> `w.AddLink(...)`.
  - Regular entries -> header parse via `backuptar.FileInfoFromHeader`, `w.Add(...)`, then backup-stream write.
- `writeBackupStreamFromTarAndSaveMutatedFiles(...)`:
  - For `mutatedFiles`, tees backup stream to both layer writer and backup file (`io.MultiWriter`).
  - Ensures `buf.Flush`, backup writer/file close, and error propagation through deferred logic.

**Dependencies**
- `github.com/Microsoft/hcsshim/internal/wclayer` for safe layer writes/removals/links.
- `github.com/Microsoft/go-winio` + `backuptar` for Windows backup stream handling.
- Standard libs: `archive/tar`, `bufio`, `context`, `io`, `os`, `path/filepath`, `strings`.

**Integration role**
- Ingestion path from OCI layer tar into Windows container storage, including Windows-specific metadata/backup stream fidelity and mutation safeguards.

**Risks**
- Caller must hold backup/restore privileges; missing privileges likely fail deep in write path.
- `os.MkdirAll(path, 0)` uses mode `0`; on Windows this may be acceptable but is unusual and worth scrutiny.
- Backup artifacts (`bcd*.bak`) are created under `root`; lifecycle/cleanup behavior is not shown here.
- Path safety relies on `internal/wclayer` (`internal/safefile`) per CodeQL note; this file assumes that guarantee.
- Buffer writer is reused/reset; misuse would corrupt stream, but current reset/flush pattern looks intentional.

**Study notes**
- `totalSize` reflects logical file sizes from tar headers, not necessarily on-disk allocated bytes.
- Error handling favors primary operation errors over deferred close/flush unless primary succeeded.

