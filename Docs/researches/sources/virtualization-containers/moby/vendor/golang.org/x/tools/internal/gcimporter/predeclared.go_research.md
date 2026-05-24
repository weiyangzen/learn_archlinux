# Research: sources/virtualization-containers/moby/vendor/golang.org/x/tools/internal/gcimporter/predeclared.go

Source group: `group-034360-d2b19d5105db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/golang.org/x/tools/internal/gcimporter/bimport.go`
- **Purpose:** Shared helpers for importer/exporter compatibility: panic-style error handling, synthetic `token.Pos` generation (`fakeFileSet`), and channel-direction decoding.
- **Important symbols/config:** `errorf`; `deltaNewFile=-64` (legacy pos encoding sync); `fakeFileSet.pos/setLines`; `maxlines=64*1024`; `chanDir` mapping (`1/2/3`).
- **Dependencies:** `go/token`, `go/types`, `sync`; constants must match compiler-side tags in `cmd/compile/internal/gc`.
- **Integration role:** Used by import paths (`iimport`, unified reader) to reconstruct positions without full source line tables.
- **Risks:** Column is ignored in `fakeFileSet.pos`; line overflow clamps to line 1; many failures are `panic`, so callers rely on recovery wrappers.
- **Study notes:** Track where `fakeFileSet` is initialized (`iimporter`, `pkgReader`) to understand positional fidelity limits.

## `sources/virtualization-containers/moby/vendor/golang.org/x/tools/internal/gcimporter/exportdata.go`
- **Purpose:** Archive parsing for gc export payloads (`__.PKGDEF`, headers, `$$B\n`, unified payload) and test-only package file discovery helpers.
- **Important symbols/config:** `FindExportData`, `ReadUnified`, `FindPackageDefinition`, `ReadObjectHeaders`, `ReadExportDataHeader`; markers `$$B\n`, `\n$$\n`; `pkgExts={.a,.o}`; `exportMap sync.Map`.
- **Dependencies:** `bufio`, `io`, `go/build`, `os/exec`, `filepath`; shelling out to `go list -export` for GOROOT fallback.
- **Integration role:** Entry path before `UImportData`/`IImportData`; normalizes old archive envelope into raw export bytes.
- **Risks:** Strict format assumptions (headers, marker placement); partial support for old formats intentionally rejected; external command dependency in `lookupGorootExport`.
- **Study notes:** Compare `FindExportData` vs `ReadUnified`: former computes size only, latter validates end marker and returns exact bytes.

## `sources/virtualization-containers/moby/vendor/golang.org/x/tools/internal/gcimporter/gcimporter.go`
- **Purpose:** Public import entry for gc-produced packages (test-oriented in x/tools copy), selecting package file then decoding unified export data.
- **Important symbols/config:** `Import`; `debug`/`trace` compile-time toggles; special-case `unsafe`.
- **Dependencies:** `FindPkg`, `ReadUnified`, `UImportData`; `go/token`, `go/types`, filesystem I/O.
- **Integration role:** Top-level orchestration glue between archive lookup and unified IR decoder.
- **Risks:** Heavy reliance on downstream panic recovery behavior; only unified (`go1.20+`) path is used here.
- **Study notes:** Control flow branches on optional `lookup` callback vs filesystem resolution.

## `sources/virtualization-containers/moby/vendor/golang.org/x/tools/internal/gcimporter/iexport.go`
- **Purpose:** Implements indexed export writer (deep + shallow modes, bundle support), including type/object encoding, generics, and constant serialization.
- **Important symbols/config:** `IExportShallow`, `IImportShallow` contract notes, `IExportData`, `IExportBundle`, `iexportCommon`; version constants (`bundleVersion`, `iexportVersion` from importer file); object/type tags; `predeclReserved`.
- **Dependencies:** `go/types`, `go/token`, `go/constant`, `objectpath`, `slices/sort`; uses `predeclared()` and shared helper encodings.
- **Integration role:** Producer for `iimport.go`; shallow mode coordinates with objectpath-based re-linking of foreign fields/methods.
- **Risks:** Many internal consistency panics; format must stay in lockstep with importer; fallback `objectPath` empty-string can degrade canonical identity; complex generics/alias edge cases.
- **Study notes:** Start with `iexportCommon` queue/index assembly, then `doDecl` and `doTyp`; pos encodings (`posV0/V1/V2`) are key for compatibility.

