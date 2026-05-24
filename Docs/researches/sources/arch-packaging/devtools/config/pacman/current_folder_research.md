# Folder Research: sources/arch-packaging/devtools/config/pacman

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 17
- Recursive files: 17
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/devtools/config/pacman/core-staging-x86_64_v3.conf`

- Status: `OK`
- Pacman profile for build/chroot environments that need `core-staging` plus related testing/stable repos, with architecture preference for x86_64_v3 packages.
- - `Architecture = x86_64_v3 x86_64` enables v3-first resolution with x86_64 fallback.

### `sources/arch-packaging/devtools/config/pacman/core-staging.conf`

- Status: `OK`
- Pacman profile for staged core/extra package validation in generic architecture environments.
- - `Architecture = auto` follows host/chroot architecture.

### `sources/arch-packaging/devtools/config/pacman/core-testing-x86_64_v3.conf`

- Status: `OK`
- Testing-tier pacman profile (without staging repos) for v3-first x86_64 package resolution.
- - `Architecture = x86_64_v3 x86_64`.

### `sources/arch-packaging/devtools/config/pacman/core-testing.conf`

- Status: `OK`
- Generic-arch testing profile for core/extra package verification.
- - `Architecture = auto`.

### `sources/arch-packaging/devtools/config/pacman/extra-staging-x86_64_v3.conf`

- Status: `OK`
- v3-first staged profile for validating `extra-staging` content with full core/extra staged dependency coverage.
- - `Architecture = x86_64_v3 x86_64`.

### `sources/arch-packaging/devtools/config/pacman/extra-staging.conf`

- Status: `OK`
- Generic-arch staged profile used when testing `extra-staging` against staged/testing/stable core+extra repos.
- - `Architecture = auto`.

### `sources/arch-packaging/devtools/config/pacman/extra-testing-x86_64_v3.conf`

- Status: `OK`
- x86_64_v3-oriented testing profile for `extra`/`core` without staged repos.
- - `Architecture = x86_64_v3 x86_64`.

### `sources/arch-packaging/devtools/config/pacman/extra-testing.conf`

- Status: `OK`
- Generic-architecture testing profile for `core`/`extra` repositories in pre-stable validation.
- - `Architecture = auto`.

### `sources/arch-packaging/devtools/config/pacman/extra-x86_64_v3.conf`

- Status: `OK`
- Stable-channel pacman profile for x86_64_v3-capable systems, with testing repos present but disabled.
- - `Architecture = x86_64_v3 x86_64`.

### `sources/arch-packaging/devtools/config/pacman/extra.conf`

- Status: `OK`
- Default stable `core` + `extra` pacman profile for generic architecture environments.
- - `Architecture = auto`.

### `sources/arch-packaging/devtools/config/pacman/gnome-unstable.conf`

- Status: `OK`
- Profile for GNOME pre-release validation layered over testing+stable core/extra repositories.
- - `Architecture = auto`.

### `sources/arch-packaging/devtools/config/pacman/kde-unstable.conf`

- Status: `OK`
- Profile for KDE pre-release package testing with fallback to testing/stable core+extra repos.
- - `Architecture = auto`.

### `sources/arch-packaging/devtools/config/pacman/multilib-staging.conf`

- Status: `OK`
- Comprehensive staged/testing/stable profile including 32-bit multilib staged/testing/stable repositories.
- - `Architecture = auto`.

### `sources/arch-packaging/devtools/config/pacman/multilib-testing.conf`

- Status: `OK`
- Testing-tier multilib profile without staging repos, for 64-bit and 32-bit package interaction checks.
- - `Architecture = auto`.

### `sources/arch-packaging/devtools/config/pacman/multilib.conf`

- Status: `OK`
- Stable multilib profile for systems requiring official 32-bit library/application support.
- - `Architecture = auto`.

### `sources/arch-packaging/devtools/config/pacman/universe.conf`

- Status: `OK`
- Unified "all channels" profile that combines unstable desktop feeds, staged/testing/stable core+extra, and full multilib stacks.
- - `Architecture = auto`.

### `sources/arch-packaging/devtools/config/pacman/unstable.conf`

- Status: `OK`
- Minimal unstable desktop profile that tracks only `gnome-unstable` and `kde-unstable` repositories.
- - `Architecture = auto`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
