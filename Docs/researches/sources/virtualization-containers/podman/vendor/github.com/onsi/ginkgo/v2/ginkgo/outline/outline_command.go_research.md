# Research: sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/ginkgo/outline/outline_command.go

Source group: `group-035386-3958d9f90d25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/ginkgo/outline/ginkgo.go`

- **Purpose**: Defines the internal outline tree model (`ginkgoNode`) and AST-to-node extraction logic for Ginkgo calls (`Describe`, `It`, `Entry`, hooks, focus/pending variants, labels, text, positions).
- **Important symbols/config**
  - `ginkgoMetadata`: serialized shape for each outline entry (`Name`, `Text`, offsets, `Spec`, `Focused`, `Pending`, `Labels`).
  - `ginkgoNode` + `Nodes`: tree structure, with traversal helpers `PreOrder`, `PostOrder`, `Walk`.
  - `PropagateInheritedProperties()`: pushes inherited `Pending`/`Focused` down the tree.
  - `BackpropagateUnfocus()`: implements Ginkgo rule that focused leaf specs unfocus focused ancestors.
  - `ginkgoNodeFromCallExpr(...)`: main classifier for recognized Ginkgo call names and focused/pending behavior.
  - `textFromCallExpr`, `labelFromCallExpr`, `pendingFromCallExpr`: argument extraction utilities.
- **Dependencies**
  - Go AST/token packages (`go/ast`, `go/token`) for structural parsing and source offsets.
  - `strconv` for unquoting literals.
  - `github.com/onsi/ginkgo/v2/types` for label validation (`ValidateAndCleanupLabel`).
- **Integration role**: Core parsing engine used by `FromASTFile` in `outline.go`; all output formats depend on the correctness of this node extraction and property propagation.
- **Risks / edge cases**
  - `labelFromCallExpr`/`pendingFromCallExpr` only detect `Label(...)`/`Pending` as `ast.Ident`; qualified forms (for example `ginkgo.Label(...)`) are skipped.
  - `BackpropagateUnfocus` uses stack discipline tied to tree shape; future traversal or node-shape changes can break focus resolution subtly.
  - `textFromCallExpr` only reads first arg literal; computed/non-literal text becomes `"undefined"` fallback.
- **Study notes**
  - Focus/pending semantics are two-phase: first unfocus ancestors from focused leaves, then propagate inherited flags.
  - Package qualification matching is strict and tied to import style handled in `import.go`.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/ginkgo/outline/import.go`

- **Purpose**: Resolves the effective package identifier for a specific import path within an AST file.
- **Important symbols/config**
  - `packageNameForImport(f, path)`: returns alias/default/dot-import form as `*string` (`nil` if not imported).
  - `importSpec`: scans imports for matching path.
  - `importPath`: unquotes import path literal.
- **Dependencies**
  - `go/ast`, `strconv`, `strings`.
  - Logic copied from Go tools internals (commented provenance).
- **Integration role**: Supplies `ginkgoPackageName` to `FromASTFile`, which gates whether encountered calls are treated as Ginkgo symbols.
- **Risks / edge cases**
  - `importSpec` uses `strings.HasPrefix(importPath, path)` instead of exact match; can match unintended longer paths sharing prefix.
  - Default name fallback hardcodes `"ginkgo"` when `spec.Name` is nil; this assumes standard import naming behavior.
- **Study notes**
  - Dot import is normalized to empty string (`""`), enabling unqualified function-call matching in `ginkgo.go`.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/ginkgo/outline/outline.go`

- **Purpose**: Builds an outline from a parsed Go AST and renders it (CSV/indented CSV/JSON).
- **Important symbols/config**
  - `FromASTFile(fset, src)`: orchestrates import validation, AST walk, tree build, subtree expansion, focus/pending propagation.
  - `ginkgoImportPath`: required import (`github.com/onsi/ginkgo/v2`).
  - `outline` struct with custom `MarshalJSON()` returning node list directly.
  - `String()` / `StringIndent(width)`: CSV emitters with optional indentation per tree depth.
  - `expandSubtree` + `splitSubtreeSubnodes`: special handling for `DescribeTableSubtree` to mirror runtime Entry expansion.
- **Dependencies**
  - `golang.org/x/tools/go/ast/inspector` for efficient traversal.
  - Standard libs for formatting/serialization (`bytes`, `csv`, `json`, `fmt`, `strconv`, `strings`).
  - Internal helpers from `ginkgo.go` and `import.go`.
- **Integration role**: Central API used by CLI command layer (`outline_command.go`); produces the canonical data model consumed by all output formats.
- **Risks / edge cases**
  - Stack pop logic in traversal relies on matching start/end offsets; structurally safe today but sensitive to future node-handling changes.
  - `expandSubtree` assigns same `subNodes` slice to each entry (shared references); later mutation could have cross-entry side effects.
  - `splitSubtreeSubnodes` uses name substring check (`Contains("Entry")`), which is permissive.
- **Study notes**
  - Empty-but-valid result (`[]`) is returned if file imports Ginkgo but has no recognized symbols.
  - Import absence is treated as hard error, not empty outline.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/ginkgo/outline/outline_command.go`

- **Purpose**: CLI wiring for `ginkgo outline <filename>` with format selection (`csv`, `indent`, `json`) and stdin support.
- **Important symbols/config**
  - `BuildOutlineCommand()`: registers command metadata, docs, and `--format` flag.
  - Constants: `indentWidth=4`, `stdinAlias="-"`, usage text.
  - `outlineFile(args, format)`: validates args, opens source, parses AST, builds outline, prints chosen format.
- **Dependencies**
  - Ginkgo internal command/flag libs: `github.com/onsi/ginkgo/v2/ginkgo/command`, `github.com/onsi/ginkgo/v2/types`.
  - Go parser/token/os/json/fmt.
  - `FromASTFile` from `outline.go`.
- **Integration role**: User-facing entrypoint that turns source files into machine/human-consumable outline output.
- **Risks / edge cases**
  - JSON branch logs marshal error with `println` instead of command abort path consistency.
  - File opened via `os.Open` is not explicitly closed (usually harmless for short-lived CLI, but still resource hygiene issue).
  - Parse mode `0` means no comments/type info; extraction intentionally stays syntactic.
- **Study notes**
  - Input contract is strict: exactly one argument.
  - Stdin flow (`-`) enables pipeline usage (`cat file | ginkgo outline -`).

