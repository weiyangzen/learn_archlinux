# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/text/feature/plural/message.go

Source group: `group-037660-0bf92badb11c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/feature/plural/common.go`

**Purpose**
Defines the low-level shared primitives for plural rule evaluation: plural categories, selector parsing map, encoded rule op flags, and matcher limits.

**Important symbols / configuration**
- `type Form byte` with constants: `Other`, `Zero`, `One`, `Two`, `Few`, `Many`.
- `countMap map[string]Form`: maps textual selectors to `Form`.
- `type pluralCheck struct { cat byte; setID byte }`: compact encoded rule entry.
- `type opID byte` + bit flags:
  - behavior flags: `opMod`, `opNotEqual`
  - operand types: `opI`, `opN`, `opF`, `opV`, `opW`
  - special hard-coded ops: `opBretonM`, `opItalian800`, `opAzerbaijan00s`
- constants driving matcher semantics:
  - `andNext`, `formMask`, `opShift`
  - `numN=100`, `maxMod=100`

**Dependencies**
- No imports; consumed by `plural.go` and `message.go`.

**Integration role**
This file is the contract for how generated tables encode rules and how runtime logic decodes them.

**Risks**
- Bit-level encoding (`cat` packing) is fragile if generation/runtime logic diverge.
- Hard-coded language exceptions in op IDs can become stale if CLDR semantics change.

**Study notes**
- Understand `cat` layout first (`op` in high bits, form in low bits) before reading matcher code.
- `numN`/`maxMod` indicate the engine is optimized around modulo/mask lookups, not full arithmetic evaluation.

---

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/feature/plural/message.go`

**Purpose**
Implements plural-aware message selection for the `catalog.Message` pipeline, including compile-time selector encoding and runtime branch resolution.

**Important symbols / configuration**
- `type Interface`: custom plural providers via `PluralForm(language.Tag, scale)`.
- `Selectf(arg, format, cases...) catalog.Message`:
  - parses format verb/precision (`f`, `e`, `g`, `d`, or default) to determine plural evaluation mode.
- `type message` (`arg`, `kind`, `scale`, `cases`) implements `Compile`.
- `compileSelector` supports selectors:
  - category names (`"one"`, `"few"`, etc.)
  - exact match `=x`
  - less-than `<x`
- `execute(*catmsg.Decoder) bool`:
  - obtains argument
  - derives digits/form via `number.VisibleDigits`, `Interface`, or formatter fallback
  - evaluates encoded cases in order, first match wins.

**Dependencies**
- Standard: `fmt`, `io`, `reflect`, `strconv`.
- Internal x/text: `catmsg`, `number`.
- Public x/text: `language`, `message/catalog`.

**Integration role**
Bridge between i18n message catalogs and plural rules (`cardinal`) by compiling selectors and evaluating them against runtime numeric arguments.

**Risks**
- Selector errors are runtime compile errors (`Compile`) and can break message registration.
- Behavior depends on format-derived scale/precision; incorrect format string can change plural bucket.
- If argument cannot be converted meaningfully (`NaN`/`Inf`), form falls back effectively toward `Other`.

**Study notes**
- Case ordering matters; first matching selector executes.
- `validForms(cardinal, lang)` enforces language-supported forms during compile, which is a useful early guardrail.

---

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/feature/plural/plural.go`

**Purpose**
Core plural engine: maps language + numeric operands/digits to CLDR plural categories for both cardinal and ordinal rules.

**Important symbols / configuration**
- `type Rules` holds:
  - `rules []pluralCheck`
  - `index []byte`
  - `langToIndex []byte`
  - `inclusionMasks []uint64`
- Globals:
  - `Cardinal`, `Ordinal`
  - backing instances `cardinal`, `ordinal` from generated tables.
- Conversion/evaluation helpers:
  - `getIntApprox(...)`: bounded integer extraction with overflow sentinel (`big`).
  - `MatchDigits(...) Form`
  - `MatchPlural(...) Form` (CLDR operand API surface)
  - `validForms(...) []Form`
  - `matchPlural(...) Form`: main rule loop using op decoding + bitmask membership.
  - `tagToID(...)` via compact language ID.

**Dependencies**
- `golang.org/x/text/internal/language/compact`
- `golang.org/x/text/internal/number`
- `golang.org/x/text/language`

**Integration role**
This is the evaluator used by higher-level APIs (`message.go` execute path) and any direct caller needing plural forms.

**Risks**
- Performance/size tradeoff is table-driven and modulo-limited (`maxMod=100`); correctness depends on CLDR-to-table generation fidelity.
- Large operand handling is approximate by design (mod/sentinel behavior), so callers expecting exact huge-number semantics need caution.
- `tagToID` regional compaction behavior may affect fallback mapping in edge locale tags.

**Study notes**
- Read `matchPlural` switch cases alongside `opID` definitions in `common.go`.
- `andNext` logic means consecutive rule entries can express conjunction chains.

---

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/feature/plural/tables.go`

**Purpose**
Generated CLDR-derived data tables that parameterize the plural engine (cardinal + ordinal).

**Important symbols / configuration**
- `CLDRVersion = "32"`.
- Ordinal datasets:
  - `ordinalRules`, `ordinalIndex`, `ordinalLangToIndex`, `ordinalInclusionMasks`.
- Cardinal datasets:
  - `cardinalRules`, `cardinalIndex`, `cardinalLangToIndex`, `cardinalInclusionMasks`.
- Embedded metadata comments include slot usage, byte sizes, and checksum.

**Dependencies**
- No imports; consumed by `plural.go` initialization.

**Integration role**
Supplies all language-specific rule mappings and inclusion masks that make runtime matching constant-time-ish with compact memory.

**Risks**
- Generated file; manual edits are unsafe and non-persistent.
- CLDR version is fixed at generation time; behavior may lag newer CLDR changes.
- Any mismatch between generator version and runtime decoder assumptions can silently skew plural outcomes.

**Study notes**
- `*LangToIndex` maps compact language IDs to rule ranges (`*Index`) and then to `pluralCheck` slices.
- `*InclusionMasks` are the critical precomputed sets used by `matchPlural` bit tests.

