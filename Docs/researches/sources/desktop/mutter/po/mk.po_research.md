# Research: sources/desktop/mutter/po/mk.po

Source group: `group-011602-25acd29acb9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/po/mk.po`

**Purpose**
- Macedonian (`mk`) gettext catalog for legacy Metacity-era strings now vendored in Mutter source tree.
- Localizes UI labels, keybinding descriptions, CLI help, diagnostics, and theme-parser/runtime errors.

**Important Symbols / Configuration**
- Header metadata: `Project-Id-Version: metacity.HEAD`, `Language: mk`, `Content-Type: UTF-8`.
- Plural rule: `nplurals=3; plural= n==1 || n%10==1 ? 0 : 1` (notably simplified; likely historical).
- Uses many `c-format` entries (`%s`, `%d`, `%g`, `%lu`, etc.) and accelerator markers (`_` in menu labels).
- Contains schema/help strings from `metacity.schemas.in.h` and many parser errors from `theme-parser.c`.

**Dependencies**
- GNU gettext toolchain (`msgfmt`, runtime `libintl`) and Mutter/Metacity message domain loading.
- Tight coupling to source msgids from `src/core/*`, `src/ui/*`, `src/tools/*`, schema/key XML headers.

**Integration Role**
- Built into locale catalogs consumed at runtime for Macedonian UI/log output.
- Affects accessibility/usability in window menus, keybinding docs, and user-visible error dialogs.

**Risks**
- Very old snapshot (2008 metadata) may be semantically stale vs current codepaths/features.
- Potential format-string drift risk if msgid changed upstream but translation kept old placeholders.
- Several strings read awkwardly/inconsistent, increasing user confusion in critical error paths.

**Study Notes**
- Prioritize validation with `msgfmt --check-format` and accelerator uniqueness checks.
- Compare against newer languages to spot obsolete/untranslated sections.
- Treat as legacy translation debt hotspot, especially for schema/keybinding documentation blocks.

---

## `sources/desktop/mutter/po/ml.po`

**Purpose**
- Malayalam (`ml`) translation catalog for Mutter (newer GNOME Shell-era strings plus retained Metacity/theme machinery messages).
- Covers navigation/system/windows keybinding labels, runtime errors, compositor/theme diagnostics.

**Important Symbols / Configuration**
- Header metadata: `Project-Id-Version: metacity.HEAD.ml`, `POT-Creation-Date: 2013-03-01`, `Language: ml`.
- Bug-report target in header points to GNOME Bugzilla (`product=mutter`).
- Plural rule: `nplurals=2; plural=(n != 1);`.
- Mix of translated, empty `msgstr`, and obsolete `#~` entries indicates partial coverage and migration history.
- Contains many `c-format` entries; includes accelerator labels and `%`-formatted workspace/menu strings.

**Dependencies**
- Same gettext/runtime localization pipeline as above.
- Bound to Mutter source msgids from `50-mutter-*.xml.in.h`, `org.gnome.mutter.gschema.xml.in.h`, core/ui C files.

**Integration Role**
- Provides Malayalam-facing UX for WM actions, dialogs, and configuration descriptions.
- Impacts keyboard shortcut discoverability and error comprehension for Malayalam users.

**Risks**
- Noticeable untranslated entries (`msgstr ""`) in functional UI paths (navigation/windows/system).
- Possible placeholder/format issues in some translated strings (e.g., unusual `%d%n` pattern should be audited).
- Mixed legacy Metacity remnants and newer Mutter strings can cause inconsistency in terminology.
- Language team metadata appears inconsistent (`Language-Team: American English`), signaling maintenance drift.

**Study Notes**
- Run strict PO QA (`msgfmt --check --check-format`) and lint for empty/fuzzy coverage.
- Audit accelerator markers (`_`) for collisions after translation.
- Triage by user impact: keybinding names, fatal/runtime dialog text, and settings schema descriptions first.

