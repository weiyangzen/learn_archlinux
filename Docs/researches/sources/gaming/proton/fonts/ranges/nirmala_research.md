# Research: sources/gaming/proton/fonts/ranges/nirmala

Source group: `group-017939-3aa0fe082460`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/gaming/proton/fonts/ranges/arial](/home/sansha/Github/learn_archlinux/sources/gaming/proton/fonts/ranges/arial)
- **Purpose:** Declarative Unicode coverage list for an `arial` font profile, likely used by Proton font fallback/subsetting logic.
- **Important symbols/config:** Includes Basic Latin and Latin-1 style coverage (`0020-007E`, `00A0-...`), broad Greek/Cyrillic, Armenian, Hebrew, Arabic (including presentation-form segments), phonetic/extensions, math/operators, box drawing, geometric shapes, and legacy symbols (e.g., card suits, music notes).
- **Dependencies:** Relies on a parser/consumer that interprets `XXXX` and `XXXX-YYYY` lines as Unicode code point sets; correctness depends on strict hex-range parsing.
- **Integration role:** Serves as a medium-broad multilingual + symbols baseline without CJK; likely one of several fallback range profiles chosen per font family.
- **Risks:** No explicit CJK/emoji blocks, so missing glyph fallback is likely for East Asian/modern emoji-heavy content; sparse single-point entries make accidental omission/regression easy during manual edits.
- **Study notes:** Strong overlap with `micross`; notable density in Hebrew/Arabic plus compatibility/presentation forms suggests legacy app compatibility priorities.

### [sources/gaming/proton/fonts/ranges/micross](/home/sansha/Github/learn_archlinux/sources/gaming/proton/fonts/ranges/micross)
- **Purpose:** Unicode coverage manifest for `micross` profile (name suggests a Microsoft-compatible sans/fallback profile).
- **Important symbols/config:** Similar core to `arial` but adds/extends blocks such as Thai (`0E01-0E5B`), Georgian (`10A0-10FF`, `2D00-2D2D`), Cyrillic Extended (`A640-A69F`), wider superscripts/subscripts (`2074-208E`, `2090-209C`), and sentinel/control-related points (`FEFF`, `FFFD`).
- **Dependencies:** Same range-file grammar dependency; additionally sensitive to whether consumer preserves special code points like BOM/replacement char.
- **Integration role:** Appears to be a broader compatibility profile than `arial` for legacy UI/text rendering edge cases in games/apps.
- **Risks:** Inclusion of `FEFF`/`FFFD` can mask upstream text/data issues in rendering tests; still no CJK coverage, so fallback chain quality remains critical.
- **Study notes:** Compared with `arial`, this profile is more utility-heavy (formatting/control-adjacent chars and extra script coverage), indicating a “robust fallback” intent.

### [sources/gaming/proton/fonts/ranges/nirmala](/home/sansha/Github/learn_archlinux/sources/gaming/proton/fonts/ranges/nirmala)
- **Purpose:** Large Indic-focused Unicode range manifest for a `nirmala` profile, likely targeting South Asian script rendering.
- **Important symbols/config:** Extensive coverage across Indic blocks (Bengali, Gurmukhi, Gujarati, Oriya, Tamil, Telugu, Kannada, Malayalam, Sinhala, plus later Indic extensions), combining marks/vedic signs, digits, punctuation, and key currency/sign symbols (`20A8`, `20B9`, `20AC`).
- **Dependencies:** Depends on shaping-capable text stack in addition to glyph presence, since many listed scripts require complex shaping/mark handling beyond simple codepoint coverage.
- **Integration role:** Specialized fallback/source for multilingual Indic text where generic Latin-centric profiles are insufficient.
- **Risks:** Range presence alone does not guarantee readable output if shaping engines/features are missing; many script-specific edge cases (ligatures, combining behavior) need runtime validation.
- **Study notes:** This file is structurally different from `arial`/`micross` (far denser script blocks, fewer general symbols), indicating intentional separation between “general UI fallback” and “complex-script coverage.”

