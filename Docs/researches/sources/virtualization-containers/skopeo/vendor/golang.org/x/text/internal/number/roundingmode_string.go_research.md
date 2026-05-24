# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/number/roundingmode_string.go

Source group: `group-037666-a37496987bd0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/number/common.go`
- **Purpose:** Core shared type definitions for numbering systems and localized symbol lookup metadata.
- **Important symbols/config:**
  - `system`, `systemData`: numeric system ID, UTF-8 digit width, and zero-digit bytes.
  - `SymbolType`: enum for decimal/group/percent/sign/infinity/NaN/etc. (`NumSymbolTypes` = table width contract).
  - `symOffset` + `hasNonLatnMask`: packed indirection into default-vs-alternative symbol tables.
  - `altSymData`: `(compactTag, symIndex, system)` tuple for locale+numbering-system overrides.
- **Dependencies:** `unicode/utf8`, `internal/language/compact`.
- **Integration role:** Structural glue used by [`number.go`](#sourcesvirtualization-containersskopeovendorgolangorgxtextinternalnumbernumbergo) and generated [`tables.go`](#sourcesvirtualization-containersskopeovendorgolangorgxtextinternalnumbertablesgo) lookup data.
- **Risks:** Bit-packed offset semantics are easy to misuse; correctness depends on generated table invariants.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/number/decimal.go`
- **Purpose:** Decimal representation + conversion + rounding engine from Go numeric inputs to internal digit form.
- **Important symbols/config:**
  - `RoundingMode` enum and `roundFloat`, `digits.round`.
  - `Decimal`/`digits` (mantissa digits, exponent, sign, Inf/NaN flags).
  - `Digits` (render-ready view with `End`, `Comma`, `IsScientific`).
  - Conversion entry points: `Convert`, `ConvertInt`, `ConvertFloat`.
  - Helpers: `normalize`, `trim`, `roundUp/roundDown`, precomputed `scales`.
- **Dependencies:** `math`, `strconv`; uses `RoundingContext` from `pattern.go`.
- **Integration role:** Produces normalized/rounded numeric state consumed by `format.go` rendering.
- **Risks:**
  - Non-`ToNearestEven` float rounding is explicitly approximate (`TODO` referencing Go issue 21714).
  - `roundFloat` has `TODO: check overflow`.
  - `Convert` defaults unknown types to `NaN` (silent behavior may hide caller mistakes).
- **Study notes:** Keep mental model split: `Decimal` = value container, `Digits` = display-shape container.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/number/format.go`
- **Purpose:** Localized rendering pipeline from `Decimal`/`Digits` to final formatted byte output.
- **Important symbols/config:**
  - `Formatter` = `Pattern` + `Info`.
  - Init methods: `InitDecimal/Scientific/Engineering/Percent/PerMille`.
  - Pipeline: `Append`/`Format` -> `FormatDigits` -> `decimalVisibleDigits` or `scientificVisibleDigits` -> `Render`.
  - Render pieces: `appendDecimal`, `appendScientific`, affix parsing via `appendAffix`, special-value handlers.
  - Padding control via `PadRune`, `FormatWidth`, `PadMask` flags.
- **Dependencies:** `strconv`, `unicode/utf8`, `golang.org/x/text/language`; uses `Info` (`number.go`) and `Pattern`/`RoundingContext` (`pattern.go`).
- **Integration role:** Main output stage for user-visible locale-aware number strings.
- **Risks:**
  - Scientific superscript path depends on symbol value `"E"` heuristic.
  - Affix escaping/quoting logic is subtle; malformed affixes can produce unexpected signs/symbol substitution.
  - Padding width counts runes, not grapheme clusters.
- **Study notes:** For bugs, trace in order: visible-digit shaping, then affix insertion, then padding insertion index.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/number/number.go`
- **Purpose:** Locale/tag to numbering-system/symbol resolution and digit/symbol emission API.
- **Important symbols/config:**
  - `Info` with `system` and `symIndex`.
  - `InfoFromLangID`/`InfoFromTag`: core fallback algorithm across locale parents and numbering systems.
  - `IsDecimal`, `WriteDigit`, `AppendDigit`, `Digit`, `Symbol`.
  - `tagToID` uses compact regional IDs.
- **Dependencies:** `unicode/utf8`, `internal/language/compact`, `language`; heavily data-driven by `tables.go`.
- **Integration role:** Supplies localized digits/symbols to `Formatter` and append helpers.
- **Risks:**
  - Fallback logic is complex (default vs alt systems, parent traversal, root fallback); fragile if table ordering assumptions break.
  - Algorithmic numbering systems fall back to ASCII digit behavior for digit-writing paths.
- **Study notes:** This file is the lookup/control-plane; `tables.go` is the data-plane.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/number/pattern.go`
- **Purpose:** CLDR number pattern parser into compact runtime `Pattern` + `RoundingContext`.
- **Important symbols/config:**
  - `Pattern` fields: affix encoding, grouping sizes, padding, flags.
  - `RoundingContext`: min/max integer/fraction/significant digits, increment rounding, exponent digits, digit shift.
  - `ParsePattern` + parser state machine (`number`, `integer`, `fraction`, `sigDigits`, `exponent`, `affix`).
  - `PatternFlag` bitmask controls signs/padding/decimal behavior.
- **Dependencies:** `errors`, `unicode/utf8`.
- **Integration role:** Parses CLDR-style format strings (or generated equivalents) consumed by `Formatter`.
- **Risks:**
  - Stateful parser with many transitions; edge cases around quotes, pad specifiers, and exponent syntax.
  - Several implicit constraints (e.g., affix length <=255 bytes, at least one exponent digit).
- **Study notes:** Key contract: parser normalizes significant-digit+exponent patterns into equivalent min/max fraction/integer settings.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/number/roundingmode_string.go`
- **Purpose:** Generated `String()` implementation for `RoundingMode`.
- **Important symbols/config:** `_RoundingMode_name`, `_RoundingMode_index`, compile-time constant index checks in `_()`.
- **Dependencies:** `strconv`.
- **Integration role:** Debugging/logging readability for rounding modes.
- **Risks:** Regeneration required if enum order/value changes; guarded by compile-time index checks.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/number/tables.go`
- **Purpose:** Generated CLDR-derived lookup tables for numbering systems, symbols, language defaults, and per-tag format presets.
- **Important symbols/config:**
  - `CLDRVersion = "32"`.
  - Number system data: `numSysData`, system constants (`numLatn`, etc.), `systemMap`.
  - Symbol mapping: `symIndex`, `symData` (`stringset.Set`).
  - Locale mapping/fallback data: `langToDefaults`, `langToAlt`.
  - Pattern selection by tag: `tagToDecimal`, `tagToScientific`, `tagToPercent`.
  - Precompiled `formats []Pattern`.
- **Dependencies:** `golang.org/x/text/internal/stringset`.
- **Integration role:** Central generated dataset consumed by `number.go` resolution and `format.go` formatter initialization.
- **Risks:**
  - Large generated constants are hard to audit manually; correctness is generation-pipeline dependent.
  - CLDR version is fixed (v32), so locale behavior may lag newer CLDR changes.
- **Study notes:** Treat as immutable generated artifact; behavior changes should come from generator inputs/tooling, not hand edits.