## `sources/virtualization-containers/moby/vendor/golang.org/x/tools/internal/gcimporter/iimport.go`
- **Purpose:** Indexed export decoder for package/bundle data, reconstructing `types.Package` graphs with support for generics, aliases, shallow mode, and deferred completion.
- **Important symbols/config:** `IImportData`, `IImportBundle`, `iimportCommon`; version gates (`iexportVersion*`, `iexportVersionCurrent`); tag/itag enums; caches (`typCache`, `pkgIndex`, `tparamIndex`); deferred lists (`later`, `interfaceList`, `instanceList`).
- **Dependencies:** `go/types`, `go/token`, `go/constant`, `objectpath`, `aliases`, `typesinternal`; uses helpers from `bimport.go` and `predeclared.go`.
- **Integration role:** Primary consumer of `iexport.go` format; also used indirectly by map-backed package loaders via `GetPackagesFunc`.
- **Risks:** Malformed input generally panics then gets wrapped; strict assumptions about manifest correctness; workarounds for historical `go/types` bugs add complexity.
- **Study notes:** Read in phases: header/sections, manifest+package acquisition, declaration decode, deferred constraint/interface completion.

## `sources/virtualization-containers/moby/vendor/golang.org/x/tools/internal/gcimporter/predeclared.go`
- **Purpose:** Provides stable predeclared-type table used by indexed import/export offsets.
- **Important symbols/config:** `predeclared()`, `predecl map[types.Type][]types.Type`, `predeclMu`; includes sentinel `anyType{}` and runtime-`any` keyed cache.
- **Dependencies:** `go/types`, `sync`.
- **Integration role:** Shared canonical index base for `typCache`/`typIndex` initialization in importer/exporter.
- **Risks:** Ordering is protocol-critical; mismatch with `predeclReserved` or exporter/importer expectations corrupts decoding.
- **Study notes:** The cache keyed by `any` pointer addresses GODEBUG-dependent runtime differences.

## `sources/virtualization-containers/moby/vendor/golang.org/x/tools/internal/gcimporter/support.go`
- **Purpose:** Minimal archive-header reader clone (`cmd/internal/archive.ReadHeader`) to locate `__.PKGDEF`.
- **Important symbols/config:** `readArchiveHeader`; fixed `HeaderSize=60`; parses name field `[0:16]` and size `[48:58]`.
- **Dependencies:** `bufio`, `io`, `strconv`, `strings`.
- **Integration role:** Used by `FindPackageDefinition` in `exportdata.go`.
- **Risks:** Loose parsing (`Atoi` error ignored); assumes classic ar header layout.
- **Study notes:** Small but format-sensitive utility; correctness impacts all export-data discovery.

## `sources/virtualization-containers/moby/vendor/golang.org/x/tools/internal/gcimporter/ureader.go`
- **Purpose:** Unified IR (`pkgbits`) importer path (`UImportData`) used for modern compiler exports; reconstructs packages/types/objects with deferred fixups.
- **Important symbols/config:** `pkgReader`, `reader`, `readerDict`; `readUnifiedPackage`; deferred mechanisms (`laterFns`, `laterFors`, `ifaces`); relocation-driven decoding (`Reloc*`, `Sync*` markers).
- **Dependencies:** `pkgbits`, `aliases`, `typesinternal`, `go/types`, `go/token`; uses `fakeFileSet` for synthesized positions.
- **Integration role:** Backend used by `gcimporter.Import` after `ReadUnified`; separate from indexed `iimport` format.
- **Risks:** Tight coupling to `pkgbits` version/features; many assumptions around ordering/deferred initialization for recursive types and generics.
- **Study notes:** Follow relocation layers: meta root -> object stubs/defs -> dict/type params -> deferred completion; object filtering (`splitVargenSuffix`, generic method handling) is important for scope hygiene.

