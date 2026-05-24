# Research: sources/desktop/mutter/po/sl.po

Source group: `group-011612-0f179bd7f84c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/po/sk.po`
- **Purpose:** Slovak localization catalog for Mutter UI/CLI strings, keybinding labels, GSettings descriptions, diagnostics, and MDK (Mutter Development Kit) UI text.
- **Important symbols/configuration:**
  - Standard gettext structure: `msgid`/`msgstr`, plus `msgctxt`, `#, c-format`, translator comments, and obsolete entries prefixed with `#~`.
  - Header metadata shows active maintenance (`POT-Creation-Date: 2026-04-02`, `PO-Revision-Date: 2026-04-30`) and Slovak plural rule: `nplurals=3`.
  - Contains modern Mutter domains (`data/*.xml`, `org.gnome.mutter*.gschema.xml.in`, `src/*`, `mdk/*`), including Wayland/Xwayland security-related settings text.
- **Dependencies:** gettext tooling and Mutter source references; string correctness depends on matching placeholders/contexts from referenced C/XML/GSettings sources.
- **Integration role:** Built into locale packs so Mutter renders Slovak text across settings schemas, keybinding UI, runtime messages, and developer-kit dialogs.
- **Risks:**
  - Placeholder/context mismatch risk in `c-format` entries.
  - Semantic drift in long technical descriptions (experimental features, Xwayland security toggles) if upstream English changes.
  - Large `#~` obsolete block can hide legacy terminology and increase review noise.
- **Study notes:** Good representative of a current, high-coverage PO with both end-user and low-level compositor/X11/Wayland strings.

## `sources/desktop/mutter/po/sl.po`
- **Purpose:** Slovenian localization catalog for current Mutter strings across navigation/system/window actions, GSettings descriptions, MDK UI, and runtime diagnostics.
- **Important symbols/configuration:**
  - Gettext entries with `msgctxt`/`c-format`; metadata indicates recent sync (`POT-Creation-Date: 2026-02-27`, `PO-Revision-Date: 2026-02-27`).
  - Plural form is Slovenian-specific: `nplurals=4`.
  - Includes modern Mutter paths (`src/core/*`, `src/x11/*`, `data/org.gnome.mutter*.gschema.xml.in`, `mdk/*`) with line refs close to current code.
- **Dependencies:** gettext + Mutter build i18n pipeline; correctness depends on source line/key stability and placeholder fidelity.
- **Integration role:** Primary Slovenian locale resource for compositor behavior text, settings descriptions, and user-visible command/help strings.
- **Risks:**
  - Translation quality inconsistencies in some technical phrases can affect clarity.
  - Any upstream string churn in schemas/CLI help can quickly desync nuanced wording.
  - `c-format` entries remain sensitive to argument order/typing.
- **Study notes:** Appears actively maintained and largely aligned with modern Mutter feature surface (Wayland/Xwayland, MDK, monitor config).

## `sources/desktop/mutter/po/sq.po`
- **Purpose:** Albanian translation file from **legacy Metacity era**, not modern Mutter localization scope.
- **Important symbols/configuration:**
  - Header is old (`POT/PO dates 2008`, `Project-Id-Version: metacity HEAD`) and references old paths like `../src/metacity.schemas.in.h`.
  - Contains many `#, fuzzy` markers and legacy constructs (GConf keys, Metacity theme parser/viewer messages, old keybinding schema text).
  - Plural form: `nplurals=2`.
- **Dependencies:** gettext plus old Metacity message catalogs; tied to deprecated components (`metacity-dialog`, `metacity-theme-viewer`, GConf-era schemas).
- **Integration role:** Likely archival/back-compat data in this tree; not representative of current Mutter i18n model unless explicitly retained for migration/history.
- **Risks:**
  - High staleness risk: outdated terminology, obsolete config systems (GConf), and potential mismatch with current codebase expectations.
  - `fuzzy` entries indicate uncertain translations.
  - If accidentally packaged as current localization, users may see incorrect or obsolete UI text.
- **Study notes:** Useful for historical evolution analysis (Metacity → Mutter), but should be treated separately from current production locale quality metrics.

