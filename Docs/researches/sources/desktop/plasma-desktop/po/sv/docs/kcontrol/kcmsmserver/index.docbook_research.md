# Research: sources/desktop/plasma-desktop/po/sv/docs/kcontrol/kcmsmserver/index.docbook

Source group: `group-012311-efe7eadf7062`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/sv/docs/kcontrol/kcmsmserver/index.docbook`

### Purpose
Swedish DocBook documentation for KDE Plasma’s **Session Management** KCM (`kcmsmserver`). It explains user-facing behavior for logout flow, default leave action, and login/session-restore policy in System Settings.

### Important symbols and configuration
- Document identity/meta:
  - `<article id="kcmsmserver" lang="&language;">`
  - `<date>2022-03-22</date>`, `<releaseinfo>Plasma 5.25</releaseinfo>`
- DocBook/translation setup:
  - KDE DocBook 4.5-based DTD: `dtd/kdedbx45.dtd`
  - Entity gate: `<!ENTITY % Swedish "INCLUDE">` (language include toggle pattern)
- Key section IDs (stable anchors for help navigation/linking):
  - `sessions`, `sessions-use`, `sessions-general`
  - `sessions-default-leave-options`
  - `sessions-on-login`
- User-option strings documented (Swedish UI labels):
  - `Bekräfta utloggning`, `Erbjud avstängningsalternativ`
  - `Avsluta aktuell session`, `Stäng av datorn`, `Starta om datorn`
  - `Återställ senaste session`, `Återställ senaste manuellt sparade session`, `Starta med en tom session`
- Config input behavior documented:
  - Session exclusion list accepts `:` or `,` separators (example `xterm:konsole` / `xterm,konsole`).

### Dependencies
- KDE documentation toolchain supporting KDE’s DocBook variant and entity expansion.
- Shared entities/macros such as `&plasma;`, `&SDDM;`, `&language;`, and author entities (`&Jost.Schenck;` etc.).
- Coupled to actual KCM/UI option names and session-management behavior in Plasma.

### Integration role
Acts as localized end-user help content for the Session Management control module. It must stay aligned with:
- KCM option availability/wording in Plasma UI.
- Platform-dependent behavior (power options, display manager constraints).
- Help-center indexing and section anchor consistency.

### Risks
- **Version drift**: tagged to Plasma 5.25; behavior/options may differ in later Plasma releases.
- **Localization drift**: translated labels can desync from live UI text, hurting discoverability.
- **Platform assumptions**: mentions SDDM and OS-dependent leave options; may be inaccurate on non-SDDM setups.
- **Parsing/build fragility**: entity/DTD mismatch can break doc build if shared entities change.

### Study notes
- Treat this as **documentation source**, not executable logic.
- For behavior validation, cross-check with corresponding KCM implementation and English upstream docs.
- Preserve section IDs and semantic DocBook structure when editing; downstream linking/help lookup may rely on them.

