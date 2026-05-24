# Research: sources/input/librime/src/rime/algo/syllabifier.cc

Source group: `group-022707-23caf5cb2805`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/librime/src/rime/algo/algebra.cc`
- **Purpose:** Implements spelling-algebra application over single strings and whole spelling scripts (`Script`), including merge and debug dump utilities.
- **Important symbols/configuration:** `Script::AddSyllable`, `Script::Merge`, `Script::Dump`; `Projection::Load` (loads formula list), `Projection::Apply(string*)`, `Projection::Apply(Script*)`.
- **Dependencies:** `Calculus` parser/executor, `ConfigList/ConfigValue`, `Spelling` + `SpellingProperties`, STL containers/algorithms, file I/O.
- **Integration role:** Executes configured algebra formulas sequentially; for `Script`, each round rebuilds a transformed map using `addition()`/`deletion()` behavior of each `Calculation`.
- **Risks:** `Dump()` indexes `"-ac?!"` by `SpellingType`; out-of-range enum values can cause invalid indexing. Script apply can expand variants significantly. Load/apply aborts on first hard error.
- **Study notes:** `Merge()` composes per-rule property deltas first, then deduplicates by spelling text and reconciles properties with `Update()`.

## `sources/input/librime/src/rime/algo/algebra.h`
- **Purpose:** Declares algebra-facing data structures: `Script` (spelling map) and `Projection` (ordered list of calculations).
- **Important symbols/configuration:** `Script` inherits `map<string, vector<Spelling>>`; `Projection::calculation_` stores parsed calculations.
- **Dependencies:** `rime/common.h`, `rime/config.h`, local `spelling.h`, forward declarations for `Calculation`/`Schema`.
- **Integration role:** Public API boundary for loading schema formulas and applying them to spelling data.
- **Risks:** Inheriting directly from STL container exposes full map API and can weaken invariants.
- **Study notes:** `Projection` only exposes load/apply; lifecycle of parsed calculations is internal.

## `sources/input/librime/src/rime/algo/calculus.cc`
- **Purpose:** Implements formula parsing and concrete calculation behaviors (transliteration, regex transforms, erase, derive/fuzz/abbrev/correction).
- **Important symbols/configuration:** penalty constants (`kAbbreviationPenalty`, `kFuzzySpellingPenalty`, `kCorrectionPenalty`); `Calculus::Register/Parse`; subclass `Parse` and `Apply` methods.
- **Dependencies:** Boost string split + regex, `utf8::unchecked` helpers, `Spelling` property model.
- **Integration role:** Converts textual algebra definitions into executable `Calculation` objects used by `Projection`.
- **Risks:** `Transliteration::Apply` uses fixed 256-byte buffer (long outputs fail to apply). `utf8::unchecked` assumes valid UTF-8. Formula delimiter parsing is compact but opaque.
- **Study notes:** `Derivation::Parse` supports tag-based specialization (`correction`, `abbrev`, `fuzz`) while defaulting to generic derivation.

## `sources/input/librime/src/rime/algo/calculus.h`
- **Purpose:** Defines calculation interface hierarchy and parser registry.
- **Important symbols/configuration:** `Calculation` virtual API plus `addition()/deletion()` toggles; concrete classes `Transliteration`, `Transformation`, `Erasion`, `Derivation`, `Fuzzing`, `Abbreviation`, `Correction`.
- **Dependencies:** Boost regex, common Rime headers, `spelling.h`.
- **Integration role:** Contract layer between formula text and runtime spelling mutation.
- **Risks:** Ownership relies on raw factory return pointers (wrapped elsewhere); incorrect subclass override of addition/deletion changes script semantics globally.
- **Study notes:** `Erasion` disables addition, `Derivation` disables deletion; that pair drives “keep original vs add variant” behavior in projection rounds.

## `sources/input/librime/src/rime/algo/dynamics.h`
- **Purpose:** Provides inline scoring dynamics formulas.
- **Important symbols/configuration:** `formula_d(d,t,da,ta)` and `formula_p(s,u,t,d)`.
- **Dependencies:** `<cmath>` (`exp`, `pow`).
- **Integration role:** Lightweight math utility header likely used by ranking/adaptation components.
- **Risks:** Magic constants are undocumented in-code; numeric behavior can be sensitive to extreme inputs.
- **Study notes:** `formula_p` branches on `d < 20`, suggesting two response regimes (small vs large distance/deviation).

## `sources/input/librime/src/rime/algo/encoder.cc`
- **Purpose:** Implements phrase encoding engines: rule-based table encoding and script/syllable-concatenation encoding.
- **Important symbols/configuration:** `kEncoderDfsLimit=32`, `kMaxPhraseLength=32`; `TableEncoder::LoadSettings` (`encoder/rules`, `encoder/exclude_patterns`, `encoder/tail_anchor`), `ParseFormula`, `Encode`, `CalculateCodeIndex`, DFS encoders.
- **Dependencies:** UTF-8 helpers, Boost regex/string, config API, `strings::split/join`, `PhraseCollector`.
- **Integration role:** Builds dictionary entries from phrase->code composition via `TranslateWord` + `CreateEntry`; central to phrase code generation.
- **Risks:** DFS is combinatorial; hard limit may truncate valid outputs. Regex configs can over-filter. `utf8::unchecked` assumes valid input. Formula index encoding (`A..Z`, `a..z` with negative mapping) is non-obvious and error-prone.
- **Study notes:** Table encoder picks first matching length rule that yields non-empty result; script encoder explores variable-length word segmentation from longest slice down.

## `sources/input/librime/src/rime/algo/encoder.h`
- **Purpose:** Declares encoder abstractions and rule structures.
- **Important symbols/configuration:** `RawCode`, `PhraseCollector` interface, base `Encoder`, `CodeCoords`, `TableEncodingRule`, `TableEncoder`, `ScriptEncoder`.
- **Dependencies:** Boost regex, Rime API headers.
- **Integration role:** Stable interface for pluggable code translation and entry collection.
- **Risks:** Collector pointer is non-owning; caller must guarantee lifetime/thread-safety.
- **Study notes:** `TableEncoder` maintains precompiled rules and exclusion regex list; `loaded()` indicates readiness.

## `sources/input/librime/src/rime/algo/fs.h`
- **Purpose:** Small chrono compatibility utility to convert arbitrary clock time points to `time_t`.
- **Important symbols/configuration:** template `filesystem::to_time_t(TP tp)`.
- **Dependencies:** `<chrono>`.
- **Integration role:** Bridges filesystem/chrono timestamps to legacy APIs expecting `time_t`.
- **Risks:** Conversion assumes clock drift between `TP::clock` and `system_clock` is acceptable at conversion moment.
- **Study notes:** Uses `tp - TP::clock::now() + system_clock::now()` technique for cross-clock translation.

## `sources/input/librime/src/rime/algo/spelling.cc`
- **Purpose:** Implements property composition/merge rules for competing spelling candidates.
- **Important symbols/configuration:** `SpellingProperties::Compose`, `SpellingProperties::Update`.
- **Dependencies:** local `spelling.h`.
- **Integration role:** Core conflict-resolution logic used when algebra operations generate overlapping spellings.
- **Risks:** `Update()` uses boolean conjunction for same-type correction flag (`is_correction && other.is_correction`), which may clear correction status unexpectedly if mixed sources.
- **Study notes:** `Compose` accumulates penalties/tips; `Update` prefers better type and higher credibility, then clears `tips` due to provenance ambiguity.

## `sources/input/librime/src/rime/algo/spelling.h`
- **Purpose:** Defines spelling representation and quality metadata.
- **Important symbols/configuration:** `SpellingType` enum ordering, `SpellingProperties`, `Spelling` struct with `==`/`<` by `str`.
- **Dependencies:** `rime/common.h`.
- **Integration role:** Shared primitive across calculus, algebra, and syllabification layers.
- **Risks:** Many algorithms rely on enum ordering semantics (`lower` often treated as better); reordering would break ranking/pruning logic.
- **Study notes:** `end_pos` exists in properties and is populated during graph/edge construction stages.

## `sources/input/librime/src/rime/algo/strings.cc`
- **Purpose:** Implements delimiter-based split helpers with configurable token retention.
- **Important symbols/configuration:** `split(str, delim, SplitBehavior)` and overload with default keep-token behavior.
- **Dependencies:** `strings.h`.
- **Integration role:** Utility used in encoding and other text-processing paths.
- **Risks:** Delimiter argument is treated as a character set (`find_first_of/not_of`), not full substring tokenization.
- **Study notes:** `SkipToken` collapses runs of delimiters; `KeepToken` preserves empty segments.

## `sources/input/librime/src/rime/algo/strings.h`
- **Purpose:** Declares split/join string utilities.
- **Important symbols/configuration:** `SplitBehavior`, split overloads, templated `join` for iterators/containers/initializer_list.
- **Dependencies:** `rime/common.h`, `<initializer_list>`.
- **Integration role:** Generic utility surface for concise string assembly/disassembly.
- **Risks:** `join` assumes element type can append to `string` directly.
- **Study notes:** Container overload forwards to iterator overload, keeping implementation minimal.

## `sources/input/librime/src/rime/algo/syllabifier.cc`
- **Purpose:** Builds and prunes a syllable graph from user input using prism spelling matches, optional correction, and optional completion.
- **Important symbols/configuration:** `BuildSyllableGraph`, penalties (`kCompletionPenalty`, correction credibility), `CheckOverlappedSpellings`, `Transpose`, correction hook `EnableCorrection`.
- **Dependencies:** `Prism`, `Corrector`, Boost reverse adaptor, `Spelling` model, STL priority queue/map/set.
- **Integration role:** Front-end segmentation engine feeding later decoding/ranking by producing vertices, edges, and syllable indices.
- **Risks:** Complex pruning logic is sensitive to `SpellingType` ordering. Graph must be initialized/managed carefully by caller. Pointer indices built in `Transpose` depend on edge object lifetime.
- **Study notes:** Uses best-first vertex expansion by `(position, spelling_type)`, marks ambiguity joints, and can append completion edges when input is partially unmatched.

## `sources/input/librime/src/rime/algo/syllabifier.h`
- **Purpose:** Declares syllable graph data model and syllabifier interface.
- **Important symbols/configuration:** `EdgeProperties` (adds `ambiguous_source_positions`), `SyllableGraph` maps, constructor flags (`delimiters`, `enable_completion`, `strict_spelling`).
- **Dependencies:** `rime/common.h`, `rime_api.h`, local `spelling.h`.
- **Integration role:** Structural contract for graph-building and later lookup/indexing steps.
- **Risks:** `indices` stores raw pointers to edge properties; external mutation/cleanup order matters.
- **Study notes:** `strict_spelling` specifically impacts single-token full-input handling in graph build path.

## `sources/input/librime/src/rime/algo/utilities.cc`
- **Purpose:** Implements version-string comparison and file CRC32 calculation.
- **Important symbols/configuration:** `CompareVersionString`, `ChecksumComputer::ProcessFile`, `ChecksumComputer::Checksum`.
- **Dependencies:** Boost CRC, file streams, `std::array`.
- **Integration role:** General-purpose support for version gating and artifact integrity checks.
- **Risks:** `CompareVersionString` assumes numeric dot-separated segments and does no validation for non-digit input.
- **Study notes:** CRC processing is chunked (`64 KB`) and tolerant of unreadable files (no throw, silent return).

## `sources/input/librime/src/rime/algo/utilities.h`
- **Purpose:** Declares utility API and inline one-shot checksum helper.
- **Important symbols/configuration:** `ChecksumComputer` with optional `initial_remainder`, inline `Checksum(path)`.
- **Dependencies:** `boost/crc.hpp`, `rime/common.h`.
- **Integration role:** Exposes reusable lightweight helpers to other modules.
- **Risks:** Caller may misinterpret checksum stability if initial remainder differs across call sites.
- **Study notes:** `Checksum(path)` is convenience wrapper around stateful `ChecksumComputer`.

