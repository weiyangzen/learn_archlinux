# Research: sources/desktop/gtk/po/po2tbl.sed.in

Source group: `group-010691-dc9e1e65bff7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/pl.po`

- **Purpose**: Polish localization catalog for GTK/GDK/GSK tooling and UI/runtime messages. It maps English `msgid` strings to Polish `msgstr`, including plural forms and context-specific variants.
- **Important symbols/configuration**:
  - PO header fields: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Last-Translator`, `Language`, `Plural-Forms`.
  - Polish plural rule: `nplurals=3` with the standard Polish ternary expression.
  - Extensive use of `msgctxt` (e.g., `"keyboard label"`, `"accessibility"`, `"printer option"`) to disambiguate identical source strings.
  - Many `c-format` entries and pluralized `msgid/msgid_plural` blocks requiring placeholder/index preservation.
- **Dependencies**:
  - Generated/consumed by gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) in GTK build/release flow.
  - Tied to source references across GTK subsystems (`gdk/*`, `gtk/*`, `gsk/*`, `tools/*`, print backends, inspector).
  - Runtime dependency on correct locale loading and domain binding in GTK stack.
- **Integration role**:
  - Provides localized runtime errors, dialog labels, accessibility role/action names, keyboard labels, print UI text, and command-line tool help.
  - Acts as a cross-cutting UX layer: desktop UI, platform backends (X11/Wayland/Win32/macOS/Android), and developer tools all resolve through this catalog.
- **Risks**:
  - Placeholder/order mismatches in `c-format` entries can cause runtime formatting bugs.
  - Plural-index mistakes can produce grammatically wrong output or msgfmt validation issues.
  - Context collisions: changing/removing `msgctxt` can break correct disambiguation.
  - Locale-sensitive special strings (`calendar:*`, `%d` vs `%Id`, time/date formats) are fragile and can regress behavior if edited casually.
  - Typography consistency risk (non-breaking spaces, ellipsis, punctuation style) across thousands of entries.
- **Study notes**:
  - Validate with `msgfmt --check-format` and plural/context checks after edits.
  - Prioritize review of high-impact clusters: file chooser, printing, accessibility, and backend error paths.
  - Keep an eye on deprecated GTK sections still present for compatibility coverage.

## FILE: `sources/desktop/gtk/po/po2tbl.sed.in`

- **Purpose**: Sed script template that converts Uniforum-style `.po` input into a C lookup table for `catgets`-style message retrieval.
- **Important symbols/configuration**:
  - Template header insertion on first line includes `config.h`, `libgettext.h`, and emits:
    - `const struct _msg_ent _msg_tbl[] = { ... }`
    - trailing `int _msg_tbl_length = ...;`
  - Core parser targets `^msgid` entries, collects continuation lines, escapes line joins, and emits C struct rows.
  - Uses sed hold/pattern space and a manual decimal increment routine (Bruno Haible note) to number message IDs.
  - `@PACKAGE NAME@` substitution indicates autotools/configure-time templating.
- **Dependencies**:
  - POSIX-ish `sed` behavior, but script includes workarounds for buggy sed implementations.
  - `libgettext.h` and `_msg_ent` definition must match generated table shape.
  - Build system must preprocess `.in` template and feed valid PO-like input.
- **Integration role**:
  - Legacy build bridge from translation sources to C-compiled lookup data.
  - Helps environments or code paths expecting static message tables rather than runtime `.mo` lookup.
- **Risks**:
  - Sed parsing is brittle if PO formatting deviates from expected structure.
  - Escaping/continuation handling can misbehave on unusual quoting or malformed input.
  - Portability variance across sed versions can cause subtle generation failures.
  - Counter logic is clever but hard to maintain; easy to break during refactor.
- **Study notes**:
  - Treat as legacy pipeline code: add tests with representative multiline/msgid edge cases before changing.
  - If modernization is possible, compare behavior against gettext-native tooling to avoid silent translation-table drift.


