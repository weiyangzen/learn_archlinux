## `sources/gaming/wine/po/nl.po` (chunk `00002/00003`)

**Purpose**
- Dutch (`nl`) gettext catalog for Wine UI/runtime strings, mapping English `msgid` to Dutch `msgstr`.
- This chunk is a mid-file slice dominated by resource/UI text for many Wine DLLs/programs (`shell32`, `shdoclc`, `tzres`, `cmd`, `regedit`, `taskmgr`, etc.).

**Important symbols / configuration patterns**
- `#:` source references tie each message to concrete `.rc`/`.mc` files and line numbers (traceability for translators).
- `msgctxt` disambiguates short/shared tokens (for example units like `dpi`, time-unit labels, display-name contexts).
- `msgid`/`msgstr` pairs define the effective localization.
- `#, fuzzy` markers appear on multiple entries, indicating machine/heuristic carry-over needing translator review.
- Format placeholders are heavily used (`%s`, `%1`, `%1!u!`, `%1!x!`, `\n`, `\t`), requiring strict placeholder fidelity.
- Large blocks include command help text (notably `cmd`, `reg`, `start`) and timezone display names/descriptions (`tzres`).

**Dependencies**
- Consumed by Wine’s i18n/gettext pipeline and runtime resource loading for Dutch locale.
- Indirectly depends on stability of upstream resource IDs/strings in referenced `.rc/.mc` producers.

**Integration role**
- User-facing localization layer across core shell UX, dialogs, networking/security warnings, CLI help, registry tools, task management, and timezone labels.
- Acts as a cross-module compatibility surface: one catalog supports many components, so regressions here propagate broadly.

**Risks observed in this chunk**
- Multiple untranslated `msgstr ""` entries still present (functional fallback to English, but incomplete NL UX).
- Several `fuzzy` entries likely outdated/semantically drifted.
- High placeholder density creates risk of runtime formatting bugs if tokens diverge.
- Extremely long instructional strings increase risk of punctuation/newline mismatch and UI truncation.
- Terminology consistency risk across modules (same concept translated differently in separate sections).

**Study notes**
- Prioritize QA on `fuzzy` and empty `msgstr` entries first; they are highest-value cleanup targets.
- Validate placeholder parity (`msgid` vs `msgstr`) and escape sequences systematically.
- Because this is chunk `2/3`, final conclusions about catalog completeness/plural rules need chunk `1` (headers/plurals) and chunk `3` review.
