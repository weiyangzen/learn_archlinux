# Research: sources/input/fcitx5/src/modules/quickphrase/quickphrase.d/emoji-eac.mb

Source group: `group-022622-e0aa614f86e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/fcitx5/src/modules/quickphrase/quickphrase.d/emoji-eac.mb`

- **Purpose**: Large quickphrase dictionary mapping `:shortcode:` aliases to Unicode emoji for Fcitx5 quickphrase expansion.
- **Important symbols/config**:
  - Format is `trigger<space>replacement` per line.
  - Uses GitHub/Slack-style aliases (`:grinning:`, `:thumbsup:`), including many synonyms to one emoji (`:poop:`, `:shit:`, `:hankey:`).
  - Includes complex Unicode forms: ZWJ sequences, variation selectors, skin/gender variants, and flag sequences.
- **Dependencies**:
  - Fcitx5 quickphrase loader and matching logic.
  - UTF-8-safe file handling.
  - Client font/rendering stack for newer emoji code points.
- **Integration role**: Provides “emoji by mnemonic” input inside any Fcitx-enabled text field; acts as a data-only lexicon consumed by quickphrase module.
- **Risks**:
  - **Duplicate/alias collisions** are intentional but rely on deterministic lookup behavior.
  - **Unicode support drift**: newer emoji may render as tofu on older fonts/platforms.
  - **Maintenance burden**: very large static map can become outdated versus Unicode releases.
- **Study notes**:
  - Verify duplicate-resolution policy (first vs last match) in quickphrase loader.
  - Check whether trigger matching is exact-token or supports prefix completion.
  - Compare against upstream CLDR/emoji data for update cadence.

## `sources/input/fcitx5/src/modules/quickphrase/quickphrase.d/emoji.mb`

- **Purpose**: Compact emoticon/kaomoji quickphrase table for lightweight text-art insertion.
- **Important symbols/config**:
  - Simple key→value entries like `cry T_T`, `shrug ¯\\_(ツ)_/¯`.
  - Multiple values under same key (`smile`, `amazed`, `cry`) create variant outputs.
  - Contains escaped backslashes in text art (`¯\\_(ツ)_/¯`) to preserve literal output.
- **Dependencies**:
  - Same quickphrase parser/tokenization.
  - Unicode rendering for CJK/fullwidth characters and kaomoji glyphs.
- **Integration role**: Complements `emoji-eac.mb` with expressive ASCII/Unicode faces where full emoji may be undesired.
- **Risks**:
  - Duplicate keys may be ambiguous depending on quickphrase candidate ordering.
  - Mixed-width glyphs can look misaligned across fonts/apps.
- **Study notes**:
  - Confirm whether duplicate-key entries become candidate list items or override each other.
  - Validate escaping rules for backslash-heavy kaomoji in parser implementation.

## `sources/input/fcitx5/src/modules/quickphrase/quickphrase.d/latex.mb`

- **Purpose**: LaTeX-like command dictionary (`\alpha`, `\rightarrow`, etc.) mapped to Unicode math/symbol characters.
- **Important symbols/config**:
  - Extensive coverage: Greek letters, operators, arrows, set theory, logic, currency/fractions, card suits, music symbols.
  - Uses many aliases and repeated commands (`\Omega`, `\varsigma`, `\cdot`, etc.).
  - Includes “negated” forms as literal triggers (e.g., `\not\subset`).
- **Dependencies**:
  - Quickphrase support for backslash-prefixed triggers.
  - Unicode-capable editor/font for math symbol display.
- **Integration role**: Enables fast symbol entry for technical writing without external compose tools.
- **Risks**:
  - **Duplicate triggers** with different outputs can be order-sensitive.
  - Possible data issues/typos in static table (e.g., `\searrow` appears twice with different arrows).
  - Some mappings differ from strict LaTeX semantics, which may surprise users.
- **Study notes**:
  - Audit duplicates and malformed entries; document intended precedence.
  - Compare against a canonical symbol map (e.g., common LaTeX-to-Unicode tables) to flag divergences.
  - Test quickphrase behavior for triggers containing additional backslashes (`\not\...`).

