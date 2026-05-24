# Research: sources/desktop/gtk/po/uk.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gtk/po/uk.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gtk/po/uk.po/chunk-99c11a7e93f2-00001-of-00002_research.md` |
| 2 | 262144-272140 | `Docs/researches/chunks/sources/desktop/gtk/po/uk.po/chunk-99c11a7e93f2-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-99c11a7e93f2-00001-of-00002`

## `sources/desktop/gtk/po/uk.po` (CHUNK `chunk-99c11a7e93f2-00001-of-00002`)

**Purpose**
- Ukrainian gettext catalog for GTK stack UI/diagnostic strings (`gdk`, `gsk`, `gtk`, print backends, inspector, CLI tools).
- Maps English `msgid` to Ukrainian `msgstr` for runtime UI, dialogs, errors, accessibility labels, and developer tools.

**Important symbols / configuration**
- PO header metadata defines catalog identity and lifecycle:
  - `Project-Id-Version: gtk+`
  - `POT-Creation-Date: 2026-02-18`
  - `PO-Revision-Date: 2026-02-19`
  - `Language: uk`
  - `Plural-Forms: nplurals=4; ...` (critical for Ukrainian plural inflection).
- Core gettext constructs heavily used:
  - `msgctxt` (disambiguation, e.g., keyboard/accessibility/print contexts)
  - `msgid_plural` + `msgstr[0..3]` (Ukrainian plural set)
  - `#, c-format` (format-string placeholders must stay compatible)
  - Source references `#: path:line` connect each string back to code origin.
- Translator instructions are embedded in comments and affect correctness (accelerators, keyboard label normalization, date/number formatting tokens).

**Dependencies**
- Depends on gettext toolchain semantics (`msgid/msgstr`, plural rules, format checks).
- Depends on upstream GTK source string extraction from many modules (`gdk/*`, `gtk/*`, `tools/*`).
- Depends on locale/runtime i18n loading (inferred: standard gettext-based GTK localization flow).

**Integration role**
- Serves as a central Ukrainian language layer across desktop UX:
  - File chooser, printing, media controls, inspector, accessibility roles/actions, OpenGL/Vulkan diagnostics, CLI tool help/errors.
- Ensures consistent terminology across GUI and command-line surfaces in one catalog.

**Risks**
- Placeholder/format drift risk (`%s`, `%d`, `%u`, `%p`, positional placeholders like `%2$d`) can break messages if mistranslated.
- Accelerator marker risk (`_`) can collide or disappear, affecting keyboard navigation.
- Terminology consistency risk across large domains (graphics, printing, accessibility, tooling).
- Chunk contains many retained legacy/obsolete (`#~`) entries near the end; these can cause maintenance noise and confusion during merges.
- Some labels intentionally remain untranslated (key names/identifiers); accidental localization could break expected key-display behavior.

**Study notes**
- This chunk is the file start + large midsection (partial view of full PO).
- Coverage is broad and technically dense; prioritize reviewing:
  - pluralized entries,
  - `c-format` entries,
  - context-sensitive labels (`msgctxt`),
  - keyboard/accelerator strings,
  - translator-comment-constrained entries.
- Good candidate for automated linting with `msgfmt --check-format` and focused QA on plural/context hotspots.

### Chunk 2: `chunk-99c11a7e93f2-00002-of-00002`

### CHUNK Notes: `sources/desktop/gtk/po/uk.po` (bytes 262144–272140)

**Purpose**
- Ukrainian gettext catalog content for GTK UI strings, specifically a tail section dominated by **obsolete entries** (`#~`) for script names, graphics/runtime errors, status labels, color names, and a config-related diagnostic.

**Important symbols / configuration**
- `msgid` / `msgstr`: source string to Ukrainian translation mapping.
- `msgctxt "Script"` and `msgctxt "Color name"`: disambiguation contexts for identical/ambiguous source terms.
- `#~` prefix: marks deprecated/removed translations kept for reference by gettext tooling.
- Format placeholders in messages like `Can't parse “%s”: %s\n` must preserve `%s` order/count and newline behavior.
- Mnemonic markers in strings like `C_redits`, `_License` use underscore-based accelerator semantics.
- Mentions runtime/config terms: `OpenGL`, `EGL`, `RGBA`, and `GTK_TEST_TOUCHSCREEN` (hardcoded-setting diagnostic text).

**Dependencies**
- GNU gettext PO workflow (`xgettext/msgmerge/msgfmt`) and GTK i18n loading at runtime.
- Upstream GTK message templates (`.pot`) determine which entries are active vs obsolete.

**Integration role**
- Provides localized text for Ukrainian desktop GTK environments; this chunk appears to be mostly historical fallback/reference entries rather than currently shipped active strings due to `#~`.

**Risks**
- Obsolete entries can hide drift from current upstream terminology if later reintroduced.
- Placeholder/mnemonic corruption risk during edits (`%s`, `_`) can cause runtime formatting/UI shortcut issues.
- Terminology consistency risk (script/transliteration/capitalization variants) across locale files.

**Study notes**
- Treat this chunk as a **partial, archival-heavy segment** of one PO file, not a full active translation surface.
- If reactivating any entry, remove `#~` and validate with `msgfmt -c` plus UI mnemonic collision checks.
