# Research: sources/desktop/gtk/build-aux/flatpak/org.gtk.gtk4.NodeEditor.json

Source group: `group-010369-0be856d8e352`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/build-aux/flatpak/lua-5.1.5-so.patch`
- **Purpose:** Patches Lua 5.1.4/5.1.5 build logic to produce and install a shared library (`liblua.so`) in addition to static `liblua.a`, which Flatpak consumers can dynamically link against.
- **Important symbols/config:** Adds `LUA_SO=liblua.so`; extends `ALL_T` to build it; new target links with `-shared -ldl -Wl,-soname,$(LUA_SO).$(V)` and creates symlinks (`liblua.so`, `liblua.so.$(V)` -> `liblua.so.$(R)`). Top-level `Makefile` now forwards `V` and `R` into `src` make calls.
- **Dependencies:** Relies on Lua object sets `CORE_O` + `LIB_O`, toolchain linker flags, and externally provided `V`/`R` version vars.
- **Integration role:** Enables the Flatpak Lua module in `org.gtk.Demo4.json` to install `liblua.so.5.1.5` and compatibility symlinks.
- **Risks:** `V`/`R` must be correctly passed or SONAME/symlink names may be wrong; patch is against older Lua makefiles and could drift if upstream layout changes.
- **Study notes:** Verify expected runtime SONAME with `readelf -d`; confirm symlink chain in `/app/lib` matches loader expectations.

## FILE: `sources/desktop/gtk/build-aux/flatpak/org.gtk.Demo4.json`
- **Purpose:** Flatpak manifest for building/running GTK4 demo app (`gtk4-demo`) in a development/nightly environment.
- **Important symbols/configuration:** `app-id=org.gtk.Demo4`; `runtime=org.gnome.Platform` and `runtime-version=master`; permissive graphics/display `finish-args`; global cleanup strips headers/docs/pkgconfig and some archives.
- **Dependencies:** Module chain includes Wayland, Graphene, Libsass/Sassc, Boost 1.79.0, Lua 5.1.5 (+ patch), Highlight 4.0, Pango, then GTK from `main`.
- **Integration role:** Acts as a richer demo build target than other manifests by vendoring extra libraries (notably Boost/Lua/Highlight) before GTK.
- **Risks:** Heavy use of floating `main`/`master` branches harms reproducibility; `http://` source for Highlight is weaker transport; cleanup entry `".a"` looks suspicious (likely intended `"*.a"`); module-local Lua cleanup removes pkgconfig files it just creates.
- **Study notes:** Check which GTK demo components require Boost/Lua/Highlight; consider pinning git commits and normalizing cleanup patterns.

## FILE: `sources/desktop/gtk/build-aux/flatpak/org.gtk.Shaper.json`
- **Purpose:** Flatpak manifest for GTK icon editor demo (`gtk4-icon-editor`) in devel/nightly profile.
- **Important symbols/configuration:** `app-id=org.gtk.Shaper`; same runtime/sdk/finish-args pattern as Demo4; `build-options.env` sets `DBUS_SESSION_BUS_ADDRESS=''` and `G_ENABLE_DEBUG=true`.
- **Dependencies:** Wayland, Graphene, Libsass/Sassc, Pango, GTK (all from moving branches).
- **Integration role:** Focused GTK app manifest without extra language/tooling deps, likely for testing icon/editor workflows against current GTK.
- **Risks:** Non-pinned branch builds are non-deterministic; disabling DBus session bus may hide integration issues that appear outside sandboxed build/test flows.
- **Study notes:** Compare this manifest against WidgetFactory/NodeEditor for divergence control; decide if debug env belongs in all dev manifests.

## FILE: `sources/desktop/gtk/build-aux/flatpak/org.gtk.WidgetFactory4.json`
- **Purpose:** Flatpak manifest for GTK widget showcase app (`gtk4-widget-factory`) in devel/nightly profile.
- **Important symbols/configuration:** `app-id=org.gtk.WidgetFactory4`; same module stack as Shaper; same debug-focused `build-options.env`.
- **Dependencies:** Wayland → Graphene → Libsass/Sassc → Pango → GTK.
- **Integration role:** Provides a reproducible sandboxed build/run target for widget behavior and styling validation on in-flight GTK branches.
- **Risks:** Same floating branch reproducibility risk; cleanup rules may accidentally remove useful diagnostics/dev artifacts.
- **Study notes:** Candidate for refactoring shared manifest fragments (finish args, cleanup, common modules) to reduce drift.

## FILE: `sources/desktop/gtk/build-aux/flatpak/org.gtk.gtk4.NodeEditor.json`
- **Purpose:** Flatpak manifest for GTK node editor demo (`gtk4-node-editor`) in devel/nightly profile.
- **Important symbols/configuration:** `app-id=org.gtk.gtk4.NodeEditor` (naming differs from peers), same runtime/SDK/permissions, same debug env overrides.
- **Dependencies:** Same as Shaper/WidgetFactory: Wayland, Graphene, Libsass/Sassc, Pango, GTK.
- **Integration role:** Additional GTK demo target for render/node graph debugging against latest GTK stack.
- **Risks:** App ID naming inconsistency may complicate automation/scripts expecting uniform `org.gtk.<Name>` conventions; same branch pinning/reproducibility concerns.
- **Study notes:** Audit app-id naming across all manifests; evaluate templating/common generation to avoid copy-paste drift.

