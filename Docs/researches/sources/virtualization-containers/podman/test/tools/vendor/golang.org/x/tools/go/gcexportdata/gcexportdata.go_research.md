# Research: sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/tools/go/gcexportdata/gcexportdata.go

Source group: `group-035075-6ab96f7bc793`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/tools/go/gcexportdata/gcexportdata.go`

**Purpose**
- Provides core APIs to locate, extract, read, and write Go `gc` export data as `go/types` packages.
- Bridges tool-side type loading with compiler-produced export formats (indexed/unified), with explicit compatibility policy (last two Go releases + tip for compiler output).

**Important symbols / configuration**
- `Find(importPath, srcDir)`: calls `go list -json -export` to resolve canonical import path and export file path (`.a`/`.o`).
- `NewReader(r)`: uses `gcimporter.FindExportData` to locate export payload inside archive/object and returns limited reader.
- `readAll(r)`: optimized read path for `*io.LimitedReader` (prealloc + `io.ReadFull`), fallback to `io.ReadAll`.
- `Read(in, fset, imports, path)`: format switch by first byte:
  - `'i'` -> `gcimporter.IImportData` (indexed format, also `Write` output).
  - `'u'` -> `gcimporter.UImportData` (unified format, Go 1.20+ compiler).
  - `'v'/'c'/'d'` rejected (old binary format no longer supported).
  - rejects raw archive input (`!<arch>`) and empty/unknown prefixes.
- `Write(out, fset, pkg)`: writes `'i'` marker then `gcimporter.IExportData`.
- Bundle APIs: `ReadBundle` / `WriteBundle` via indexed bundle helpers; marked experimental.

**Dependencies**
- Standard libs: `bufio`, `bytes`, `encoding/json`, `fmt`, `go/token`, `go/types`, `io`, `os/exec`.
- Internal: `golang.org/x/tools/internal/gcimporter` for all real decoding/encoding.

**Integration role**
- Central façade for tools needing stable import of compiler export data despite Go version skew.
- Intended call chain when reading compiler artifacts: open file -> `NewReader` -> `Read`.
- Also supports tool-generated serialization (`Write`) for round-tripping in tooling contexts (not compiler consumption).

**Risks / edge cases**
- `Find` silently returns `("", "")` on command failure; root cause hidden unless caller logs separately.
- `json.Unmarshal` error is ignored in `Find`; malformed output degrades to empty fields.
- Strong format coupling to `gcimporter`; behavior changes with toolchain format evolution.
- `Read` assumes caller manages `imports` map correctness (`path` absent or incomplete entry).
- Bundle APIs are explicitly experimental and may be deprecated/changed.

**Study notes**
- The first-byte dispatch (`i`/`u`) is the key format gate.
- Archive guard in `Read` documents a common misuse: must pre-extract via `NewReader`.
- File comments capture roadmap: likely split of compiler-export reading vs `go/types` import/export APIs in future.

---

### `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/tools/go/gcexportdata/importer.go`

**Purpose**
- Implements a `types.ImporterFrom` adapter over this package’s export-data machinery, using Go workspace resolution conventions.
- Convenience wrapper for type-checking workflows that need importer semantics.

**Important symbols / configuration**
- `NewImporter(fset, imports) types.ImporterFrom`: constructor; deprecated in favor of `go/packages`.
- `type importer`: stores shared `*token.FileSet` and `imports` cache map.
- `Import(importPath)` delegates to `ImportFrom(importPath, "", 0)`.
- `ImportFrom(importPath, srcDir, mode)` flow:
  - Resolve via `Find`.
  - Special-case `unsafe` (returns `types.Unsafe` after attempted resolution).
  - Cache hit short-circuit when `imports[path].Complete()`.
  - Open export file, wrap errors with filename, extract payload via `NewReader`, decode via `Read`.

**Dependencies**
- Standard libs: `fmt`, `go/token`, `go/types`, `os`.
- Internal same-package functions: `Find`, `NewReader`, `Read`.

**Integration role**
- Plugs into APIs expecting `go/types` importer interfaces.
- Reuses shared imports map across loads to maintain package identity consistency and avoid duplicate decoding.

**Risks / edge cases**
- `mode types.ImportMode` is ignored; callers expecting mode-specific behavior get none.
- Relies on external `go` command through `Find`; environment/workspace issues surface as “can’t find import”.
- Deprecated API path may lag best practices/perf compared with `go/packages`.
- Error wrapping happens in deferred close path; safe but subtle control flow.

**Study notes**
- This file is thin orchestration; most semantics live in `gcexportdata.go` + `gcimporter`.
- Cache policy (`Complete()` check) is critical for avoiding duplicate package objects during type checking.

