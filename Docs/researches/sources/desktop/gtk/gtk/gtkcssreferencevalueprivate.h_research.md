# Research: sources/desktop/gtk/gtk/gtkcssreferencevalueprivate.h

Source group: `group-010518-3ed701c4c664`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gtk/gtkcssnumbervalue.c`
- **Purpose**: Core numeric CSS value engine for GTK: parsing, normalization, computation, serialization, arithmetic (`calc`, `min/max`, `clamp`, trig/log/pow, `round/mod/rem`), transitions, and color-channel numeric extraction.
- **Important symbols/config**:
  - `NumberValueType` drives runtime variant (`TYPE_DIMENSION`, `TYPE_CALC`, `TYPE_COLOR_COORD`, etc.).
  - `_GtkCssValue` union stores either scalar dimension, n-ary math term array, or deferred color coordinate reference.
  - `canonical_unit()`, `get_converted_value()`, `unit_is_compute_time()` control when simplification is legal pre-compute.
  - `gtk_css_math_value_new()` performs eager simplification where safe; otherwise preserves expression tree.
  - Parse flags gate functions (`GTK_CSS_PARSE_NUMBER`, `...ANGLE`, etc.) and decide allowed math functions.
- **Dependencies**: `gtkcsscalcvalue`, `gtkcssdimensionvalue`, `gtkcsscolorvalue`, parser/token APIs, style context (`dpi`, font size), libc math + `fenv` rounding mode APIs.
- **Integration role**: Central value type used by many property parsers and compute paths; feeds transition/interpolation, printing, and resolved numeric extraction used by layout/paint.
- **Risks**:
  - Float equality checks (`==`) in equality/singleton paths can be brittle with non-literal results.
  - `fesetround()` global FP environment changes can be thread-sensitive depending on platform/runtime assumptions.
  - Unit-compatibility logic is intentionally strict; mistakes here can cause incorrect early folding.
  - Special-value behavior (`NaN`, infinities, zero divisors) must match CSS expectations; easy regression surface.
- **Study notes**: Read as three phases: parse/build expression tree -> partial simplify with unit guards -> compute-time conversion to px/deg/s and runtime evaluation.

---

### `sources/desktop/gtk/gtk/gtkcssnumbervalueprivate.h`
- **Purpose**: Private API contract for numeric CSS values.
- **Important symbols/config**:
  - `GtkCssNumberParseFlags` controls parse domain and positivity checks.
  - `GtkCssNumberParseContext` supplies color-space context for channel identifiers.
  - Exposes constructors, arithmetic helpers, canonical getters, parsing entrypoints, and `ROUND_*` modes.
- **Dependencies**: Parser/tokenizer internals, `GtkCssValue`, color internals.
- **Integration role**: Used by property-specific parsers and value implementations needing numeric composition.
- **Risks**: Flag misuse can permit/forbid wrong grammar; private header means ABI flexibility but tighter internal coupling.
- **Study notes**: Map each exported function to its implementation in `gtkcssnumbervalue.c` to understand lifecycle.

---

### `sources/desktop/gtk/gtk/gtkcsspalettevalue.c`
- **Purpose**: Represents named palette maps (`name -> color value`) including default semantic palette entries.
- **Important symbols/config**:
  - `_GtkCssValue` stores parallel arrays `color_names[]`/`color_values[]`.
  - `default_palette` singleton uses names `error/success/warning/accent` mapped to named symbolic colors.
  - Parse grammar: `default` or comma-separated `ident color`.
  - Transition merges key sets and interpolates shared names.
- **Dependencies**: Color value parser/compute, generic value compute/resolve/transition helpers, GLib arrays.
- **Integration role**: Supports CSS palette-like properties and symbolic theming flows.
- **Risks**:
  - Duplicate names are not explicitly deduplicated at parse; behavior relies on sorted arrays and linear lookup semantics.
  - Transition for non-overlapping keys is abrupt (explicitly noted in comment).
  - O(n²) bubble sort is fine for small palettes but not scalable.
- **Study notes**: Inspect `compute` vs `resolve`: compute handles normal value computation; resolve only acts when `currentColor` dependencies exist.

---

### `sources/desktop/gtk/gtk/gtkcsspalettevalueprivate.h`
- **Purpose**: Private declarations for palette value construction, parsing, and lookup.
- **Important symbols/config**: `gtk_css_palette_value_new_default()`, `gtk_css_palette_value_parse()`, `gtk_css_palette_value_get_color()`.
- **Dependencies**: Parser/tokenizer internals, base `GtkCssValue`.
- **Integration role**: Entry points for property parsers needing palette semantics.
- **Risks**: Lookup is linear; callers should not assume hash-map behavior.
- **Study notes**: Pair with `gtkcsspalettevalue.c` for ownership/ref semantics of returned color values.

---

### `sources/desktop/gtk/gtk/gtkcsspositionvalue.c`
- **Purpose**: Encapsulates two-axis CSS position values (`x`,`y`) and parsing of keyword/length/percentage forms.
- **Important symbols/config**:
  - `_GtkCssValue` stores two numeric `GtkCssValue*`.
  - Parser handles keywords (`left/right/top/bottom/center`), mixed forms, spacing shorthand variant.
  - Printing canonicalizes common forms (`center`, `repeat keyword` style outputs).
- **Dependencies**: Numeric value parser/getter, generic compute/transition/value APIs.
- **Integration role**: Used by background-position-like properties and spacing parsers requiring two coordinates.
- **Risks**:
  - Complex keyword ordering/swap logic is subtle; invalid combos can regress easily.
  - Transition depends on child transitions; if either axis non-transitionable, whole transition fails.
- **Study notes**: Trace `position_value_parse()` branches with examples to verify CSS compatibility edges.

---

### `sources/desktop/gtk/gtk/gtkcsspositionvalueprivate.h`
- **Purpose**: Private API for creating/parsing/getting CSS position values.
- **Important symbols/config**: constructors/parsers and numeric getters `_get_x/_get_y(one_hundred_percent)`.
- **Dependencies**: parser/tokenizer internals, base value type.
- **Integration role**: Called from property parsers and compute-time evaluators.
- **Risks**: Getter interpretation depends on correct `%` base passed by caller.
- **Study notes**: Treat as thin façade over `gtkcsspositionvalue.c`.

---

### `sources/desktop/gtk/gtk/gtkcssprovider.c`
- **Purpose**: Main CSS stylesheet provider: load CSS from bytes/file/resource/theme, parse rules/declarations/@-rules, resolve media conditions, build selector tree, and serve style lookup.
- **Important symbols/config**:
  - `GtkCssProviderPrivate` holds parsed state: rulesets, selector tree, symbolic colors, keyframes, source metadata, media preference props.
  - Properties: `prefers-color-scheme`, `prefers-contrast`, `prefers-reduced-motion`; changes can trigger full reparse/rerender.
  - Parser pipeline: `parse_stylesheet -> parse_statement -> parse_ruleset/at-rule`.
  - Supported at-rules in this file: `@import`, `@media`, `@define-color`, `@keyframes`.
  - Ruleset storage: `GtkCssRuleset` with normal properties + custom properties map.
  - Postprocess sorts by selector specificity and builds optimized selector tree.
- **Dependencies**: parser/tokenizer, selector engine/tree builder, style property registry, variable/reference values, keyframes/media-query subsystems, GLib/GObject/GIO.
- **Integration role**: Central style-provider backend used by GTK style resolution and theme loading.
- **Risks**:
  - Reparse-on-property-notify can be expensive on large stylesheets.
  - Recursive import handling is guarded but import error handling is non-fatal, so silent partial styling is possible.
  - Lifetime/ownership complexity (`owns_styles`, sections, resources) is high-risk for leaks/UAF if modified.
  - Selector ordering and tree build correctness are critical; bugs here alter cascade behavior globally.
- **Study notes**: Best entry points for behavior: `gtk_css_provider_load_from_*`, `gtk_css_style_provider_lookup`, and `gtk_css_provider_postprocess`.

---

### `sources/desktop/gtk/gtk/gtkcssprovider.h`
- **Purpose**: Public API surface for `GtkCssProvider`.
- **Important symbols/config**:
  - Constructor, loaders (`from_string/bytes/file/path/resource`, deprecated `from_data`), `load_named`, `to_string`.
  - Public type macros and autoptr cleanup.
- **Dependencies**: GIO + public GTK CSS headers.
- **Integration role**: Application-facing API to load and apply CSS theme/style data.
- **Risks**: `load_named` deprecated path indicates migration toward explicit loaders + media queries.
- **Study notes**: Public API is intentionally small; most behavior lives in private implementation.

---

### `sources/desktop/gtk/gtk/gtkcssproviderprivate.h`
- **Purpose**: Private helpers for theme-dir discovery, provider theme-dir introspection, and CSS section retention toggle.
- **Important symbols/config**: `_gtk_get_theme_dir()`, `_gtk_css_provider_get_theme_dir()`, `gtk_css_provider_set_keep_css_sections()`.
- **Dependencies**: private provider type.
- **Integration role**: Used internally and by tooling like inspector/debug workflows.
- **Risks**: `keep_css_sections` increases retained metadata; potential memory/perf impact.
- **Study notes**: Connects to debug/inspection features rather than core matching logic.

---

### `sources/desktop/gtk/gtk/gtkcssreferencevalue.c`
- **Purpose**: Implements deferred CSS variable references (`var(...)`) as value objects resolved at compute time with fallback and animation-taint handling.
- **Important symbols/config**:
  - `_GtkCssValue` stores target property, token-stream value, source file, optional shorthand subproperty index.
  - `resolve_references_do()` recursively resolves custom-property references, tracks expanded token length, and enforces `MAX_TOKEN_LENGTH`.
  - `ResolveResult` distinguishes invalid vs animation-tainted propagation rules.
  - `gtk_css_value_reference_compute()` reparses expanded stream as target property value; falls back to unset on failure.
- **Dependencies**: variable value/set internals, custom property pool, parser token-stream constructor, shorthand/array value helpers, style provider error emission.
- **Integration role**: Bridge between stored token streams and concrete typed property values during style computation.
- **Risks**:
  - Recursive resolution and fallback chains are complex; cycle/taint semantics are subtle regression points.
  - Reparsing expanded streams means parser compatibility directly affects variable behavior.
  - Length cap prevents blowups but can invalidate deeply expanded legal-ish inputs.
- **Study notes**: Key for modern CSS custom properties in GTK; examine together with variable-set implementation for full resolution semantics.

---

### `sources/desktop/gtk/gtk/gtkcssreferencevalueprivate.h`
- **Purpose**: Private constructor API for reference values and shorthand subproperty tagging.
- **Important symbols/config**: `_gtk_css_reference_value_new()`, `_gtk_css_reference_value_set_subproperty()`.
- **Dependencies**: style property internals, variable value internals.
- **Integration role**: Used by CSS provider declaration parsing when variable references are present.
- **Risks**: Caller must set subproperty only for shorthand-backed references.
- **Study notes**: Thin API, but central in `gtkcssprovider.c` declaration parsing path.

---

### `sources/desktop/gtk/gtk/gtkcssrepeatvalue.c`
- **Purpose**: Value type for background-repeat and border-image-repeat two-axis enums with parsing/printing.
- **Important symbols/config**:
  - `_GtkCssValue` stores `x`,`y` `GtkCssRepeatStyle`.
  - Static preallocated singleton matrix values for all combinations; constructors return refs to canonical instances.
  - Background parser supports `repeat-x/repeat-y` aliases; border parser uses `stretch/repeat/round/space`.
- **Dependencies**: parser internals, base value framework.
- **Integration role**: Efficient enum-like value handling for repeat-related CSS properties.
- **Risks**:
  - Transition intentionally unsupported (`NULL`), so animations between repeat styles are discrete/unavailable.
  - Shared enum maps `NO_REPEAT` and `STRETCH` to same numeric value; correct only because class/type context disambiguates print semantics.
- **Study notes**: Good example of compact singleton value strategy.

---

### `sources/desktop/gtk/gtk/gtkcssrepeatvalueprivate.h`
- **Purpose**: Private declarations and enum for repeat value parsing/construction/accessors.
- **Important symbols/config**: `GtkCssRepeatStyle` enum and separate background/border helper APIs.
- **Dependencies**: parser/tokenizer + base value.
- **Integration role**: Consumed by property parsers for repeat semantics.
- **Risks**: Alias enum values require careful use with correct value class.
- **Study notes**: Header mirrors the two concrete value classes in `.c`.

---

### `sources/desktop/gtk/gtk/gtkcssselector.c`
- **Purpose**: Full selector parser/matcher plus selector-tree construction/optimization for fast rule matching and change tracking.
- **Important symbols/config**:
  - `GtkCssSelectorClass` vtable model per selector kind (name/class/id/pseudo/combinators/not).
  - Parser supports simple selectors, combinators (` `, `>`, `+`, `~`), pseudo-classes (`:hover`, `:nth-child`, `:not`, `:dir`, etc.).
  - Matching is recursive through selector chain via per-class iterator semantics.
  - Specificity calculation in `_gtk_css_selector_compare()`.
  - Selector tree (`GtkCssSelectorTree`) uses offset-packed nodes and grouped initial selector splitting for lookup speed.
  - Change propagation uses selector category plus `GtkCssChange` bit synthesis.
- **Dependencies**: CSS parser/tokenizer, CSS node API, counting bloom filter, provider integration for tree match printing/comparison.
- **Integration role**: Core engine behind provider rule matching (`gtk_css_style_provider_lookup`) and invalidation-change computation.
- **Risks**:
  - Parser for `an+b` grammar is intricate and easy to break on edge tokenization cases.
  - Tree builder’s offset arithmetic/fixups are memory-layout sensitive.
  - Match correctness depends on visible-sibling traversal semantics; UI state changes may expose subtle bugs.
- **Study notes**: Split learning into (1) parsing, (2) runtime recursive matching, (3) tree builder and bloom-filter-assisted pruning.

---

### `sources/desktop/gtk/gtk/gtkcssselectorprivate.h`
- **Purpose**: Private interface for selector parsing/copy/print/match plus selector-tree operations and builder.
- **Important symbols/config**:
  - Defines generated dynamic array type `GtkCssSelectorMatches`.
  - Exposes tree match/get-change/build/free APIs used by provider and style lookup.
- **Dependencies**: parser/tokenizer, node/change types, counting bloom filter.
- **Integration role**: Contract layer between selector engine implementation and CSS provider/style resolver.
- **Risks**: Internal API surface is broad; misuse can desync selector-tree and ruleset references.
- **Study notes**: Use as map of which selector capabilities are consumed externally versus purely internal helpers.

