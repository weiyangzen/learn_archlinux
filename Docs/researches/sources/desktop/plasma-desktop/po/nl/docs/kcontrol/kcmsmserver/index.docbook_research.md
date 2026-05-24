# Research: sources/desktop/plasma-desktop/po/nl/docs/kcontrol/kcmsmserver/index.docbook

Source group: `group-012168-f62d75fe25b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/nl/docs/kcontrol/kcmsmserver/index.docbook`

**Purpose**
- Dutch DocBook user documentation for KDE Plasma’s Session Management KCM (`kcmsmserver`) in System Settings.
- Describes logout confirmation behavior, session restore policies, and firmware reboot-to-UEFI option.

**Important symbols / configuration**
- Document metadata:
  - `<article id="kcmsmserver" lang="&language;">`
  - `<date>2023-01-30</date>`, `<releaseinfo>Plasma 5.27</releaseinfo>`
- Entity/DTD setup:
  - KDE DocBook 4.5-based DTD: `dtd/kdedbx45.dtd`
  - Localized entity toggle: `<!ENTITY % Dutch "INCLUDE">`
- Key section IDs used for anchors/navigation:
  - `sessions`, `sessions-logoutscreen`, `sessions-restore`, `sessions-firmware`
- User-visible option labels documented:
  - Confirm on shutdown/restart/logout
  - Restore mode choices:
    - `Bij laatste afmelding`
    - `Wanneer de sessie handmatig was opgeslagen`
    - `Met een lege sessie opstarten`
  - Exclusion list syntax for apps (`:` or `,`, e.g. `xterm:konsole`)
  - Firmware option: reboot next time into BIOS/UEFI setup

**Dependencies**
- Relies on KDE DocBook toolchain and shared entities (`&systemsettings;`, `&plasma;`, author entities like `&Jost.Schenck;`).
- Tied to Plasma KCM behavior and UI strings; effective accuracy depends on parity with current KCM implementation.

**Integration role**
- Part of localized (`po/nl`) end-user help content for Plasma Desktop docs.
- Provides in-app/help-center explanation of KCM settings, mapping UI controls to expected behavior.

**Risks / maintenance concerns**
- Version drift risk: content targets Plasma 5.27; behavior/labels may differ in newer Plasma releases.
- Localization quality risk: wording/grammar issues (e.g., duplicated “was was”) may reduce clarity.
- UI-string mismatch risk if translated labels diverge from actual runtime strings, confusing users.

**Study notes**
- Good source for extracting expected session-management UX contract (restore semantics, manual-save flow, exclusion format).
- Section IDs and `guilabel` text are useful anchors for cross-referencing code/UI tests with docs.
- Firmware toggle description implies one-shot reboot intent (“next restart”), worth verifying against implementation when auditing behavior.

