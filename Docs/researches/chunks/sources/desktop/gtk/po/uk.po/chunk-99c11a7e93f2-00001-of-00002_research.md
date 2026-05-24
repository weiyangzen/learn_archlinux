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
