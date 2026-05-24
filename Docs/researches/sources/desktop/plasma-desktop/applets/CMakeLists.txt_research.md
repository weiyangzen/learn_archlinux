# Research: sources/desktop/plasma-desktop/applets/CMakeLists.txt

Source group: `group-011736-5742c1b724f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/applets/CMakeLists.txt`

### Purpose
Top-level CMake manifest for Plasma Desktop applets in this subtree. It decides which applet subprojects are built and which package-style applets are installed.

### Important symbols / configuration
- `plasma_install_package(activitypager org.kde.plasma.activitypager)`
- `plasma_install_package(icontasks org.kde.plasma.icontasks)`
  - These install applet packages from local dirs with explicit plugin IDs.
- `add_subdirectory(...)` entries include build logic for applet implementations:
  - Always included: `kicker`, `kickoff`, `trash`, `taskmanager`, `window-list`, `minimizeall`, `showdesktop`, `kimpanel`, `keyboardlayout`
- Conditional gate:
  - `if(PlasmaActivities_FOUND)` then include `pager` and `showActivityManager`
  - This feature-flags activity-related applets on dependency availability.

### Dependencies
- CMake macros/functions from KDE/Plasma build infrastructure (`plasma_install_package`).
- `PlasmaActivities_FOUND` variable supplied by prior dependency discovery (`find_package` likely done in a parent CMake scope).
- Each listed subdirectory must contain valid CMake targets/manifests.

### Integration role
Acts as the composition point for the applet suite: it wires individual applet modules into the overall `plasma-desktop` build/install graph and controls optional activity applets based on detected capabilities.

### Risks / maintenance concerns
- Missing/renamed subdirectory will hard-fail configure step.
- Conditional activity applets may silently disappear when `PlasmaActivities` is not found; this can cause packaging/feature drift across environments.
- Plugin ID stability (`org.kde.plasma.*`) is important for runtime discovery; accidental changes can break existing configs.

### Study notes
- Trace where `PlasmaActivities_FOUND` is set (parent CMake files) to understand optional-feature policy.
- Compare `plasma_install_package(...)` applets vs `add_subdirectory(...)` applets to see packaging model differences (pure package install vs compiled/plugin build path).
- Review each subdir’s `CMakeLists.txt` to map produced targets, install paths, and runtime metadata.

