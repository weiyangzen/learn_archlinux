# Research: sources/desktop/kwin/po/pt/docs/kcontrol/windowbehaviour/index.docbook

Source group: `group-011115-afac5f8a3706`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/desktop/kwin/po/pt/docs/kcontrol/windowbehaviour/index.docbook](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/pt/docs/kcontrol/windowbehaviour/index.docbook)

- **Purpose**: Portuguese (`pt`) DocBook user documentation for KDE/KWin “Window Behavior” settings in System Settings (`kcontrol`), explaining focus policy, titlebar/window mouse actions, movement/snapping, and advanced behavior.
- **Important symbols/configuration**:
  - DocBook root/metadata: `<article id="windowbehaviour" ...>`, `<date>2015-07-14</date>`, `<releaseinfo>Plasma 5.3</releaseinfo>`.
  - Locale switch via entity include: `<!ENTITY % Portuguese "INCLUDE">`.
  - Section IDs used for anchors/navigation: `window-behavior`, `action-focus`, `titlebar-actions`, `window-actions`, `action-moving`, `action-advanced`.
  - Rich KDE entity usage (`&kde;`, `&kwin;`, `&Alt;`, etc.) and UI labels in `<guilabel>`; these are likely mapped to shared entity catalogs.
- **Dependencies**:
  - KDE DocBook DTD: `dtd/kdedbx45.dtd`.
  - KDE documentation build toolchain and shared entity definitions (for product/app/key names).
  - Upstream KWin behavior semantics (this file documents them; does not implement them).
- **Integration role**:
  - Acts as localized help content for the KWin Window Behavior control module.
  - IDs and section structure likely support help navigation/context links from KDE settings UI and generated handbook output.
- **Risks / quality concerns**:
  - **Version drift**: content is tied to Plasma 5.3 (2015); current UI/option names may differ.
  - **Known incompleteness**: multiple `FIXME` comments indicate missing option documentation.
  - **Terminology consistency**: small wording inconsistencies (e.g., focus-policy naming variants) can confuse translators/users.
  - **Behavior caveats documented**: some focus modes can break expected `Alt+Tab` behavior; this is user-impacting and should remain accurate.
- **Study notes**:
  - Treat this as a **reference/spec for historical UI behavior**, not authoritative for latest Plasma.
  - If updating, cross-check each `<guilabel>` against current KWin settings pages and resolve all `FIXME` gaps first.
  - Preserve section IDs to avoid breaking existing help anchors.

