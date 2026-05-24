# Research: sources/desktop/gnome-control-center/po/ga.po

Source group: `group-010167-8d08cc1556a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-control-center/po/ga.po`

**Purpose**
- Irish (`ga`) localization catalog for GNOME Control Center UI strings.
- Maps English `msgid` strings to Irish `msgstr` across many panels (Background, Network, Power, Users, Privacy, etc.).
- Acts as translator-maintained content, not executable logic.

**Important symbols / configuration**
- PO header metadata defines locale behavior and revision context:
  - `Language: ga`
  - `Plural-Forms: nplurals=5; plural=n==1 ? 0 : n==2 ? 1 : n<7 ? 2 : n<11 ? 3 : 4;`
  - `POT-Creation-Date` / `PO-Revision-Date` both in 2015.
- Uses `msgctxt` for disambiguation (for example style/context-specific labels).
- Includes accelerator markers (`_Cancel`, `_Apply`) and format placeholders (`%s`, `%d`, `%i`), plus inline markup (`<a href=...>`).

**Dependencies**
- GNU gettext toolchain (`msgfmt`, `xgettext`, runtime `libintl` lookup).
- Source references (`#: ../panels/...`) tie entries to GNOME Control Center C/UI files.
- Build step compiles `.po` to binary `.mo`, then runtime locale loading resolves strings.

**Integration role**
- Cross-cutting localization layer for nearly every Control Center module.
- Keeps UI terminology consistent across desktop panels and dialogs.
- Runtime fallback behavior: missing/untranslated/fuzzy entries usually display English originals.

**Risks**
- Age/staleness: revision date is 2015; many strings likely drifted from newer code/UI.
- Quality gaps visible in this file:
  - Multiple `#, fuzzy` entries.
  - Multiple empty `msgstr ""` untranslated entries.
- High breakage risk if translators alter placeholders/markup/accelerators incorrectly (`%s`, `%d`, `_`, XML links).
- Terminology inconsistency risk across very large multi-panel surface area.

**Study notes**
- Treat this file as a localization health signal for the whole GNOME settings UX.
- Next validation pass should include:
  - `msgfmt --check --check-format ga.po`
  - targeted review of `fuzzy` and empty translations
  - accelerator collision checks and placeholder parity checks.
- Prioritize high-frequency/system-critical panels first (Network, Users, Power, Privacy).

