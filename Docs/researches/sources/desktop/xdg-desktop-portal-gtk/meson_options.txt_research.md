# Research: sources/desktop/xdg-desktop-portal-gtk/meson_options.txt

Source group: `group-017668-27e877f08a65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/xdg-desktop-portal-gtk/.git`
- Purpose: Git submodule metadata pointer; this directory is a submodule checkout, not an independent repo.
- Important symbols/configuration: `gitdir: ../../../.git/modules/sources/desktop/xdg-desktop-portal-gtk`.
- Dependencies: Depends on parent repository’s `.git/modules/...` layout being intact.
- Integration role: Ties this source snapshot into a larger mono-repo/research tree.
- Risks: Broken/missing submodule metadata will make status, revision pinning, and updates fail.
- Study notes: Verify submodule commit pin in parent repo for reproducible research baselines.

## `sources/desktop/xdg-desktop-portal-gtk/.gitignore`
- Purpose: Excludes generated build artifacts, Autotools leftovers, compiled objects, generated DBus/resource code, translation intermediates, and release tarballs.
- Important symbols/configuration: Ignores both legacy Autotools outputs (`configure`, `Makefile.in`, `autom4te.cache`) and Meson-era generated sources (`src/resources.c`, `src/shell-dbus.[ch]`).
- Dependencies: Reflects mixed historical build tooling and gettext/i18n generation pipeline.
- Integration role: Keeps working tree clean across local builds and release prep.
- Risks: Generated sources ignored by Git can hide reproducibility or diff/debug issues if generation steps differ across environments.
- Study notes: Confirm which generated files are expected in Meson flow vs deprecated from Autotools era.

## `sources/desktop/xdg-desktop-portal-gtk/COPYING`
- Purpose: Project license text (LGPL-2.1), including redistribution/modification terms and warranty disclaimer.
- Important symbols/configuration: “LGPL-2.1-or-later” compatibility context for downstream linking/distribution.
- Dependencies: Legal dependency for packagers and redistributors.
- Integration role: Governs compliance obligations for distribution and linking behavior.
- Risks: Downstream misuse (especially static linking/object relinking obligations) can create compliance exposure.
- Study notes: Cross-check packaging metadata and SPDX tags to ensure license expression consistency.

## `sources/desktop/xdg-desktop-portal-gtk/NEWS.md`
- Purpose: Release changelog/history from 0.1 to 1.15.3.
- Important symbols/configuration: Key transition at 1.15.0 from Autotools to Meson; portal backend feature trajectory; dependency floor updates (notably xdg-desktop-portal >= 1.19.1 in 1.15.2 notes).
- Dependencies: Documents runtime/build coupling to xdg-desktop-portal versions and optional GNOME-related backends.
- Integration role: Primary source for behavioral/regression context when correlating distro bugs with versions.
- Risks: Changelog says 1.15.3 latest listed, but `meson.build` says `1.15.4`; documentation drift likely.
- Study notes: Inspect git tags/releases to reconcile 1.15.4 changes not captured here.

## `sources/desktop/xdg-desktop-portal-gtk/README.md`
- Purpose: High-level project description and minimal build/versioning notes.
- Important symbols/configuration: Backend for `xdg-desktop-portal`; uses GTK + GNOME infra (`org.gnome.desktop.*` schemas, `org.gnome.SessionManager`, `org.gnome.Screensaver` DBus).
- Dependencies: Explicitly names xdg-desktop-portal and GTK; implies GNOME DBus/schema environment.
- Integration role: Explains this component as desktop-portal implementation layer for sandboxed app interactions.
- Risks: Build instructions are minimal and may be insufficient for first-time contributors.
- Study notes: Use `meson.build` and `meson_options.txt` as authoritative build docs over README.

## `sources/desktop/xdg-desktop-portal-gtk/SECURITY.md`
- Purpose: Security policy pointer and supported-version matrix.
- Important symbols/configuration: Defers to Flatpak security policy; indicates support windows (`1.15.x`, `1.14.x`).
- Dependencies: Security handling process is externalized to Flatpak project policy.
- Integration role: Establishes maintenance expectations for distro consumers.
- Risks: File itself warns table may be outdated; relying on local copy can misstate support status.
- Study notes: Treat linked upstream `master/SECURITY.md` as canonical during audits.

## `sources/desktop/xdg-desktop-portal-gtk/meson.build`
- Purpose: Primary build definition for project configuration, dependency resolution, feature detection, and subdir composition.
- Important symbols/configuration:
  - Project: `version: '1.15.4'`, `license: 'LGPL-2.1-or-later'`, `meson >= 0.61.2`.
  - Directory vars: `dbus_service_dir`, `systemd_userunit_dir`, `dataroot_dir` with defaults.
  - Generated `config.h` macros: `G_LOG_DOMAIN`, `DATADIR`, `LIBEXECDIR`, `LOCALEDIR`, `SYSCONFDIR`, `GETTEXT_PACKAGE`, `PACKAGE_*`, `HAVE_XDP_1_19_1`, `HAVE_GTK_X11`, `HAVE_GTK_WAYLAND`.
  - Hard deps: `xdg-desktop-portal >=1.14.0`, `glib-2.0 >=2.44`, `gio-unix-2.0`, `gtk+-3.0 >=3.14`, `gtk+-unix-print-3.0`.
  - Optional deps/features: X11/Wayland GTK backends, portal feature options summarized at configure time.
- Dependencies: Meson modules `i18n`, `gnome`, `pkgconfig`; pulls portal interface dir from xdg-desktop-portal pkg-config variable.
- Integration role: Central contract between source tree (`data`, `src`, `po`) and distro/system install layout (DBus + systemd user unit paths).
- Risks:
  - Version policy mismatch risk (`>=1.14.0` build dep but behavior toggles for `>=1.19.1`).
  - Packager misconfiguration risk for service/unit directories if custom prefixes differ.
  - Conditional portal availability can lead to runtime capability variance across builds.
- Study notes: Next inspect `data/` for service/unit install templates and `src/` for how `HAVE_*` macros gate behavior.

## `sources/desktop/xdg-desktop-portal-gtk/meson_options.txt`
- Purpose: Declares user-configurable Meson options for install paths and optional portal features.
- Important symbols/configuration:
  - Path options: `dbus-service-dir`, `systemd-user-unit-dir`, `datarootdir`.
  - Feature options (`feature` type, default `auto`): `wallpaper`, `settings`, `appchooser`, `lockdown`.
- Dependencies: Feature enablement implicitly depends on external libs/schemas (`gnome-desktop`, `fontconfig`, `gsettings-desktop-schemas`).
- Integration role: Exposes packager/build-time policy knobs that shape final backend surface.
- Risks:
  - `auto` defaults can produce non-uniform feature sets across distros/CI images.
  - Missing optional deps may silently disable portals unless build logs are audited.
- Study notes: For reproducible behavior, pin options explicitly (`-D...=enabled/disabled`) in packaging/CI profiles.

