# Research: sources/virtualization-containers/moby/vendor/github.com/cpuguy83/tar2go/LICENSE.md

Source group: `group-033266-821c14ff62fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/cpuguy83/tar2go/LICENSE.md`
- **Purpose:** Standard MIT license for vendored `tar2go`.
- **Important terms:** Allows use, modification, distribution, sublicensing, and sale with attribution notice retention.
- **Integration role:** Governs legal reuse inside Moby’s vendored dependency tree.
- **Risks/compliance:** Any redistribution of substantial portions must preserve copyright + permission text; software is provided without warranty.
- **Study notes:** No runtime/code behavior here; this is purely legal metadata.

## `sources/virtualization-containers/moby/vendor/github.com/cpuguy83/tar2go/README.md`
- **Purpose:** Explains `tar2go` as a lazy-indexed `io/fs` view over TAR archives, plus mutation/update workflows.
- **Important symbols/configuration:** `NewIndex`, `FS`, `Replace`, `Update`, `UpdaterFn`, `ReaderAtSized`.
- **Dependencies referenced:** Go `io/fs`, TAR semantics (non-indexed sequential format), `os`, `strings`, `errors` in examples.
- **Integration role:** Serves as behavior contract for vendored consumers: read via `fs.FS`, modify in-memory index entries, emit updated TAR streams.
- **Risks:** Example code appears to have minor syntax/documentation issues (unbalanced parentheses, wording typo), so implementation files are the source of truth.
- **Study notes:** Core model is “scan-on-demand once, cache offsets, then random-access via section readers.”

## `sources/virtualization-containers/moby/vendor/github.com/cpuguy83/tar2go/file.go`
- **Purpose:** Implements file and file-info adapters so indexed TAR entries behave like `fs.File`/`fs.FileInfo`.
- **Important symbols/configuration:** `file`, `newFile`, `fileinfo`, `Read`, `ReadAt`, `Stat`, `Size`, `Sys`.
- **Dependencies:** `archive/tar`, `io`, `io/fs`, `time`.
- **Integration role:** Bridges `indexReader` offsets/sizes into `io.SectionReader` for random read access and metadata exposure through Go FS interfaces.
- **Risks:** `Close()` is a no-op (expected for section readers, but worth noting for callers assuming resource release). Mode/time metadata is taken directly from TAR headers and may be sparse/inexact.
- **Study notes:** `Sys()` returns a copied `tar.Header` pointer, avoiding direct mutation of stored header via returned value.

## `sources/virtualization-containers/moby/vendor/github.com/cpuguy83/tar2go/fs.go`
- **Purpose:** Provides the `fs.FS` surface (`Open`, `Stat`) backed by `Index`.
- **Important symbols/configuration:** `filesystem`, interface assertions (`fs.FS`, `fs.File`), `Open`, `Stat`.
- **Dependencies:** `io/fs`; internal dependency on `Index.indexWithLock`.
- **Integration role:** Entry point for consumers using standard library FS helpers (`fs.ReadFile`, etc.) against TAR content.
- **Risks:** Errors are wrapped as `fs.PathError` correctly, but behavior depends on `indexWithLock` name normalization/path matching details.
- **Study notes:** `Open` always returns `newFile(idx)`; `Stat` returns header-derived metadata without opening file content.

## `sources/virtualization-containers/moby/vendor/github.com/cpuguy83/tar2go/index.go`
- **Purpose:** Core indexing/mutation/update logic for TAR-backed virtual filesystem.
- **Important symbols/configuration:** `Index`, `NewIndex`, `indexWithLock`, `index`, `filterFSPrefix`, `Reader`, `FS`, `ReaderAtSized`, `UpdaterFn`, `Replace`, `Update`, `ErrDelete`, `indexReader`.
- **Dependencies:** `archive/tar`, `io`, `io/fs`, `sync`, `errors`, `fmt`.
- **Integration role:**  
  - Lazy one-pass scan of TAR stream with cached `name -> (offset,size,header)` entries.  
  - Exposes FS integration (`FS()`) and raw TAR reader (`Reader()`).  
  - Supports in-memory overrides (`Replace`) and stream rewriting (`Update`).
- **Risks:**  
  - `Replace` stores/deletes by the raw `name` argument, while lookups normalize via `filterFSPrefix`; prefixed names like `"/x"` or `"./x"` can create key mismatch behavior.  
  - `Replace` ignores the error from `i.index(name)`; intentional for add-if-missing, but hides indexing failures unrelated to not-found.  
  - `Update` only iterates existing TAR entries; adding brand-new files requires updater strategy outside simple `Replace`.
- **Study notes:** Concurrency around indexing is mutex-protected; the index scan advances a shared TAR reader only once, then subsequent lookups are map hits.

