# Research: sources/graphics/vulkan-headers/registry/parse_dependency.py

Source group: `group-021890-abc57a58d51a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-headers/registry/apiconventions.py`
- **Purpose:** Selects the API conventions class at import time based on `VULKAN_API`.
- **Important symbols/config:**
  - `defaultAPI = 'vulkan'`
  - `VulkanAPI = os.getenv('VULKAN_API', default=defaultAPI)`
  - Exposes `APIConventions` alias mapped to `VulkanConventions`, `VulkanSCConventions`, or `VulkanBaseConventions`.
- **Dependencies:** `os`, `vkconventions`.
- **Integration role:** Central switch used by other registry tools (notably dependency parsing and generators) to apply per-API naming/formatting behavior.
- **Risks:** Import-time environment dependence; mis-set `VULKAN_API` silently falls back to Vulkan defaults.
- **Study notes:** Check where process environment is set before generator entrypoints to avoid accidental convention mismatch.

## FILE: `sources/graphics/vulkan-headers/registry/base_generator.py`
- **Purpose:** Builds a rich `VulkanObject` model from XML (`vk.xml` + optional `video.xml`) and provides shared parsing/post-processing logic for downstream generators.
- **Important symbols/config:**
  - API selection helpers: `getConventionsForApi`, `APISpecific.createApiVersion`, `APISpecific.createHeaderVersion`.
  - Global generation knobs: `SetOutputFileName`, `SetOutputDirectory`, `SetTargetApiName`, `SetMergedApiNames`, `EnableCaching`.
  - Core class: `BaseGenerator(OutputGenerator)` with major hooks: `beginFile`, `beginFeature`, `genType`, `genCmd`, `genGroup`, `endFile`.
  - Dependency/alias machinery: `applyExtensionDependency`, `buildFullExtensionRequirements`, alias maps (`enumAliasMap`, `structAliasMap`, etc.), `itemRequireSectionDepends`, `itemDefiningExtensions`.
  - Video std parser subclass: `_VideoStdGenerator`.
- **Dependencies:** `vulkan_object` data model classes, `generator.OutputGenerator/GeneratorOptions/write`, `vkconventions`, `reg.Registry`, `xml.etree.ElementTree`, plus stdlib (`copy`, `pickle`, `tempfile`, `os`).
- **Integration role:** Acts as the data-harvesting backbone between Khronos XML registry and concrete emitters; normalizes aliases, extension ownership, feature requirements, sync metadata, formats, SPIR-V, and video codec/std structures.
- **Risks:**
  - Heavy reliance on mutable global state (`globalApiName`, file/directory globals, caching flag).
  - Several assertions encode schema assumptions (e.g., externsync shape, video.xml structure); XML changes may break runs.
  - Hardcoded header major/minor in `createHeaderVersion` can drift from registry evolution.
  - High-complexity post-processing (`applyExtensionDependency`) is sensitive to subtle alias/require semantics.
- **Study notes:** Read lifecycle in order: `beginFile` → repeated `beginFeature/gen*` → `endFile` post-processing; then inspect alias-resolution and defining-requirements logic together since they intentionally separate canonical vs alias requirements.

## FILE: `sources/graphics/vulkan-headers/registry/cgenerator.py`
- **Purpose:** C-language header emitter built on `OutputGenerator`.
- **Important symbols/config:**
  - `CGeneratorOptions`: C-specific toggles (include guards, prototype protection, function pointer emission, MISRA modes, alias macros, parameter alignment, etc.).
  - `COutputGenerator`: sectioned accumulation model (`TYPE_SECTIONS`, `ALL_SECTIONS`), feature-scoped buffering, and emission in `endFeature`.
  - `genProtectString`: converts protect expressions to `#if` blocks via `generator.genProtectDirective`, with warning fallback.
  - C emitters: `genType`, `genStruct`, `genGroup`, `genEnum`, `genCmd`.
- **Dependencies:** `generator` module (`GeneratorOptions`, `OutputGenerator`, errors, helpers), `os`, `re`, and registry metadata attached by framework.
- **Integration role:** Converts parsed registry entities into compilable headers with per-feature guards and optional conditional visibility for exports/prototypes.
- **Risks:**
  - Output correctness depends on option combinations (`protectProto*`, `protectExtensionProto*`, MISRA flags).
  - Protect-expression parse failures degrade to simple `#ifdef`, potentially broadening/narrowing conditions unexpectedly.
  - Section ordering/cross-dependency handling is partly heuristic (e.g., funcpointer routed through struct section).
- **Study notes:** For behavior debugging, inspect `endFeature()` first (all gating and final write order is there), then trace where each generator method appends into section buffers.

## FILE: `sources/graphics/vulkan-headers/registry/generator.py`
- **Purpose:** Core generator framework and utilities shared by language/doc generators.
- **Important symbols/config:**
  - Utility functions: `write`, `noneStr`, `enquote`, `genProtectDirective`, `regSortFeatures`.
  - Option base: `GeneratorOptions` (API selection, extension/version regex filters, dependency behavior flags, conventions object).
  - Engine base: `OutputGenerator` (file lifecycle, logging, enum value resolution, C decl construction helpers, feature lifecycle, registry helpers).
  - Error types: `MissingGeneratorOptionsError`, `MissingRegistryError`, `MissingGeneratorOptionsConventionsError`.
- **Dependencies:** stdlib (`io`, `os`, `re`, `sys`, `tempfile`, `shutil`, `pathlib`, `pdb`) and `spec_tools.util`.
- **Integration role:** Provides the contract that concrete generators follow; handles temp-file output atomics, feature bookkeeping, and common enum/prototype formatting logic.
- **Risks:**
  - Some legacy/dead-path code remains (e.g., alternate `isEnumRequired` path after early return), which can confuse maintenance.
  - `genProtectDirective` silently falls back on parse failure, reducing visibility of malformed expressions.
  - Many methods assume `conventions` and `registry` are set correctly; misuse raises runtime errors late.
- **Study notes:** Treat this as the framework layer: understand `beginFile/endFile`, `beginFeature/endFeature`, and `makeCDecls/enumToValue` before reading specialized generators.

## FILE: `sources/graphics/vulkan-headers/registry/parse_dependency.py`
- **Purpose:** Parses and evaluates dependency/protect expressions used in XML `depends`/`protect` metadata.
- **Important symbols/config:**
  - Grammar/parsing: `dependencyBNF`, `protectBNF`, `dependencyExpr` (pyparsing-based).
  - Converters/evaluators: `evaluateDependency`, `dependencyLanguage*`, `dependencyNames`, `dependencyMarkup`, `protectLanguageC`.
  - Operator semantics: `'+'` = AND, `','` = OR; protect identifiers also support unary `!`.
  - Uses `apiconventions.APIConventions` for version/extension markup formatting.
- **Dependencies:** `pyparsing`, `operator`, `apiconventions`, plus stdlib (`math`, `re` though not heavily used throughout).
- **Integration role:** Feeds expression translation for both human-readable dependency text and C/C-preprocessor condition generation (used via `generator.genProtectDirective` path).
- **Risks:**
  - Uses global `exprStack`; not thread-safe/re-entrant.
  - Inconsistent identifier handling details between evaluation/name extraction and protect parsing can be fragile around negation forms.
  - Parser failures propagate as exceptions to callers unless explicitly caught.
- **Study notes:** Distinguish two paths: dependency language/eval (`dependencyBNF`) vs preprocessor protect translation (`protectBNF` + `protectLanguageC`); both share operator mapping but differ in accepted leaf forms.

