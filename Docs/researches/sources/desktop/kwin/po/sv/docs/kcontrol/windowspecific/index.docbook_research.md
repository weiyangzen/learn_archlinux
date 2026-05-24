# Research: sources/desktop/kwin/po/sv/docs/kcontrol/windowspecific/index.docbook

Source group: `group-011186-74a94a1ef2ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/sv/docs/kcontrol/windowspecific/index.docbook`

### Purpose
- Swedish DocBook manual for KWin “Window Rules” (`Fönsterregler`) in KDE System Settings.
- Explains how users define per-window matching criteria and override window behavior (positioning, stacking, focus, visibility, appearance).
- Includes onboarding (“Snabbstart”), reference sections (matching, attributes, parameters), worked examples, and app-specific workarounds.

### Important symbols and configuration
- XML/DocBook framing:
  - `<!DOCTYPE book ... "dtd/kdedbx45.dtd">`
  - Entities: `% addindex "IGNORE"`, `% Swedish "INCLUDE"`.
  - `<book id="windowspecific" lang="&language;">`
- Metadata:
  - `<date>2016-06-23</date>`, `<releaseinfo>Plasma 5.8</releaseinfo>`.
  - Translator and credits present in `<authorgroup>` / `<othercredit>`.
- Core structural anchors used for intra-doc navigation:
  - `rule-evaluation`, `window-matching`, `window-attributes`, `parameters`, `attributes`, `examples`, `application-workarounds`.
- Core rule model documented:
  - Match operators: `Oviktig`, `Matcha exakt`, `Matcha delsträng`, `Reguljärt uttryck`.
  - Property application modes: `Påverka inte`, `Tillämpa från början`, `Kom ihåg`, `Tvinga`, `Tillämpa nu`, `Tvinga tillfälligt`.
  - Rule ordering precedence: first matching rule wins for conflicts on same property.

### Dependencies
- KDE DocBook toolchain and shared entities (e.g., `&kwin;`, `&FDLNotice;`, `&documentation.index;`).
- Screenshot/image assets referenced by `fileref="*.png"` throughout (UI walkthrough depends on these files existing).
- External references:
  - Qt regex docs (`qregexp.html`).
  - KDE UserBase KWin Rules page/history.
  - KDE Bugzilla issue for Emacs fullscreen resize.
- Tight coupling to KDE UI labels/menu paths and KWin behavior semantics.

### Integration role
- Acts as localized end-user documentation for the KWin Rules control module under Swedish locale.
- Bridges generic KWin rule semantics to concrete UI workflows (detect properties, create/edit/reorder/export/import rules).
- Serves both tutorial and troubleshooting roles; likely built and packaged with other KDE help docs.

### Risks / quality concerns
- Version staleness risk: content targets Plasma 5.8 (2016), may diverge from modern Plasma/KWin UI and behavior.
- Terminology drift risk: references like `kcmshell5` and Qt `QRegExp` docs may be legacy.
- Translation/typo quality issues visible (e.g., “Starskärm”, “ogenomskinglighet”), which can reduce clarity.
- High screenshot dependency: missing/renamed assets would degrade usability.
- Behavioral misunderstanding risk for users if they miss rule order precedence and mode differences (`Tvinga` vs temporary apply modes).

### Study notes
- Conceptual flow to retain:
  - `Fönstermatchning` defines *which windows*.
  - `Fönsteregenskaper` defines *what to override*.
  - Rule list order defines *conflict resolution*.
- Practical anchors for future audits:
  - Re-validate all menu paths and labels against current Plasma.
  - Re-check regex guidance for modern Qt APIs.
  - Review examples involving Kopete/Thunderbird/KNotes/Emacs for current relevance.

