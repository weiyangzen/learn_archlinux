# Research: sources/desktop/gnome-shell/data/X-GNOME-Shell-Utilities.directory.desktop.in

Source group: `group-010202-8753791c408e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/data/00_org.gnome.shell.gschema.override`
- **Purpose:** Distribution override for Mutter defaults in GNOME sessions.
- **Important config:** `attach-modal-dialogs`, `edge-tiling`, `dynamic-workspaces`, `workspaces-only-on-primary`, `focus-change-on-pointer-rest` all set `true`.
- **Dependencies:** GLib schema override loading (`glib-compile-schemas`) and `org.gnome.mutter:GNOME` schema namespace.
- **Integration role:** Applied at install time with shell data; affects runtime WM behavior without patching core schema XML.
- **Risks:** Wrong schema path/key names silently reduce effect; behavior changes are global and user-visible.
- **Study notes:** Compare with upstream Mutter defaults to identify distro policy deltas.

## `sources/desktop/gnome-shell/data/50-gnome-shell-launchers.xml`
- **Purpose:** Registers launcher keybinding entries for control-center/shortcut UIs.
- **Important symbols:** `switch-to-application-{1..9}`, `open-new-window-application-{1..9}`; all `hidden="true"`.
- **Dependencies:** `org.gnome.shell.keybindings` schema keys must exist (defined in `org.gnome.shell.gschema.xml.in`).
- **Integration role:** Metadata layer for presenting/editing shortcuts, not the binding default source itself.
- **Risks:** Key name drift vs schema breaks UI discoverability.
- **Study notes:** Cross-check 1:1 with schema key definitions and defaults.

## `sources/desktop/gnome-shell/data/50-gnome-shell-screenshots.xml`
- **Purpose:** Declares screenshot/screencast shortcut entries for system keybinding lists.
- **Important symbols:** `show-screenshot-ui`, `screenshot`, `screenshot-window`, `show-screen-recording-ui`.
- **Dependencies:** Matching keys in `org.gnome.shell.keybindings`.
- **Integration role:** Enables shell screenshot actions to appear in keyboard-settings grouping.
- **Risks:** Missing entry does not remove functionality but reduces configurability via UI.
- **Study notes:** Verify naming consistency with `org.gnome.Shell.Screenshot` / screencast DBus APIs.

## `sources/desktop/gnome-shell/data/50-gnome-shell-system.xml`
- **Purpose:** System action shortcut metadata.
- **Important symbols:** `toggle-message-tray`, `toggle-quick-settings`, `focus-active-notification`, `toggle-overview`, `toggle-application-view`.
- **Dependencies:** Same key names in keybinding schema.
- **Integration role:** Connects shell system actions to settings UI categories.
- **Risks:** Renaming action keys requires synchronized changes across schema + shell handlers + XML.
- **Study notes:** Useful map of “user-facing shortcut names” for overview/notification subsystems.

## `sources/desktop/gnome-shell/data/README.osk-layouts`
- **Purpose:** Maintainer guide for generating/editing on-screen keyboard (OSK) layout JSON.
- **Important config:** Workflow (`update-osk-layouts.sh` then manual JSON tweaks), JSON schema (`levels`, `rows`, key `action`, `strings`, `keyval`, geometry).
- **Dependencies:** CLDR keyboard layouts and local conversion tooling.
- **Integration role:** Documentation contract for OSK layout data consumed by shell keyboard UI.
- **Risks:** Manual post-generation edits can diverge from CLDR updates; unclear ownership of custom deltas.
- **Study notes:** Treat as authoritative format spec for OSK JSON files in this repo.

## `sources/desktop/gnome-shell/data/X-GNOME-Shell-System.directory.desktop.in`
- **Purpose:** Desktop directory entry label for “System” category.
- **Important config:** `Type=Directory`, `Name=System`.
- **Dependencies:** Desktop entry spec + installation to `desktop-directories`.
- **Integration role:** Category naming for app launchers/menus.
- **Risks:** Mostly localization/label drift only.
- **Study notes:** Generated via `i18n.merge_file` in `meson.build`.

## `sources/desktop/gnome-shell/data/X-GNOME-Shell-Utilities.directory.desktop.in`
- **Purpose:** Desktop directory entry label for “Utilities” category.
- **Important config:** `Type=Directory`, `Name=Utilities`.
- **Dependencies:** Same as above.
- **Integration role:** Category metadata exposed to desktop-menu consumers.
- **Risks:** Low; mostly translation and naming consistency.
- **Study notes:** Installed alongside System directory entry.

## `sources/desktop/gnome-shell/data/gnome-shell-dbus-interfaces.gresource.xml`
- **Purpose:** Resource manifest bundling DBus introspection XML used by GNOME Shell.
- **Important symbols:** Large set of `org.gnome.*`, `org.freedesktop.*`, `net.reactivated.*`, `org.mpris.*` interface XML files.
- **Dependencies:** `gnome.compile_resources`, runtime DBus proxies/clients expecting these introspection definitions.
- **Integration role:** Central contract pack for shell integration with power, session, portals, notifications, screencast, modem, fingerprint, etc.
- **Risks:** Interface XML drift vs actual service versions can cause runtime method/signature failures.
- **Study notes:** Good inventory of external service touchpoints and subsystem surface area.

