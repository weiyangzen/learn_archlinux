# Research: sources/virtualization-containers/moby/vendor/golang.org/x/tools/go/packages/loadmode_string.go

Source group: `group-034352-e8ddb406087d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/tools/go/packages/doc.go`
- Purpose: Canonical package docs for `go/packages`, defining `Load`, query pattern semantics (`file=`, `pattern=`), `Config`/`LoadMode` behavior, and external driver protocol.
- Important symbols/configuration: `Load`, `Config`, `LoadMode`, `Package`, `DriverRequest`, `DriverResponse`, `GOPACKAGESDRIVER`, `PWD` path-normalization requirement for drivers.
- Dependencies: Conceptually depends on Go toolchain query behavior (`go list`) or compatible external driver implementations.
- Integration role: Establishes the contract all implementation files follow; explains why metadata-first loading, test package modeling, and export-data-backed typing exist.
- Risks: Query/operator handling is intentionally strict; unsupported `query=` operators must error. Driver path semantics (absolute paths rooted at `PWD`) are easy to violate and can break overlay/file queries.
- Study notes: The long “Motivation and design considerations” block explains many non-obvious implementation choices and historical compatibility hacks seen in `golist.go` and `packages.go`.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/tools/go/packages/external.go`
- Purpose: Defines and executes the external driver protocol replacing `go list` when `GOPACKAGESDRIVER`/`gopackagesdriver` is available.
- Important symbols/configuration: `DriverRequest` (`Mode`, `Env`, `BuildFlags`, `Tests`, `Overlay`), `DriverResponse` (`NotHandled`, `Compiler`, `Arch`, `Roots`, `Packages`, `GoVersion`), `findExternalDriver`.
- Dependencies: `os/exec` for process launch, JSON marshal/unmarshal, `slices.Clip` for env copying, env vars `GOPACKAGESDRIVER` and `GOPACKAGESPRINTDRIVERERRORS`.
- Integration role: First stage of `defaultDriver`; may fully satisfy loads or return `NotHandled` to trigger fallback.
- Risks: Driver may omit `Compiler`/`Arch`/`GoVersion`; later code must fallback. Mis-set `PWD` or path aliasing can corrupt returned filenames. Stderr is mostly suppressed unless debug env var is set.
- Study notes: Child env is explicitly rewritten with `PWD=cfg.Dir` to preserve user-visible working-dir alias behavior on symlinked paths.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/tools/go/packages/golist.go`
- Purpose: Implements the built-in `go list` driver, including pattern/query parsing, package JSON decoding, response assembly, and extensive cross-version/toolchain error normalization.
- Important symbols/configuration: `goListDriver`, `golistState`, `createDriverResponse`, `invokeGo`, `jsonFlag`, `golistargs`, `adhocPackage`, `runContainsQueries`, `getSizesForArgs`, `responseDeduper`.
- Dependencies: `golang.org/x/tools/internal/gocommand`, `packagesinternal`, Go command JSON schema, environment-based debug (`GOPACKAGESDEBUG`), many Go issue-specific compatibility branches.
- Integration role: Fallback path from `defaultDriver`; converts `go list` output into stable `DriverResponse` consumed by `loader.refine`.
- Risks: Heavy reliance on stderr-string matching for legacy/workaround behavior; fragile against upstream message changes. Multiple historic hacks for edge cases (`no such file`, module boundary errors, cgo/tool missing) increase maintenance complexity.
- Study notes: `file=` handling may probe directory then fallback to ad-hoc package logic, including overlay-only files; deduper merges duplicate package records and file lists across chunked calls.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/tools/go/packages/golist_overlay.go`
- Purpose: Resolves source “root directories” used to map absolute paths back to import paths, especially for overlays and ad-hoc file queries.
- Important symbols/configuration: `determineRootDirs`, `determineRootDirsModules`, `determineRootDirsGOPATH`.
- Dependencies: `go env` (`GOMOD`, `GOPATH`) and `go list -m -json` module metadata via `gocommand.ModuleJSON`.
- Integration role: Supports `getPkgPath` in `golist.go`, helping reclaim package identity when `go list` reports absolute-path import paths for failing/overlay scenarios.
- Risks: Root mapping and module replacement handling can be ambiguous in multi-root contexts; symlink behavior remains imperfect.
- Study notes: In module mode, main module and replaced modules are treated as roots; module cache editing is intentionally out of scope.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/tools/go/packages/loadmode_string.go`
- Purpose: Human-readable stringification for `LoadMode` bitsets.
- Important symbols/configuration: `modes` table, `LoadMode.String()`.
- Dependencies: `fmt`, `strings`.
- Integration role: Diagnostics/logging readability for mode combinations and unknown residual bits.
- Risks: Must stay synchronized with `LoadMode` constants in `packages.go`; stale mapping causes misleading debug output.
- Study notes: Explicit comment in `packages.go` (“update loadmode_string.go”) is enforced only by convention, not compile-time checks.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/tools/go/packages/packages.go`
- Purpose: Core API and loader engine: config/model definitions, driver orchestration, graph refinement, parsing, type checking, export-data loading, and result shaping.
- Important symbols/configuration: `LoadMode` flags and presets (`LoadFiles`, `LoadImports`, `LoadTypes`, `LoadSyntax`, `LoadAllSyntax`), `Config`, `Load`, `defaultDriver`, `splitIntoChunks`, `Package`, `Module`, `Error`, `loader.refine`, `loader.loadPackage`, `loadFromExportData`, `impliedLoadMode`, `usesExportData`.
- Dependencies: `go/types`, `go/parser/ast/token/scanner`, `golang.org/x/tools/go/gcexportdata`, internal `gocommand`, `packagesinternal`, `typesinternal`, plus concurrency via `errgroup`.
- Integration role: Central coordinator connecting driver metadata to usable `Package` graphs with optional typed syntax; enforces mode semantics and clears unrequested fields before returning.
- Risks: High complexity around mixed source/export loading and concurrency ordering; subtle mode interactions are already tracked by linked upstream bugs. External drivers can return incomplete size/version metadata, requiring fallbacks that may hide configuration drift.
- Study notes: `refine` computes `needsrc`/`needtypes` transitively and schedules dependency-first loading via predecessor counters; export-data reads are globally serialized (`exportMu`) to avoid cross-package mutation races in `gcexportdata`.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/tools/go/packages/visit.go`
- Purpose: Utility traversal and reporting helpers over loaded package import graphs.
- Important symbols/configuration: `Visit` (pre/post DFS), `Postorder` iterator, `PrintErrors`, deterministic map iteration helpers `sorted`/`keySlice`.
- Dependencies: Go 1.22+ style `iter` package, `slices`, `cmp`, `os`.
- Integration role: Consumer-side utilities for analyzers/tools built atop `go/packages`; complements `Load` by giving stable dependency-first walks and error printing.
- Risks: Traversal deduplicates by pointer identity, so behavior assumes graph nodes are shared references as produced by loader.
- Study notes: Deterministic import traversal is explicit (sorted keys), improving reproducibility for diagnostics and tests.

