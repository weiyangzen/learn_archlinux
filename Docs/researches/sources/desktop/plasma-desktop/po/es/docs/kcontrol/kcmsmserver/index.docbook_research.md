# Research: sources/desktop/plasma-desktop/po/es/docs/kcontrol/kcmsmserver/index.docbook

Source group: `group-012029-0949c8419d3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/es/docs/kcontrol/kcmsmserver/index.docbook`

**Purpose**
- Spanish DocBook documentation for KDE Plasma System Settings module `kcmsmserver` (Session Management).
- Explains user-facing behavior for logout confirmation, session restore policy, manual session save, excluded apps list, and one-time firmware/UEFI reboot option.

**Important Symbols / Configuration**
- `<article id="kcmsmserver" lang="&language;">`: binds this document to the KCM session manager docs and localization entity-driven language handling.
- Metadata:
  - `<date>2023-01-30</date>`
  - `<releaseinfo>Plasma 5.27</releaseinfo>`
  - Keywords: KDE, KControl, sesión, cierre de sesión.
- Core section IDs likely used for anchors/help navigation:
  - `sessions`
  - `sessions-logoutscreen`
  - `sessions-restore`
  - `sessions-firmware`
- UI labels documented (Spanish localization), including:
  - Logout confirmation toggle.
  - Restore mode choices:
    - Last logout
    - Manually saved session
    - Empty session
  - Session exclusion list syntax using `:` or `,` (examples: `xterm:konsole`, `xterm,konsole`).
  - Firmware option to reboot into UEFI setup on next restart.

**Dependencies**
- DocBook DTD and KDE doc toolchain:
  - `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN`
  - `dtd/kdedbx45.dtd`
- KDE entity infrastructure (`&systemsettings;`, `&plasma;`, `&language;`, author entities).
- Translation/localization workflow in `po/es`.

**Integration Role**
- Acts as localized help content for Plasma’s Session Management KCM in Spanish.
- Couples UI option text with help docs; accuracy depends on matching current UI strings and behavior in Plasma 5.27-era module behavior.

**Risks**
- Localization drift: translated labels may diverge from actual UI text after upstream changes.
- Behavioral drift: documented options (especially manual save and firmware reboot semantics) can become stale across Plasma versions.
- Anchor/ID breakage risk if section IDs are changed, affecting deep links/help navigation.

**Study Notes**
- Compare this Spanish file with upstream English source to detect translation or semantic drift.
- Verify whether “Guardar sesión” launcher/search entry still exists in newer Plasma versions.
- Check whether firmware reboot option remains exposed in same KCM path and wording.
- For tooling/migration work, preserve section IDs and entity usage to avoid doc build/help lookup regressions.

