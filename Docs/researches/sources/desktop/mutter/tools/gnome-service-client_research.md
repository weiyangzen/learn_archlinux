# Research: sources/desktop/mutter/tools/gnome-service-client

Source group: `group-011726-bdf52224f134`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/tools/debug-control.py`
- Purpose: Small CLI to read and mutate Mutter debug flags over D-Bus (`org.gnome.Mutter.DebugControl`) via `org.freedesktop.DBus.Properties`.
- Important symbols/config: `NAME`, `INTERFACE`, `OBJECT_PATH`, `PROPS_IFACE`; command flags `--status`, `--enable`, `--disable`, `--toggle`, `--set`; type adapters `string_to_value()`/`value_to_string()` for `dbus.Boolean` and `dbus.UInt32`.
- Dependencies: Python `dbus` bindings and a live session bus service exposing the DebugControl object.
- Integration role: Operator/developer utility layer on top of Mutter’s debug-control service; likely used in local debugging and automation scripts.
- Risks: Boolean parser is strict (`"true"`/`"false"` only); unsupported property types in `--set` pass through as raw strings; broad `BaseException` for bad bool is non-idiomatic.
- Study notes: Control path is straightforward: resolve object → `GetAll`/`Get`/`Set`; service unavailability guidance references enabling `debug-control` in Looking Glass.

## `sources/desktop/mutter/tools/gdctl`
- Purpose: Full-featured display configuration CLI for Mutter DisplayConfig D-Bus API (inspect state, apply monitor topology/config, set prefs like backlight).
- Important symbols/config: `DisplayConfig` D-Bus wrapper, `MonitorsState`, `Config`, enums (`Transform`, `LayoutMode`, `ColorMode`, `RgbRange`, `ConfigMethod`), placement logic (`right-of`, `left-of`, `above`, `below`, absolute `x/y`), grouped argparse actions (`GroupAction`, `SubGroupAction`, etc.), optional argcomplete completers.
- Dependencies: `gi.repository` (`GLib`, `Gio`), optional `argcomplete`, Python 3.10+ (`match` statements, modern typing), Mutter `org.gnome.Mutter.DisplayConfig` service.
- Integration role: Primary admin/dev interface for monitor state introspection and runtime/persistent configuration changes; mirrors Mutter variant signatures and converts CLI intent into `ApplyMonitorsConfig` payloads.
- Risks: `DisplayConfig.apply_monitors_config()` references `monitors_state` instead of `self`/`config.monitors_state` (appears to be a real NameError path); several type inconsistencies (`Config.monitors_for_lease` annotation, tuple vs `Position` in places) suggest weaker static safety; many runtime assumptions rely on server-provided variant shapes.
- Study notes: Key architecture is “variant translation + model objects + placement solver + serializer back to D-Bus tuple signature”; compare this script against `get-state.py` to see evolution from raw tuple printing to typed/configurable control.

## `sources/desktop/mutter/tools/get-state.py`
- Purpose: Read-only display-state dumper for `GetCurrentState`, with three backends: direct Gio D-Bus, `gdbus` command output parsing, or file/stdin replay.
- Important symbols/config: `MonitorConfig` base class with shared tree-printing, `MonitorConfigDBus`, `MonitorConfigCommandLine`, `MonitorConfigFile`; `CONFIG_VARIANT_TYPE`; flags `--file`, `--gdbus`, `--short`.
- Dependencies: `gi.repository` (`GLib`, `Gio`), optional system `gdbus` binary for command-line backend, subprocess/shell.
- Integration role: Diagnostic/inspection tool, especially useful for offline reproduction (`--file`) and compatibility checks of raw variant payloads.
- Risks: `subprocess.run(..., shell=True)` for gdbus invocation is unnecessary attack surface (though command is internal/static); color mode mapping appears partial (`COLOR_MODES` lacks values seen in `gdctl`, e.g., SDR native); no explicit D-Bus error handling in main path.
- Study notes: Useful reference for the raw wire shape of state tuples before the richer typed abstraction in `gdctl`.

## `sources/desktop/mutter/tools/gnome-service-client`
- Purpose: Launch a Wayland client using Mutter ServiceChannel by requesting a compositor-provided Wayland socket FD over D-Bus and passing it via `WAYLAND_SOCKET`.
- Important symbols/config: `SERVICE_NAME`/`SERVICE_INTERFACE`/`SERVICE_OBJECT_PATH`; `OpenWaylandConnection` with optional `window-tag`; exit code constants; context manager `wayland_socket_fd`.
- Dependencies: Python `dbus` bindings, session bus, Mutter ServiceChannel implementation, `subprocess.Popen`, environment FD passing (`pass_fds`).
- Integration role: Bridge utility between D-Bus service-channel provisioning and arbitrary Wayland client processes; supports tagged launches for compositor-side policy/routing.
- Risks: Broad top-level exception handling can collapse distinct failure modes into DBus-style exit; imported `re` and `bus` variable are unused (minor hygiene); correctness depends on child process honoring `WAYLAND_SOCKET`.
- Study notes: FD lifecycle is handled carefully (`fd.take()` then close in `finally`), which is central when integrating D-Bus Unix FD passing with subprocess execution.

## `sources/desktop/mutter/tools/meson.build`
- Purpose: Install tool scripts and wire optional bash completion generation for `gdctl`.
- Important symbols/config: `install_data('gdctl')`, `install_data('gnome-service-client')`; `have_bash_completion` gate; `register-python-argcomplete` custom target; fallback completion dir resolution.
- Dependencies: Meson, optional `bash-completion` pkg-config metadata, `register-python-argcomplete` program.
- Integration role: Packaging/build glue that makes Python tools discoverable in `bindir` and enables shell UX improvements.
- Risks: `install_data` installs as data (not program target), so executable bits/shebang correctness must be ensured in source/install environment; completion generation depends on external tool presence.
- Study notes: `find_program('gdctl')` and `find_program('get-state.py')` suggest downstream build/test hooks may invoke these scripts.

## `sources/desktop/mutter/tools/uncrustify.cfg`
- Purpose: Repository formatting policy for Uncrustify, aligned to Mutter coding style.
- Important symbols/config: indentation (`indent_columns=2`), alignment behavior (`align_func_params`, `align_var_def_star_style=2`, `align_keep_extra_space=true`), spacing rules (`sp_assign`, `sp_arith`, pointer/cast/operator settings), function newline policy, comment star continuation, gettext/glib call spacing, ignore section for macro/comment/cast/preprocessor edge cases.
- Dependencies: Uncrustify with these option names/semantics.
- Integration role: Enforces consistent C/C-like source formatting while preserving selected manual alignments and project-specific style preferences.
- Risks: Non-idempotence is explicitly acknowledged due to `align_keep_extra_space=true`; duplicated `nl_func_decl_args`/`nl_func_def_args` blocks may confuse maintainers (effective but repetitive).
- Study notes: File clearly separates “automated changes” vs “ignores,” which is useful when diagnosing unexpected formatter diffs.

