# Research: sources/desktop/plasma-desktop/po/ca/docs/kcontrol/kcmsmserver/index.docbook

Source group: `group-011967-be51a4ffd9e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/ca/docs/kcontrol/kcmsmserver/index.docbook`

**Purpose**
- Catalan DocBook user documentation for the KDE Plasma Session Management KCM (`kcmsmserver`) in System Settings.
- Explains session restore behavior, logout confirmation, firmware reboot-to-setup option, and app exclusion from session restore.

**Important symbols / configuration surfaced**
- Doc metadata: `<article id="kcmsmserver">`, `<date>30 de gener de 2023</date>`, `<releaseinfo>Plasma 5.27</releaseinfo>`.
- Main section IDs used for structure and linking:
  - `sessions`
  - `sessions-logoutscreen`
  - `sessions-restore`
  - `sessions-firmware`
- User-facing options documented (Catalan labels):
  - Logout confirmation toggle.
  - Session startup modes:
    - Restore last logout state.
    - Restore manually saved session.
    - Start with empty session.
  - Manual session save entry point (`Desa la sessió` in launcher/search).
  - Exclusion list syntax using `:` or `,` (examples: `xterm:konsole`, `xterm,konsole`).
  - Firmware option to boot into BIOS/UEFI setup on next restart.

**Dependencies**
- KDE DocBook toolchain and DTD:
  - `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN`
  - `dtd/kdedbx45.dtd`
- Shared KDE XML entities/macros (e.g., `&systemsettings;`, `&plasma;`, author/translator entities), likely resolved from project-wide entity includes.
- Part of localization tree under `po/ca/docs`, so it depends on upstream English/source docs and l10n synchronization practices.

**Integration role**
- End-user help content consumed by KDE documentation/help systems for the Session Management settings module.
- Acts as localized explanatory layer for KCM UI behavior rather than implementing logic; supports discoverability and correct user configuration.

**Risks / maintenance concerns**
- **UI-doc drift**: Labels and behavior in Plasma may change while this file still references Plasma 5.27-era wording.
- **Localization mismatch**: Translated strings may diverge from current KCM labels, reducing usability.
- **Feature availability variance**: Firmware/UEFI option may not appear on all hardware/platform setups; doc can be interpreted as universally present.
- **Delimiter guidance ambiguity**: Colon/comma parsing behavior is documented; if parser rules change, examples become inaccurate.

**Study notes**
- If validating behavior, cross-check current `kcmsmserver` implementation and UI text against:
  - session restore modes,
  - manual session save exposure in launcher/search,
  - exclusion list parsing,
  - firmware reboot flag handling.
- For doc maintenance, compare with current upstream source language file and Plasma release target before updating Catalan translation.

