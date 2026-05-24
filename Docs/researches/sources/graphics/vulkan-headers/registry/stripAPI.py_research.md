# Research: sources/graphics/vulkan-headers/registry/stripAPI.py

Source group: `group-021891-f47dc8182649`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/vulkan-headers/registry/reg.py`
**Purpose**
Core registry engine for Vulkan XML processing and codegen orchestration. It parses `<registry>` XML into typed dictionaries, applies API filtering/merging, resolves dependencies, tags required/removed/deprecated symbols, and drives generator callbacks (`beginFile/beginFeature/genType/.../endFile`).

**Important symbols / configuration**
- Top-level helpers:
  - `apiNameMatch()`: API-name matching against comma-separated XML attributes.
  - `matchAPIProfile()`: strict API/profile gating for `<require>/<remove>/<deprecate>`.
  - `mergeAPIs()`: merges multiple API variants into one target API and deduplicates definitions by symbol name.
  - `mergeInternalFeatures()`: folds `apitype="internal"` features into first dependent public feature.
  - `stripNonmatchingAPIs()`: tree-prunes elements whose explicit `api` doesn’t match target.
- Info model classes:
  - `BaseInfo` + `TypeInfo`, `GroupInfo`, `EnumInfo`, `CmdInfo`, `FeatureInfo`, `SpirvInfo`, `FormatInfo`, `Sync*Info`.
  - Track mutable generation state (`required`, `declared`, `emit`), deprecation metadata, and per-kind fields.
- `Registry`:
  - Parsing/indexing: `parseTree()`, `addElementInfo()`, `lookupElementInfo()`.
  - Requirement propagation: `markTypeRequired()`, `markEnumRequired()`, `markCmdRequired()`, `markRequired()`.
  - Feature pass orchestration: `fillFeatureDictionary()`, `requireFeatures()`, `removeFeatures()`, `deprecateFeatures()`, `apiGen()`.
  - Dependency expression handling: `requireDependsSatisfied()` via `evaluateDependency(...)`.
  - Output hooks into `OutputGenerator` implementation.

**Dependencies**
- Standard libs: `copy`, `re`, `sys`, `xml.etree.ElementTree`, `collections`.
- Local modules: `generator` (`GeneratorOptions`, `OutputGenerator`, `noneStr`, `write`), `apiconventions.APIConventions`, `parse_dependency.evaluateDependency`.
- External: `pyparsing.ParseException`.

**Integration role**
- Central shared backend for registry-derived outputs (headers, validity data, SPIR-V/format/sync metadata emission).
- Consumed by other scripts/tools that need normalized, API-specific registry views.
- Provides reusable utility functions (`stripNonmatchingAPIs`) used by standalone filtering scripts.

**Risks / caveats**
- `mergeInternalFeatures()` dependency parsing is intentionally simple (`+`/`,` split); complex boolean expressions are not fully interpreted there.
- Many operations mutate XML tree in place (e.g., enum removal, group injection); repeated generation on same parsed tree can have stateful side effects.
- Alias/dependency handling is broad and recursive; malformed alias chains can raise runtime errors.
- Behavior depends heavily on regex/config in `genOpts` (`versions`, `emitversions`, `add/removeExtensions`, etc.); misconfiguration can silently exclude content.
- TODO note in `requireDependsSatisfied()` includes a VulkanSC-specific hardcoded exception (`VK_VERSION_1_3`, `VK_VERSION_1_4`), indicating temporary policy logic.

**Study notes**
- Read `apiGen()` as the control-flow spine: select features/extensions → pass 1 require/deprecate → pass 2 remove → pass 3 emit.
- For correctness audits, focus on:
  - alias resolution paths,
  - `<require depends="...">` evaluation,
  - extension include/remove precedence,
  - enum injection into `<enums>` groups.
- To understand generated output shape, map each `gen.*` callback invocation site to concrete generator subclasses.

---

### `sources/graphics/vulkan-headers/registry/stripAPI.py`
**Purpose**
Minimal CLI utility to filter registry XML by API name, removing elements with non-matching explicit `api` attributes.

**Important symbols / configuration**
- CLI args:
  - `-input` (required), `-output` (required), `-keepAPI` (optional).
- Core call:
  - `stripNonmatchingAPIs(tree.getroot(), args.keepAPI, actuallyDelete=True)` from `reg.py`.
- Writes filtered XML via `ElementTree.write(...)`.

**Dependencies**
- Standard: `argparse`, `xml.etree.ElementTree`.
- Local: `from reg import stripNonmatchingAPIs`.

**Integration role**
- Standalone preprocessing step for producing Vulkan-only or VulkanSC-only XML snapshots.
- Mirrors the runtime filtering used inside `Registry.parseTree()` when API merging is not enabled.

**Risks / caveats**
- Only elements with explicit `api` attributes are filtered; untagged elements remain.
- No schema validation/output formatting options; relies on source XML correctness.
- `-keepAPI` omitted means no filtering (input is effectively copied).

**Study notes**
- Good reference implementation for consumers using `xml.etree` directly.
- Use alongside `reg.py` to compare offline pre-filtering vs in-registry dynamic filtering behavior.

