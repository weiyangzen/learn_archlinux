# Research: sources/desktop/plasma-workspace/doc/kcontrol/notifications/CMakeLists.txt

Source group: `group-012534-18c4072cc0d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/doc/kcontrol/notifications/CMakeLists.txt`
- **Purpose**: Registers and installs the Notifications KCM handbook into KDE’s bundled documentation tree.
- **Important symbols/configuration**:
  - `kdoctools_create_handbook(index.docbook ...)`: KDE doc build/install macro for DocBook handbook generation.
  - `INSTALL_DESTINATION ${KDE_INSTALL_DOCBUNDLEDIR}/en`: installs into English docs path.
  - `SUBDIR kcontrol/notifications`: final handbook subpath namespace.
- **Dependencies**:
  - KDE CMake infrastructure (`KDOCTools` and KDE install dir variables).
  - Source DocBook file `index.docbook`.
- **Integration role**: Build-system bridge between documentation source and packaged System Settings help content.
- **Risks**:
  - Hardcoded `/en` destination implies translation packaging depends on separate rules elsewhere.
  - If `index.docbook` schema/content breaks, doc build can fail at package/build time.
- **Study notes**: Minimal file; almost all behavior is delegated to KDE doc tooling macro and global install variables.

### `sources/desktop/plasma-workspace/doc/kcontrol/notifications/index.docbook`
- **Purpose**: User-facing handbook page for Plasma “System Notification Settings” KCM, documenting global and per-application notification behavior.
- **Important symbols/configuration**:
  - Doc root: `<article id="kcmnotify" lang="&language;">`.
  - Metadata: `<date>2021-04-16</date>`, `<releaseinfo>Plasma 5.21</releaseinfo>`.
  - DTD/entities:
    - KDE DocBook variant `kdedbx45.dtd`.
    - `% English "INCLUDE"` and `lang="&language;"` indicate localization-aware template usage.
  - Main documented configuration areas:
    - **Do Not Disturb** automation and exceptions (mirroring, screen sharing, fullscreen, critical notifications, global shortcut).
    - **Filters** by priority/criticality and visibility mode.
    - **Behavior** (popup placement, timeout).
    - **Application Progress and Badges** (task manager coloring, progress popup persistence, badge display).
    - **Application Settings** per app/service (popups, DND override, history, badges, per-event config).
- **Dependencies**:
  - KDE DocBook entity set/macros (e.g., `&plasma;`, `&kde;`, author entities).
  - The corresponding KCM UI/feature set; doc assumes these controls exist in System Settings.
- **Integration role**: Canonical help text for the Notifications module, consumed by KDE help tooling and shipped with Plasma docs.
- **Risks**:
  - **Doc/UI drift**: options, labels, or behavior may diverge from current Plasma versions.
  - Version staleness: release metadata indicates Plasma 5.21-era snapshot.
  - Terminology consistency risk (“critical”, “normal”, “low priority”) if backend categories evolve.
- **Study notes**:
  - Strong map of product intent for notification UX and policy hierarchy (global filters vs per-app overrides).
  - Useful reference for expected user semantics when auditing notification-related code paths or settings migration behavior.

