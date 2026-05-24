# Research: sources/desktop/gtk/gtk/emoji/en.data

Source group: `group-010584-ac660432f49d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/gtk/emoji/en.data`

- **Purpose:** Binary lookup dataset for English emoji metadata used by GTK’s emoji picker/search (emoji names plus search keywords/synonyms).
- **Important symbols/configuration:** Content is NUL-delimited strings with many non-printable bytes and numeric blocks, indicating a compact indexed format (likely string table + offset/index tables). Entries include canonical labels like `grinning face`, `face with tears of joy`, `flag: United States`, etc., plus keyword aliases.
- **Dependencies:** Tightly coupled to GTK emoji search/parsing code and to the generator pipeline that builds localized `*.data` files (likely from Unicode/CLDR-style annotation sources).
- **Integration role:** Runtime data asset, not executable logic. It enables fast keyword-to-emoji matching in the English locale, including aliases/slang terms and variant forms (gendered/person variants, flags, symbols).
- **Risks:** Manual editing is high-risk because binary structure is fragile; wrong byte lengths/offsets will corrupt lookup. Encoding/normalization issues (apostrophes, accented text, symbols) can silently break search. Dataset quality also depends on keyword curation (possible slang noise or bias).
- **Study notes:** Treat as generated artifact. For maintenance, trace the upstream generator/script and source annotations instead of patching this file directly. Reverse-engineering steps: inspect with `strings`/`hexdump`, compare against sibling locale files, and locate the loader/parser in GTK to confirm exact record layout.

