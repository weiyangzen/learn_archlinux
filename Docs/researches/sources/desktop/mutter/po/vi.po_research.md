# Research: sources/desktop/mutter/po/vi.po

Source group: `group-011616-6422e516d4bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/po/ug.po`
- **Purpose:** Uyghur (`ug`) gettext catalog for Mutter UI/CLI strings (window management actions, GSettings descriptions, Wayland/Xwayland options, MDK UI, runtime diagnostics).
- **Important symbols/config:** Standard PO header fields plus `X-DamnedLies-Scope: partial`; many `c-format` entries; contextual entries via `msgctxt`; very large obsolete block (`#~`) retained.
- **Dependencies:** Generated/consumed by gettext toolchain; tied to source msgids from `data/*.xml`, `*.gschema.xml.in`, `mdk/*.ui`, and `src/*`.
- **Integration role:** Provides localized strings shown in GNOME Shell/Mutter keyboard shortcut labels, settings descriptions, command-line help, and error reporting.
- **Risks:** Marked partial scope; potential drift due many obsolete entries; format-string safety required (`%s`, `%d`, positional formats); long technical strings (experimental features, Xwayland security text) are high-risk for semantic mistranslation.
- **Study notes:** Validate with `msgfmt --check`; compare coverage against current POT; review untranslated/fuzzy-equivalent areas and prune stale `#~` entries if project policy prefers lean catalogs.

### `sources/desktop/mutter/po/uk.po`
- **Purpose:** Ukrainian (`uk`) translation catalog, appears actively maintained and close to current template.
- **Important symbols/config:** Header includes explicit Ukrainian `Plural-Forms`; includes newer Wayland/Xwayland keys (e.g., Xwayland scaling-factor strings), `c-format`, and `msgctxt` usage.
- **Dependencies:** Same gettext pipeline and same upstream source domains (`data`, `mdk`, `src`).
- **Integration role:** Primary Ukrainian localization for end-user-visible Mutter actions, settings docs, and runtime/system messages.
- **Risks:** Minor textual quality risks only (stylistic consistency, occasional awkward phrasing/trailing spaces); format placeholders still require strict preservation.
- **Study notes:** Good candidate as a “reference quality” locale when diffing other translations for missing/new msgids.

### `sources/desktop/mutter/po/uz.po`
- **Purpose:** Uzbek (Latin) (`uz`) localization file for Mutter, but based on an older snapshot.
- **Important symbols/config:** Header shows 2025 POT/revision; `Last-Translator` empty; no explicit plural-forms header; includes older option strings (e.g., nested/X11 backend CLI era) and older source line mappings.
- **Dependencies:** gettext + Mutter source msgids; strongly coupled to template version.
- **Integration role:** Supplies Uzbek strings where available, but likely incomplete relative to newer Mutter templates.
- **Risks:** Template drift vs newer POT; at least some untranslated entries (`msgstr ""` for X11 display errors near end); terminology quality is uneven; may regress UX consistency.
- **Study notes:** Prioritize sync with latest POT, fill untranslated messages, run `msgfmt --check`, then linguistic QA pass for natural Uzbek phrasing.

### `sources/desktop/mutter/po/vi.po`
- **Purpose:** Vietnamese (`vi`) translation catalog for Mutter UI/settings/errors.
- **Important symbols/config:** 2025 template baseline; proper Vietnamese plural rule (`nplurals=1`); includes many obsolete (`#~`) historical entries; includes modern experimental-feature text block.
- **Dependencies:** gettext workflow and upstream msgids from `data`, `src`, and related schema/UI files.
- **Integration role:** End-user Vietnamese localization across shortcut labels, GSettings schema docs, and diagnostics.
- **Risks:** Incomplete translation present (empty `msgstr` for per-output luminance description); some probable wording/typo issues (e.g., “XwaylandW”, contradictory phrasing like “bị bật” for disabled); stale obsolete block increases maintenance noise.
- **Study notes:** Run automated PO checks, then targeted human QA on unfinished/awkward entries and high-impact technical strings (Wayland/Xwayland/security-related descriptions).

