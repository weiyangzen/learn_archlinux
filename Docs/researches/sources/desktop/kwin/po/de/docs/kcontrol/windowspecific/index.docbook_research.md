# Research: sources/desktop/kwin/po/de/docs/kcontrol/windowspecific/index.docbook

Source group: `group-010990-9672cbc7f10c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/po/de/docs/kcontrol/windowspecific/index.docbook`

- **Purpose**: German DocBook manual page for KDE/KWin “Fensterregeln” (window-specific rules), explaining how users define per-window behavior overrides in KWin.
- **Important symbols/configuration**:
- Root DocBook structure: `<book id="windowspecific" ...>`, multi-chapter guide (`overview`, `kwin-rule-editor`, `window-matching0`, `window-attributes1`, `examples`, `application-workarounds`, `credits`).
- Core rule model documented here: **window matching criteria** + **window attributes** + **application mode/parameter**.
- Matching operators: `Unwichtig`, `Exakte Übereinstimmung`, `Übereinstimmung bei enthaltener Zeichenfolge`, `Regulärer Ausdruck` (Qt regex docs linked).
- Rule application semantics: list is evaluated top-to-bottom; if multiple matching rules set same attribute, first matching rule’s value wins.
- Attribute modes/parameters: `Ohne Auswirkung`, `Bei Initialisierung anwenden`, `Merken`, `Erzwingen`, `Jetzt anwenden`, `Temporär erzwingen`.
- Referenced UI actions and tools: `Fenstereigenschaften ermitteln`, `Neu/Ändern/Entfernen`, `Importieren/Exportieren`, reordering with `Nach oben/Nach unten`.
- **Dependencies**:
- KDE DocBook DTD/entity system (`kdedbx45.dtd`, entity refs like `&kwin;`, `&systemsettings;`, `&FDLNotice;`).
- Screenshot/image assets (`*.png` files such as `kwin-rule-editor.png`, `pager-4-desktops.png`).
- External URLs: KDE UserBase source page, Qt regex docs, KDE bugzilla example.
- **Integration role**:
- Serves as localized end-user documentation under KWin German `po/de` docs; likely consumed by KDE help/documentation build and surfaced in System Settings help for window rules.
- Encodes domain behavior expectations for KWin rule editor UX and can guide QA/support for rule precedence and matching behavior.
- **Risks / maintenance concerns**:
- Dated metadata (`2016-06-23`, releaseinfo `Plasma 5.8`) suggests potential drift from current Plasma/KWin behavior.
- Mentions legacy commands/components (e.g., `kcmshell5`) that may age out.
- Several textual inconsistencies/typos in German phrasing may reduce clarity (not runtime-breaking, but doc quality risk).
- Heavy screenshot dependence: missing/renamed assets would degrade usability.
- **Study notes**:
- Key conceptual anchor is the 3-part rule system: **match window**, **set attributes**, **choose enforcement mode**.
- Most practical complexity is in precedence: order-sensitive evaluation and special handling of child windows via stricter earlier rules.
- Examples section is extensive and operationally important; it doubles as workaround documentation for app-specific issues (Kopete, Thunderbird, KNotes, Emacs/gVim).

