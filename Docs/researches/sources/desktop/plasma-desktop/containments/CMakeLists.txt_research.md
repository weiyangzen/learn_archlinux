# Research: sources/desktop/plasma-desktop/containments/CMakeLists.txt

Source group: `group-011768-9d547b1e869f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/containments/CMakeLists.txt`

### Purpose
Defines which containment components are built/installed for Plasma Desktop by delegating to subdirectories and installing one packaged containment plugin.

### Important symbols / configuration
- `add_subdirectory(desktop)`
  - Includes build logic from `containments/desktop`.
- `add_subdirectory(panel)`
  - Includes build logic from `containments/panel`.
- `plasma_install_package(folder org.kde.plasma.folder plasmoids containment)`
  - Installs a Plasma package named `org.kde.plasma.folder`.
  - Uses source/package directory `folder`.
  - Targets package category/type `plasmoids` + `containment` (KDE Plasma packaging taxonomy).

### Dependencies
- CMake core command: `add_subdirectory`.
- KDE Plasma CMake macros: `plasma_install_package` (must be provided by Plasma/KF build tooling loaded at higher scope).
- Expected local filesystem structure:
  - `containments/desktop/`
  - `containments/panel/`
  - `containments/folder/` (or equivalent package dir referenced by `folder`).

### Integration role
- Acts as an orchestration node for the `containments` module:
  - Pulls in build definitions for desktop/panel containment implementations.
  - Registers/install-deploys the folder containment package so runtime Plasma can discover it by plugin ID (`org.kde.plasma.folder`).

### Risks / maintenance concerns
- If any referenced subdirectory is missing or malformed, configure stage fails.
- If `plasma_install_package` macro is not imported in parent CMake context, configuration fails.
- Plugin ID mismatch (`org.kde.plasma.folder`) vs metadata in package contents can cause runtime discovery issues despite successful build/install.
- Renaming `folder` directory without updating this file breaks packaging.

### Study notes
- This file contains no compile flags or target-level linkage; those details live in subdirectory `CMakeLists.txt` files.
- To understand runtime behavior, next inspect:
  - `containments/desktop/CMakeLists.txt`
  - `containments/panel/CMakeLists.txt`
  - package metadata under `containments/folder` (e.g., plugin metadata JSON/desktop file).