## `sources/desktop/gnome-shell/data/gnome-shell-icons.gresource.xml`
- **Purpose:** Resource manifest for shell-owned symbolic/action/status SVG icons.
- **Important symbols:** Accessibility icons, screenshot/screencast icons, display mode icons, OSK icons, focus-navigation icons.
- **Dependencies:** SVG assets under `data/icons`; `gnome.compile_resources`.
- **Integration role:** Provides shell UI icon assets independent of icon theme lookup.
- **Risks:** Missing file entries break runtime icon resolution in specific UI paths.
- **Study notes:** Naming conventions (`*-symbolic`) indicate status/action usage patterns.

## `sources/desktop/gnome-shell/data/gnome-shell-osk-layouts.gresource.xml`
- **Purpose:** Resource index of OSK layout JSON files.
- **Important symbols:** Locale/layout JSON set (`us.json`, `fr.json`, `emoji.json`, etc.).
- **Dependencies:** Generated/maintained with `update-osk-layouts.sh`; OSK runtime loader.
- **Integration role:** Ships all keyboard layouts inside shell gresource bundle.
- **Risks:** Regeneration can reorder/add/remove layouts; missing `emoji.json` would break emoji panel switch path.
- **Study notes:** Acts as deploy manifest; actual layout semantics are in each JSON + README spec.

## `sources/desktop/gnome-shell/data/gnome-shell-theme.gresource.xml`
- **Purpose:** Manifest for core shell theme assets.
- **Important symbols:** `gnome-shell-dark.css`, `gnome-shell-light.css`, `gnome-shell-high-contrast.css`, key SVGs, `pad-osd.css`.
- **Dependencies:** Theme files and `gnome.compile_resources`.
- **Integration role:** Runtime style layer for shell chrome and accessibility variants.
- **Risks:** CSS/API mismatch with shell widgets causes visual regressions; HC theme must remain complete.
- **Study notes:** Keep dark/light/high-contrast parity when adding selectors.

## `sources/desktop/gnome-shell/data/meson.build`
- **Purpose:** Build/install orchestration for data assets, schemas, desktop files, resources, keybinding XML, systemd units.
- **Important symbols/config:** `have_portal_helper`, `have_systemd`; `i18n.merge_file`; `gnome.compile_resources`; schema templating with `DASH_APPS`/`APP_GRID_APPS`; `custom_target('compile-schemas')`.
- **Dependencies:** Meson GNOME/i18n modules, `glib-compile-schemas`, `generate_app_list`, install dirs (`desktopdir`, `schemadir`, `pkgdatadir`, etc.).
- **Integration role:** Glue that turns source templates/manifests into installed runtime artifacts.
- **Risks:** Conditional install logic can cause feature skew across build configs; run-command generated schema defaults are build-time sensitive.
- **Study notes:** Primary control point for where each data file is produced and installed.

## `sources/desktop/gnome-shell/data/org.gnome.Shell-disable-extensions.service`
- **Purpose:** Recovery unit to disable user extensions after shell failure signals.
- **Important config:** `ConditionPathExists=%t/gnome-shell-disable-extensions`; `ExecStart=gsettings set org.gnome.shell disable-user-extensions true`; `DefaultDependencies=no`.
- **Dependencies:** systemd --user, gsettings backend availability.
- **Integration role:** Triggered via `OnFailure` chain from shell service template.
- **Risks:** If condition file handling is wrong, either no recovery or over-eager global extension disable.
- **Study notes:** Safety net for extension crash loops; non-conflicting shutdown behavior is intentional.

## `sources/desktop/gnome-shell/data/org.gnome.Shell-symbolic.Source.svg`
- **Purpose:** Source sheet containing many symbolic icons used by shell (likely master editable asset).
- **Important symbols:** Embedded `<title>` IDs align with icon names (`osk-*`, `screenshot-ui-*`, `shell-focus-*`, `ornament-*`, etc.).
- **Dependencies:** Inkscape-authored SVG; downstream extraction/export workflow (not shown in this file set).
- **Integration role:** Design-time canonical vector source for multiple runtime icon files.
- **Risks:** Manual edits can break icon IDs/alignment, causing export mismatches.
- **Study notes:** Treat as upstream artboard, not direct runtime manifest.

