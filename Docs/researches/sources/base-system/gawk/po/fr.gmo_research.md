# Research: sources/base-system/gawk/po/fr.gmo

Source group: `group-002148-b9fa8b666065`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/gawk/po/fi.po`

- **Purpose**: Finnish gettext catalog for gawk diagnostics/help text (`msgid` → `msgstr`), used to localize runtime messages.
- **Important symbols/configuration**:
  - PO header fields: `Project-Id-Version: gawk 4.1.62`, `POT-Creation-Date: 2026-01-18`, `PO-Revision-Date: 2017-08-19`, `Language: fi`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Many entries marked `#, fuzzy`; some entries have empty `msgstr` (untranslated).
  - Strong use of `c-format` strings with placeholders (`%s`, `%d`, `%.*s`) tied to C callsites.
- **Dependencies**:
  - GNU gettext toolchain (`msgmerge`, `msgfmt`) and gawk source msgids from many modules (`awkgram.y`, `builtin.c`, `io.c`, `debug.c`, etc.).
  - Runtime locale loading through libc/gettext.
- **Integration role**:
  - Source-of-truth translation file for Finnish in `po/`; typically compiled into `.gmo/.mo` for installation.
  - Covers parser, runtime, I/O, debugger, extension, and CLI help messages.
- **Risks**:
  - Header/version drift suggests this catalog is older than current template (2017 revision vs 2026 POT date).
  - `fuzzy` and empty translations can cause mixed-language UX and incomplete localization.
  - Placeholder correctness is critical; any mismatch can break formatted output at runtime.
- **Study notes**:
  - Prioritize a `msgmerge` refresh and review of all `fuzzy`/empty entries.
  - Run `msgfmt --check --statistics fi.po` to validate format specifiers and measure completion.

### `sources/base-system/gawk/po/fr.gmo`

- **Purpose**: Compiled GNU MO/GMO binary message catalog for French localization (runtime-consumable form of PO data).
- **Important symbols/configuration**:
  - Binary gettext structure (not hand-editable); dump shows embedded metadata and full message tables.
  - Embedded header text indicates newer translation state: `Project-Id-Version: gawk 5.3.66`, `PO-Revision-Date: 2026-02-12`, `Language: fr`, plural rule `nplurals=2; plural=(n > 1);`.
  - Contains both original English msgids and French msgstrs as expected for MO catalogs.
- **Dependencies**:
  - Produced by gettext compilation (`msgfmt`) from a French PO file.
  - Consumed by gawk via gettext at runtime when French locale is active.
- **Integration role**:
  - Deployable localization artifact used directly by executable, unlike PO source files.
  - Provides translated CLI/help/errors/debugger strings without requiring source-time parsing.
- **Risks**:
  - Binary file is hard to review in code diffs and prone to merge noise.
  - If out of sync with PO/template, runtime strings can lag source behavior.
  - Corruption or wrong encoding in compiled catalog can break localization loading.
- **Study notes**:
  - For audit/edit workflows, convert with `msgunfmt` back to PO for readable diff.
  - Prefer reviewing corresponding `fr.po` in source control; regenerate `.gmo` deterministically in build/release steps.

