# Research: sources/desktop/plasma-desktop/po/tr/docs/kcontrol/kcmsmserver/index.docbook

Source group: `group-012341-4b5f2f5d40d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/tr/docs/kcontrol/kcmsmserver/index.docbook`

### Purpose
Turkish DocBook user documentation for KDE Plasma’s **Session Management** KCM (`kcmsmserver`) in System Settings. It explains logout confirmation behavior, session restore policy, app exclusion list syntax, and reboot-to-firmware option.

### Important symbols / configuration
- Document identity:
  - `<article id="kcmsmserver" ...>`
  - `<title>Oturum Yönetimi</title>`
  - `<releaseinfo>Plasma 5.27</releaseinfo>`
  - `<date>2023‒01‒30</date>`
- Locale/translation scaffolding:
  - Turkish entity include in DOCTYPE block (`<!ENTITY % Turkish "INCLUDE">`)
  - Translator credit for Emir SARI
- Functional sections (`sect2` IDs):
  - `sessions-logoutscreen`: logout/restart/shutdown confirmation toggle
  - `sessions-restore`: startup restore modes:
    - restore last session
    - restore manually saved session (mentions “Oturumu Kaydet” entry)
    - start empty session
    - ignored apps list syntax using `:` or `,` (example: `xterm:konsole`)
  - `sessions-firmware`: one-time reboot into BIOS/UEFI settings

### Dependencies
- KDE DocBook toolchain and DTD:
  - `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN`
  - `dtd/kdedbx45.dtd`
- KDE doc entity substitutions/macros used in text (`&systemsettings;`, `&plasma;`, author entities).

### Integration role
Part of `po/tr/docs/...`, so this is localized end-user documentation integrated into Plasma desktop docs/help packaging for Turkish users, specifically for the `kcmsmserver` settings module.

### Risks / quality observations
- Likely typo in heading: `başiat` should probably be `başlat`.
- UI string drift risk: labels like “Application Launcher” / “Oturumu Kaydet” may diverge from actual translated UI over time.
- Version-staleness risk: content anchored to Plasma 5.27; behavior/wording may change in later Plasma releases.
- Mixed terminology (BIOS/UEFI, firmware wording) can confuse if UI uses different phrasing.

### Study notes
- This file is descriptive documentation, not executable config.
- Section IDs map cleanly to feature areas and can be used for traceability when comparing docs vs KCM behavior.
- The ignored-app list format (`:` or `,`) is the most implementation-adjacent detail worth cross-checking against actual parser behavior in `kcmsmserver`.

