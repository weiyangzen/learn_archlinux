# Research: sources/desktop/plasma-desktop/po/de/docs/kfontview/index.docbook

Source group: `group-012011-932d55863d22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/de/docs/kfontview/index.docbook`

**Purpose**  
German DocBook user manual page for `kfontview` (KDE font viewer), covering supported font formats, preview modes, install flow, and relation to System Settings font management.

**Important symbols / configuration**  
- Doc type: KDE DocBook V4.5 variant via `dtd/kdedbx45.dtd`.  
- Entity toggles in internal subset: `%addindex "IGNORE"` and `%German "INCLUDE"`.  
- Root metadata: `<article id="kfontview" lang="&language;">`, release tagged as Plasma 5.12 (`2018-03-31`).  
- Heavy use of KDE entities/macros (`&kfontview;`, `&systemsettings;`, `&TrueType;`, `&UNIX;`, etc.), so external entity catalogs must resolve correctly.  
- Includes screenshot asset reference: `kfontview.png`.  
- Contains UI-label strings for preview modes and actions (`Standardvorschau`, `Alle Zeichen`, `Unicode-Block`, `Unicode-Skript`, `Installieren`, `Text ändern`).

**Dependencies**  
- KDE documentation toolchain/entity sets for DocBook expansion.  
- Linked help target: `help:/kcontrol/fontinst/index.html` (module cross-reference).  
- Local image asset availability (`kfontview.png`).  
- Upstream/source docs for translation parity (this is a localized `po/de` doc).

**Integration role**  
- Part of Plasma desktop German documentation bundle.  
- Feeds localized end-user help (likely KHelpCenter/docs packages) for font preview/installation workflows.  
- Bridges standalone `kfontview` usage with System Settings font-management module.

**Risks / maintenance concerns**  
- Content age risk: version metadata is Plasma 5.12 (2018), likely partially stale in newer Plasma releases.  
- Commented `FIXME still valid?` signals known uncertainty about legacy integration text.  
- Potential terminology/UI drift versus current application labels and behavior.  
- Cross-link risk: `help:/kcontrol/...` path may be legacy depending on current docs routing.  
- Translation drift risk if upstream English doc evolved and `de` file lagged.

**Study notes**  
- Diff against current upstream `kfontview` docs to identify stale sections.  
- Validate build/render with KDE DocBook tools to catch entity/link/image issues.  
- Verify all listed preview modes/buttons still match current UI strings.  
- Check whether restart requirement for new fonts is still universally true in modern desktop sessions.

