## File: `sources/base-system/glibc/localedata/cmn_TW.UTF-8.in` (chunk `00002/00010`)

**Purpose**
- This chunk is a large collation mapping table segment for the `cmn_TW.UTF-8` locale.
- Each row maps a character to a Unicode code point token and a numeric collation weight (the trailing `# ...` value).

**Important Symbols / Configuration in This Chunk**
- Row pattern is consistently: `CHAR ; <UXXXXXXXX> # NUMERIC_WEIGHT`.
- Characters include BMP and supplementary-plane Han (`<U0002....>`), plus compatibility/variant forms.
- Repeated weights appear for multiple characters, suggesting intentional collation equivalence/grouping.
- Weight prefixes (for example many `251...`, `252...`, etc.) indicate structured ordering tiers, not random IDs.

**Dependencies**
- Depends on glibc locale source syntax consumed by `localedef`.
- Depends on UTF-8/Unicode code point conventions (`<U...>` tokens).
- Operationally tied to LC_COLLATE behavior of the built locale.

**Integration Role**
- Feeds locale-aware collation used by libc functions like `strcoll`/`strxfrm` and tools relying on locale sorting.
- In this locale, it defines how Chinese characters (including many variants) are ordered under `cmn_TW.UTF-8`.

**Risks / Maintenance Concerns**
- High regression risk from manual edits: one changed weight can reorder many characters unexpectedly.
- Variant and compatibility characters sharing/competing weights can cause subtle sort surprises.
- Very large table size increases review difficulty and merge-conflict probability.
- If Unicode coverage policy changes elsewhere, this static mapping can drift from expectations.

**Study Notes**
- This is clearly a mid-table slice; section boundaries and collation directives are outside this chunk.
- For deeper analysis, inspect surrounding bytes for the enclosing `LC_COLLATE`/ordering block start and any comments defining weight semantics.
- Treat edits as data-pipeline changes: prefer regenerated authoritative tables over hand patching individual lines.
