# Research: sources/input/librime/data/test/config_circular_dependency_test.yaml

Source group: `group-022693-204503bbca8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/librime/data/test/config_circular_dependency_test.yaml`
**Purpose**
Exercises circular/recursive config behavior in the compiler/loader path.

**Important symbols/config**
- `__patch: sometimes?` uses optional patch target syntax (`?`).
- `work.__include: /test/home` references another node in the same document.
- Defines `test.home` and `sometimes.home` as patch/include targets.

**Dependencies**
- Self-contained; depends only on compiler support for `__patch`, `__include`, absolute node paths, and optional references.

**Integration role**
- Negative/edge-case fixture to verify cycle handling and optional patch resolution in config graph traversal.

**Risks**
- If cycle detection is weak, recursive include/patch expansion can loop.
- Optional marker can hide real miswires if treated too permissively.

**Study notes**
- Verify exact precedence: include expansion vs patch application.
- Confirm whether optional patch on existing node behaves differently from missing node.

---

## `sources/input/librime/data/test/config_compiler_test.yaml`
**Purpose**
Main feature matrix for config compiler directives: include variants, external includes, patch modes, and list patching.

**Important symbols/config**
- `__include` forms tested: `starcraft`, `/starcraft`, `:starcraft`, `:/starcraft`.
- External include namespace form: `config_test:/terrans`, `config_test:/`.
- `__patch` as path reference (`/local/patch`) and inline literal map/list.
- List insertion marker `@next` in paths like `zerg/ground_units/@next`.
- `patch_list` demonstrates ordered multiple patch operations.

**Dependencies**
- External files: `config_test.yaml` and `starcraft.yaml`.
- Compiler semantics for namespace prefixes, root paths, and patch path expressions.

**Integration role**
- Canonical regression fixture for include/patch parser + executor behavior.

**Risks**
- Path syntax ambiguity across relative/absolute/namespace forms.
- Ordered patches can produce fragile outcomes if operation ordering changes.

**Study notes**
- Track expected final merged tree per test block.
- Validate that `@next` appends in deterministic order.

---

## `sources/input/librime/data/test/config_dependency_test.yaml`
**Purpose**
Tests dependency ordering and chaining in include resolution.

**Important symbols/config**
- `dependency_chaining`: `alpha -> beta -> epsilon`, `delta -> beta`.
- `dependency_priorities`: compares `include then patch` vs `patch then include` placement in YAML.
- External dependency path form: `starcraft:/terrans`, `starcraft:/protoss`.

**Dependencies**
- `starcraft.yaml` for external branches.
- Compiler’s dependency graph and precedence rules.

**Integration role**
- Ensures stable topological resolution and precedence under chained references.

**Risks**
- If ordering is implementation-defined, outputs may regress silently.
- Confusion between textual YAML order and compiler directive execution order.

**Study notes**
- Confirm whether directive key order in mapping affects runtime semantics.
- Check duplicate dependency reuse (`beta`) is memoized, not re-expanded inconsistently.

---

## `sources/input/librime/data/test/config_merge_test.yaml`
**Purpose**
Covers merge semantics for include-triggered tree merges, append operations, and in-place list construction.

**Important symbols/config**
- `__append` used directly and via inline map syntax.
- Patch append path operator `+` (e.g., `terrans/player/+`, `protoss/ground_units/+`).
- Merge triggered by `__include` with local overrides.
- In-place list creation using repeated `__append` patch steps.

**Dependencies**
- `starcraft.yaml` via `starcraft:/` and local alias `starcraft`.
- Compiler support for tree merge, list append, and scalar append.

**Integration role**
- Regression fixture for structural merge behavior across scalar/list/map nodes.

**Risks**
- Scalar append (`player/+`) can be implementation-specific.
- Mixed merge + patch sequencing is easy to break in refactors.

**Study notes**
- Compare behavior for overwrite (`zerg.ground_units: []`) vs append.
- Validate list conversion rule for map nodes containing only directives.

---

## `sources/input/librime/data/test/config_optional_reference_test.yaml`
**Purpose**
Validates graceful handling of missing optional includes/patches.

**Important symbols/config**
- Optional include: `__include: nonexistent.yaml:/?`.
- Optional patches:
  - `local/nonexistent_patch?`
  - `config_test:/nonexistent_patch?`
  - `nonexistent:/patch?`
- Sentinel value: `untouched: true`.

**Dependencies**
- Optional external/local resolution paths; one references `config_test`.

**Integration role**
- Ensures missing optional dependencies do not fail compilation.

**Risks**
- Silent skip behavior can mask typoed paths.
- Optional external file reference may hide packaging issues.

**Study notes**
- Confirm compiler emits warnings vs silent ignore.
- Verify `untouched` remains unchanged after no-op directives.

---

## `sources/input/librime/data/test/config_test.yaml`
**Purpose**
General config fixture with varied scalar/list types for parser and external include tests.

**Important symbols/config**
- Typed values:
  - Bool: `burrowed: true`
  - Float: `pi: 3.1415926`, `energy: 10.111`
  - Hex integer: `produced: 0x1c`
  - String with spaces: `time: 30 seconds`
- Nested mappings and lists under race-themed keys.

**Dependencies**
- Consumed by compiler tests through `config_test:/...` references.

**Integration role**
- Baseline external config source for include/patch resolution.

**Risks**
- Intentional misspellings (`seiged`, `cossair`) can be mistaken for defects.
- Mixed numeric literal forms require consistent YAML loader behavior.

**Study notes**
- Use as schema-free fixture; don’t over-assume domain correctness.
- Good file for validating type preservation through merge/patch operations.

---

## `sources/input/librime/data/test/dictionary_test.dict.yaml`
**Purpose**
Large dictionary fixture for Rime dictionary parsing/loading, including metadata + lexicon body.

**Important symbols/config**
- Header/document split:
  - YAML header between `---` and `...`
  - Body lines as `term<TAB>reading<TAB>weight`
- Metadata fields: `name`, `version`, `sort: by_weight`, encoding comment.
- Includes single-character and multi-word entries with numeric frequencies.

**Dependencies**
- Dictionary parser/tokenizer expecting Rime `.dict.yaml` format.
- UTF-8 handling for CJK text.

**Integration role**
- High-volume test corpus for correctness and performance of dictionary ingestion.

**Risks**
- Very large fixture can slow tests if reloaded repeatedly.
- Duplicate readings/terms and mixed variants require deterministic handling.
- Comment typo (`exerpt`) suggests fixture is practical, not curated.

**Study notes**
- Useful to test weight sorting and segmentation behavior.
- Verify parser correctly switches from YAML header to tabular body.

---

## `sources/input/librime/data/test/starcraft.yaml`
**Purpose**
External reference fixture used by config include/merge/dependency tests.

**Important symbols/config**
- Simple nested map/list structure:
  - `terrans.player`
  - `protoss.ground_units`, `protoss.player`
  - `zerg.ground_units`, `zerg.player`
- No compiler directives; pure data file.

**Dependencies**
- Consumed by files using `starcraft:/...` includes.

**Integration role**
- Stable external data source to validate cross-file include semantics.

**Risks**
- If modified, many compiler tests may fail due to expected output drift.
- Limited data breadth; doesn’t cover deeply nested mixed-type cases.

**Study notes**
- Treat as baseline fixture for deterministic external include behavior.
- Good reference for verifying path resolution into list-bearing branches.

