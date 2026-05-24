# Research: sources/virtualization-containers/podman/vendor/golang.org/x/tools/go/packages/loadmode_string.go

Source group: `group-035905-2e58ce2737a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/tools/go/packages/doc.go`

- **Purpose:** Canonical package-level documentation for `go/packages`: loading package metadata/syntax/types from patterns, with optional external build-system drivers.
- **Important symbols/config:** Documents `Load`, `Config`, `LoadMode`, `Package`, query operators (`file=...`, `pattern=...`), and external driver protocol (`DriverRequest`/`DriverResponse`, `GOPACKAGESDRIVER`, `PWD` behavior).
- **Dependencies and assumptions:** Assumes underlying build tool semantics (normally `go list`); allows alternate drivers but requires support for reserved queries.
- **Integration role:** Defines contract relied on by all implementation files (`external.go`, `golist*.go`, `packages.go`) and by upstream tools (linters, analyzers, gopls-like integrations).
- **Risks / caveats highlighted in docs:** Query parsing ambiguity with `=` patterns; partial-failure behavior complexity; historical test-package augmentation issues; dependency graph loading can be broader than caller expects.
- **Study notes:** The “Motivation and design considerations” block is effectively architecture rationale; treat it as source-of-truth for why this API differs from `go/build` and old `go/loader`.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/tools/go/packages/external.go`

- **Purpose:** Implements external driver discovery/invocation and protocol structs.
- **Important symbols/config:**
  - `DriverRequest`: `Mode`, `Env`, `BuildFlags`, `Tests`, `Overlay`.
  - `DriverResponse`: `NotHandled`, `Compiler`, `Arch`, `Roots`, `Packages`, `GoVersion`.
  - `findExternalDriver`: resolves driver from `GOPACKAGESDRIVER` or `PATH`.
- **Dependencies:** `os/exec`, JSON encoding, `Config` fields, `cmdDebugStr` (defined elsewhere), environment handling with `slices.Clip`.
- **Integration role:** First stage in `defaultDriver`; if driver returns `NotHandled`, control falls back to go-list driver.
- **Risks:** Driver stderr is mostly hidden unless `GOPACKAGESPRINTDRIVERERRORS` is set; protocol/version skew can cause missing `Compiler/Arch`; relies on driver respecting `PWD` path-prefix rule.
- **Study notes:** The `PWD` injection is critical for symlink-heavy paths (notably Darwin `/tmp`); this prevents path alias mismatches in results.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/tools/go/packages/golist.go`

- **Purpose:** Core `go list`-backed driver implementation, including query parsing, subprocess invocation, JSON decoding, normalization, and compatibility workarounds.
- **Important symbols/config:**
  - `goListDriver`: entry point for standard driver flow.
  - `golistState`: shared state (`env`, root dirs, go version, overlay path, runner).
  - `responseDeduper`: merges chunked responses and dedups files/root IDs.
  - `createDriverResponse`: transforms `go list` JSON (`jsonPackage`) into `Package`.
  - `golistargs`/`jsonFlag`: compute `go list` flags based on `LoadMode` and Go version.
  - `invokeGo`: robust error handling with many historical `go list` behavior workarounds.
- **Dependencies:** `internal/gocommand`, `internal/packagesinternal`, `Config.Mode` bits, overlay support, go version feature gates (`-json=fields`, `-pgo=off`).
- **Integration role:** Default metadata backend when no external driver handles request; feeds `DriverResponse` into `loader.refine`.
- **Risks:**
  - Heavy compatibility logic may hide real toolchain problems.
  - Heuristic filename extraction from errors can misattribute files.
  - Subtle behavior differences by Go version (<1.15, >=1.21, etc.).
  - Many fallback JSON syntheses for stderr-only failures risk drift with cmd/go changes.
