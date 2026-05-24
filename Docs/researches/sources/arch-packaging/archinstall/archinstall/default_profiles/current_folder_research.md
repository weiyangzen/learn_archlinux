# Folder Research: sources/arch-packaging/archinstall/archinstall/default_profiles

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 6
- Recursive files: 38
- Direct child folders: 2

## Direct Child Folders

- `sources/arch-packaging/archinstall/archinstall/default_profiles/desktops`
- `sources/arch-packaging/archinstall/archinstall/default_profiles/servers`

## Direct File Signals

### `sources/arch-packaging/archinstall/archinstall/default_profiles/__init__.py`

- Status: `OK`
- Empty package marker for `archinstall.default_profiles`. It enables Python package import resolution for modules in this directory.
- - No symbols defined.

### `sources/arch-packaging/archinstall/archinstall/default_profiles/desktop.py`

- Status: `OK`
- Defines `DesktopProfile`, the top-level desktop selection profile. It orchestrates selection of desktop subprofiles, installs shared desktop utilities, delegates install/provision hooks, and conditionally ensures Xorg...
- - `DesktopProfile(Profile)`

### `sources/arch-packaging/archinstall/archinstall/default_profiles/minimal.py`

- Status: `OK`
- Defines `MinimalProfile`, a no-frills top-level installation profile with no additional behavior beyond base `Profile` defaults.
- - `MinimalProfile(Profile)`

### `sources/arch-packaging/archinstall/archinstall/default_profiles/profile.py`

- Status: `OK`
- Core profile abstraction and enum definitions for the default profile framework. It provides shared metadata, selection state, capability checks, and extensibility hooks used by all concrete profiles.
- - Enums:

### `sources/arch-packaging/archinstall/archinstall/default_profiles/server.py`

- Status: `OK`
- Defines `ServerProfile`, the top-level aggregator for selecting and installing server-oriented subprofiles.
- - `ServerProfile(Profile)`

### `sources/arch-packaging/archinstall/archinstall/default_profiles/xorg.py`

- Status: `OK`
- Defines `XorgProfile`, a simple profile that installs the minimal Xorg stack and marks graphics-driver/display-server capability metadata.
- - `XorgProfile(Profile)`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