## `sources/desktop/gnome-shell/data/org.gnome.Shell.Extensions.desktop.in`
- **Purpose:** Hidden desktop entry exposing Extensions app identity (name/icon) for portal/dialog usage.
- **Important config:** `Exec=false`, `NoDisplay=true`, `OnlyShowIn=GNOME`, `Icon=org.gnome.Shell.Extensions`.
- **Dependencies:** Desktop entry translation merge; icon resource/package.
- **Integration role:** Provides metadata without being launchable directly.
- **Risks:** If icon/name diverge from extensions app package, UX inconsistency.
- **Study notes:** Comment indicates sync requirement with `subprojects/extensions-app`.

## `sources/desktop/gnome-shell/data/org.gnome.Shell.PortalHelper.desktop.in`
- **Purpose:** Hidden launcher metadata for captive portal helper.
- **Important config:** `Exec=gapplication launch org.gnome.Shell.PortalHelper`, `DBusActivatable=true`, `NoDisplay=true`.
- **Dependencies:** `gapplication`, DBus name `org.gnome.Shell.PortalHelper`, icon `org.gnome.Shell.CaptivePortal`.
- **Integration role:** Enables desktop/portal activation path for network login helper.
- **Risks:** Name/Exec mismatch with DBus service prevents activation.
- **Study notes:** Controlled by `have_portal_helper` in build.

## `sources/desktop/gnome-shell/data/org.gnome.Shell.PortalHelper.service.in`
- **Purpose:** DBus service activation file template for portal helper process.
- **Important config:** `Name=org.gnome.Shell.PortalHelper`, `Exec=@libexecdir@/gnome-shell-portal-helper`.
- **Dependencies:** Meson `configure_file` substitution for `@libexecdir@`; DBus session bus service lookup.
- **Integration role:** Binds DBus activation to helper executable.
- **Risks:** Wrong install path/libexecdir causes activation failure at runtime.
- **Study notes:** Must stay synchronized with desktop entry/app ID.

## `sources/desktop/gnome-shell/data/org.gnome.Shell@.service.in`
- **Purpose:** systemd user service template for launching GNOME Shell mode instances.
- **Important config:** `ExecStart=@bindir@/gnome-shell --mode=%i`, `AssertEnvironment=XDG_SESSION_TYPE=wayland`, `OnFailure=...disable-extensions...`, `SuccessExitStatus=1`, `OOMScoreAdjust=-1000`.
- **Dependencies:** systemd user manager, gnome-session targets, GNOME environment vars.
- **Integration role:** Session lifecycle manager and failure-handling anchor for shell.
- **Risks:** Wayland assertion blocks non-Wayland starts; `OnFailureJobMode=replace-irreversibly` is strong behavior during crash handling.
- **Study notes:** Key file for restart semantics and extension-failure recovery flow.

## `sources/desktop/gnome-shell/data/org.gnome.shell.gschema.xml.in`
- **Purpose:** Main GSettings schema template for shell behavior, keybindings, switchers, world clocks, weather.
- **Important symbols/config:** Extension control keys (`enabled-extensions`, `disabled-extensions`, `disable-user-extensions`), favorites/app-grid defaults (`@DASH_APPS@`, `@APP_GRID_APPS@`), keybinding defaults (Super+number, Print variants), child schemas.
- **Dependencies:** GLib schema compiler, Meson substitutions, translation domain, shell DBus extension API references.
- **Integration role:** Authoritative runtime config contract consumed by shell JS/C code and settings tools.
- **Risks:** Type/default mismatches break schema compilation; key renames break XML keybinding metadata and existing user settings migration.
- **Study notes:** Most critical configuration surface; map each key to runtime handler before changing defaults.

## `sources/desktop/gnome-shell/data/perf-background.xml.in`
- **Purpose:** Deterministic background definition for performance testing with long-lived blended state.
- **Important config:** Transition duration `1261440000.0` (40 years) from `adwaita-morning.jpg` to `adwaita-day.jpg`; static fallback slide.
- **Dependencies:** Background images under `@datadir@/backgrounds/gnome/`; Meson `@datadir@` substitution.
- **Integration role:** Stabilizes benchmark conditions for shell rendering/perf tests.
- **Risks:** Hardcoded `/usr/share/.../Sandstone.jpg` may be less portable than substituted paths.
- **Study notes:** Intentional “fake animation” to keep compositor in blended mode for measurements.

## `sources/desktop/gnome-shell/data/update-osk-layouts.sh`
- **Purpose:** Regenerates OSK layout JSONs and their gresource manifest from CLDR keyboard data.
- **Important symbols/config:** `CLDR_LAYOUTS_TARBALL`, `WORKDIR`, `CLDR2JSON`, `DESTDIR`, generated `gnome-shell-osk-layouts.gresource.xml`.
- **Dependencies:** `gio`, `unzip`, bash, `cldr2json/cldr2json.py`, network access to unicode.org.
- **Integration role:** Maintainer automation step feeding `osk-layouts/` data and installable manifest.
- **Risks:** Uses `http` URL (integrity/security concern), removes workdir unconditionally, unquoted vars, depends on external tool path.
- **Study notes:** After running, manual curation is expected (per README), so regeneration is not purely reproducible.

