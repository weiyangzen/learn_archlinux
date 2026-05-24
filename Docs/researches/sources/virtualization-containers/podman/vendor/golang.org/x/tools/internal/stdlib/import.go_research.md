# Research: sources/virtualization-containers/podman/vendor/golang.org/x/tools/internal/stdlib/import.go

Source group: `group-035917-59bca35cd133`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/tools/internal/stdlib/deps.go`

- **Purpose**: Generated data table for stdlib package import relationships plus bootstrap-package policy metadata for toolchain bootstrapping constraints.
- **Important symbols/config**:
  - `type pkginfo { name string; deps string }`: compact record where `deps` stores varint-encoded delta indices into `deps` array.
  - `var deps = [...]pkginfo{...}`: canonical sorted package list and direct-import edges (compressed).
  - `var bootstrap map[string]bool`: allowlist of packages treated as bootstrap-sensitive.
  - `const BootstrapVersion = Version(24) // go1.24.6`: policy cutoff version for bootstrap package language-feature use.
- **Dependencies**: Pure data; consumed by logic in `import.go` (`Imports`, `Dependencies`, `find`, `IsBootstrapPackage`).
- **Integration role**: Acts as embedded snapshot of Go stdlib graph/version policy for `x/tools/internal/stdlib`, decoupled from host GOROOT at runtime.
- **Risks**:
  - Generated snapshot drift from actual analyzed Go tree can cause inaccurate dependency conclusions.
  - Encoding correctness is critical; malformed varints or ordering assumptions would break traversal.
  - `BootstrapVersion`/`bootstrap` can become stale as Go toolchain policy evolves.
- **Study notes**:
  - Treat as generated artifact; edit source generator, not this file.
  - To reason about an edge, decode `deps[i].deps` as cumulative delta indices.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/tools/internal/stdlib/import.go`

- **Purpose**: Runtime API over the compressed import graph in `deps.go`.
- **Important symbols/config**:
  - `Imports(pkgs ...string) iter.Seq[string]`: yields direct imports in stored order; unknown package => empty sequence.
  - `Dependencies(pkgs ...string) iter.Seq[string]`: DFS postorder over transitive closure, includes seed package, deduplicated with bitset, deterministic topological output.
  - `find(pkg string)`: binary search over `deps` by `name`.
  - `IsBootstrapPackage(pkg string)`: map lookup into `bootstrap`.
- **Dependencies**:
  - Standard libs: `encoding/binary`, `slices`, `strings`.
  - Go 1.23+ style iterator API via `iter.Seq`.
  - Data from `deps.go` (`deps`, `pkginfo`, `bootstrap`).
- **Integration role**: Primary query surface used by higher-level tooling (analysis, compatibility checks, bootstrap policy gating) without parsing source trees.
- **Risks**:
  - Graph reflects embedded snapshot, not live source tree; results can mismatch current checkout.
  - `Dependencies` uses recursion; depth is probably safe for stdlib DAG but still stack-dependent.
  - Correctness depends on `deps` being sorted; `find` assumes that invariant.
- **Study notes**:
  - `depIndex += delta` means each entry is delta-from-previous, not absolute.
  - Traversal yields dependencies before dependents (postorder), useful for build-order style analyses.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/tools/internal/stdlib/stdlib.go`

- **Purpose**: Core type/model definitions for stdlib symbol/version metadata and package-level utility helpers.
- **Important symbols/config**:
  - `type Symbol`: exported symbol record (`Name`, `Kind`, `Version`, optional function `Signature`).
  - `type Kind int8` + constants `Invalid/Type/Func/Var/Const/Field/Method`.
  - `type Version int8` with `String()` backed by precomputed `versions` table (filled in `init`).
  - `HasPackage(path string)`: checks presence in `PackageSymbols` (defined elsewhere in package).
  - `(*Symbol).SplitField()` and `(*Symbol).SplitMethod()`: parse encoded field/method symbol names; panic on wrong `Kind`.
- **Dependencies**: `fmt`, `strings`, and package-global `PackageSymbols` plus `versions` array.
- **Integration role**: Shared schema used by generated symbol tables and consumers that need API-surface/version introspection.
- **Risks**:
  - `Version`/`Kind` are `int8`; extending beyond current bounds requires careful table/constant maintenance.
  - `SplitField`/`SplitMethod` trust naming format and can panic or slice incorrectly if data is malformed.
  - `Signature` is documented as not fully unambiguous/parseable yet.
- **Study notes**:
  - `Version.String()` avoids per-call allocation via static array.
  - Method encoding expects forms like `"(*T).M"` or `"(T).M"`; parser strips parentheses then optional `*`.