- **Study notes:** Read alongside `packages.go` to understand why some fields are over-fetched; `NeedTypes`/`NeedDeps` interplay drives most flag decisions.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/tools/go/packages/golist_overlay.go`

- **Purpose:** Determines source root directories used for overlay/path reconciliation.
- **Important symbols/config:**
  - `determineRootDirs`: module-mode vs GOPATH-mode switch based on `GOMOD`.
  - `determineRootDirsModules`: `go list -m -json all` parsing; includes main module and replaced modules as roots.
  - `determineRootDirsGOPATH`: maps `$GOPATH/src` roots.
- **Dependencies:** `getEnv`/`invokeGo` from `golistState`, `gocommand.ModuleJSON`.
- **Integration role:** Supports `getPkgPath` and ad-hoc/overlay package recovery in `golist.go`.
- **Risks:** Explicitly does not support editing module cache; symlink/tiebreak edge cases remain; module listing fallback behavior may mask root-cause env issues.
- **Study notes:** This logic is key for editor overlays where files may not yet exist on disk.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/tools/go/packages/loadmode_string.go`

- **Purpose:** Stringifier for `LoadMode` bitmasks.
- **Important symbols/config:** `modes` table and `(LoadMode).String()`.
- **Dependencies:** Must stay synchronized with constants in `packages.go`.
- **Integration role:** Debug/log readability, diagnostics, and stable human-readable mode output.
- **Risks:** If new mode bits are added without updating `modes`, output degrades to hex residue.
- **Study notes:** Small file but maintenance-sensitive; mismatches are easy to miss in reviews.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/tools/go/packages/packages.go`

- **Purpose:** Main public API and loader engine: mode definitions, config, driver selection/fallback orchestration, graph refinement, parsing, type-checking, export-data loading, JSON marshal/unmarshal of `Package`.
- **Important symbols/config:**
  - Public API: `Load`, `Config`, `LoadMode` flags, `Package`, `Module`, `Error`.
  - Driver orchestration: `defaultDriver`, `splitIntoChunks`, `callDriverOnChunks`, `mergeResponses`.
  - Loader internals: `loader`, `loaderPackage`, `refine`, `loadPackage`, `parseFile(s)`, `loadFromExportData`.
  - Concurrency controls: `ioLimit`, `cpuLimit`, errgroup traversal.
  - Mode plumbing: `impliedLoadMode`, `usesExportData`, requested vs implied mode field clearing.
- **Dependencies:** `go/types`, parser/AST/scanner/token packages, `gcexportdata`, `internal/gocommand`, `internal/typesinternal`, `internal/packagesinternal`, runtime/toolchain version interaction.
- **Integration role:** Central coordinator connecting metadata drivers to fully refined package graphs with optional typed syntax.
- **Risks:**
  - Known LoadMode interaction bugs are explicitly acknowledged.
  - Complex concurrency and graph scheduling can hide race/cancellation edge cases.
  - Export-data path and source path mix has subtle invariants (`exportMu`, completeness assumptions).
  - Overlay matching uses potentially expensive `sameFile` scans.
  - Toolchain skew (`runtime.Version` vs go command version) can produce confusing parse/type failures.
- **Study notes:** `refine` is the architectural heart; understand its DAG materialization + leaf-first load scheduling before changing any mode logic.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/tools/go/packages/visit.go`

- **Purpose:** Utility traversal and error-print helpers for package import graphs.
- **Important symbols/config:** `Visit` (pre/post DFS), `Postorder` iterator (dependencies-first), `PrintErrors`, deterministic map traversal helpers `sorted`/`keySlice`.
- **Dependencies:** Go 1.22+ `iter`, `slices`, `cmp`; relies on populated `Package.Imports` graph and optional `Package.Module.Error`.
- **Integration role:** Consumer-facing graph walking utilities complementary to `Load`; used by tools that need stable traversal or aggregated reporting.
- **Risks:** Traversal dedup is pointer-based (`map[*Package]bool`), so behavior assumes single shared graph instances from one load result; not for cross-load node identity.
- **Study notes:** Deterministic sorting of imports is intentional for stable output/tests; keep this property if refactoring.

