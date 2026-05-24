# Folder Research: sources/arch-packaging/archinstall/archinstall/default_profiles/desktops

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 22
- Recursive files: 22
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/__init__.py`

- Status: `OK`
- Marker module for `desktops` package namespace. It currently contains no code.
- - No classes, functions, constants, or imports.

### `sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/awesome.py`

- Status: `OK`
- Defines `AwesomeProfile`, an Xorg window-manager profile for AwesomeWM, including post-install file edits for defaults.
- - `AwesomeProfile(Profile)` with:

### `sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/bspwm.py`

- Status: `OK`
- Defines `BspwmProfile`, an Xorg window-manager profile that also provisions per-user starter configs.
- - `BspwmProfile(Profile)` with:

### `sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/budgie.py`

- Status: `OK`
- Defines `BudgieProfile`, a Budgie desktop environment profile with curated companion packages.
- - `BudgieProfile(Profile)` with:

### `sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/cinnamon.py`

- Status: `OK`
- Defines `CinnamonProfile`, an Xorg-based Cinnamon desktop environment profile.
- - `CinnamonProfile(Profile)` with:

### `sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/cosmic.py`

- Status: `OK`
- Defines `CosmicProfile`, a Wayland desktop environment profile for COSMIC.
- - `CosmicProfile(Profile)` with:

### `sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/deepin.py`

- Status: `OK`
- Defines `DeepinProfile`, an Xorg-based Deepin desktop environment preset.
- - `DeepinProfile(Profile)` with:

### `sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/enlightenment.py`

- Status: `OK`
- Defines `EnlightenmentProfile`, an Xorg window-manager profile for Enlightenment.
- - `EnlightenmentProfile(Profile)` with:

### `sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/gnome.py`

- Status: `OK`
- Defines `GnomeProfile`, a Wayland-oriented GNOME desktop environment profile.
- - `GnomeProfile(Profile)` with:

### `sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/hyprland.py`

- Status: `OK`
- Defines `HyprlandProfile`, a Wayland desktop profile that includes seat-access choice as interactive custom setting.
- - `HyprlandProfile(Profile)` with:

### `sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/i3.py`

- Status: `OK`
- Defines `I3wmProfile`, an Xorg window-manager profile for i3 with common lock/status/menu tooling.
- - `I3wmProfile(Profile)` with:

### `sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/labwc.py`

- Status: `OK`
- Defines `LabwcProfile`, a Wayland window-manager profile with selectable seat-access backend.
- - `LabwcProfile(Profile)` with:

### `sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/lxqt.py`

- Status: `OK`
- Defines `LxqtProfile`, an Xorg LXQt desktop profile with explicit greeter policy.
- - `LxqtProfile(Profile)` with:

### `sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/mate.py`

- Status: `OK`
- Defines `MateProfile`, an Xorg desktop environment profile for MATE.
- - `MateProfile(Profile)` with:

### `sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/niri.py`

- Status: `OK`
- Defines `NiriProfile`, a Wayland window-manager profile with interactive seat-access selection and broader companion tooling.
- - `NiriProfile(Profile)` with:

### `sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/plasma.py`

- Status: `OK`
- Defines KDE Plasma profile logic with flavor selection (`plasma-meta`, `plasma`, `plasma-desktop`) through interactive TUI flow.
- - `PlasmaFlavor(StrEnum)`:

### `sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/qtile.py`

- Status: `OK`
- Defines `QtileProfile`, an Xorg window-manager profile for Qtile.
- - `QtileProfile(Profile)` with:

### `sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/river.py`

- Status: `OK`
- Defines `RiverProfile`, a Wayland window-manager profile for River.
- - `RiverProfile(Profile)` with:

### `sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/sway.py`

- Status: `OK`
- Defines `SwayProfile`, a Wayland window-manager profile with configurable seat backend and comprehensive companion packages.
- - `SwayProfile(Profile)` with:

### `sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/utils.py`

- Status: `OK`
- Provides shared seat-access selection utilities for Wayland-oriented desktop/window-manager profiles.
- - `SeatAccess(Enum)` with values:

### `sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/xfce4.py`

- Status: `OK`
- Defines `Xfce4Profile`, an Xorg desktop environment profile for XFCE.
- - `Xfce4Profile(Profile)` with:

### `sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/xmonad.py`

- Status: `OK`
- Defines `XmonadProfile`, an Xorg window-manager profile for XMonad.
- - `XmonadProfile(Profile)` with:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
