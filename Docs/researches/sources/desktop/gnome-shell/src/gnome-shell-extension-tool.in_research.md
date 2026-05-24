# Research: sources/desktop/gnome-shell/src/gnome-shell-extension-tool.in

Source group: `group-010301-f0d413ebd50f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/gnome-shell/src/data-to-c.py](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/src/data-to-c.py)
- Purpose: Tiny build helper that converts a binary file into a C string literal (`const char <var>[] = "\x.."`).
- Key symbols/config: CLI contract is exactly 2 args (`<filename> <variable>`); reads bytes in binary mode.
- Dependencies: Python stdlib (`sys`).
- Integration/risk/study: Useful for embedding resources in C at compile time; large inputs can create very large generated C sources.

### [sources/desktop/gnome-shell/src/gnome-shell-extension-tool.in](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/src/gnome-shell-extension-tool.in)
- Purpose: Deprecated compatibility wrapper that forwards legacy extension commands to `gnome-extensions`.
- Key symbols/config: `@PYTHON@`, `@bindir@` are Meson-substituted; options `--enable/--disable/--create/--reload`.
- Dependencies: Python `subprocess`, `optparse`, installed `gnome-extensions`.
- Integration/risk/study: Keeps old CLI scripts working; `subprocess.run()` return code is not enforced (`check=False`), so failures may not propagate cleanly.

### [sources/desktop/gnome-shell/src/gnome-shell-plugin.c](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/src/gnome-shell-plugin.c)
- Purpose: Mutter `MetaPlugin` bridge for GNOME Shell; mostly forwards compositor/window events into `ShellWM`.
- Key symbols/config: `GnomeShellPlugin` type, `gnome_shell_plugin_class_init()` vfunc table, `get_shell_wm()`.
- Dependencies: Mutter (`meta/*`), Clutter, Shell internals (`shell-global-private.h`, `shell-wm-private.h`).
- Integration/risk/study: Critical boundary between Mutter and shell JS/C logic; forwarding-only design keeps policy in `ShellWM`, but repeated `shell_global_get()`/property fetches are hot-path touchpoints.

### [sources/desktop/gnome-shell/src/gnome-shell-portal-helper.c](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/src/gnome-shell-portal-helper.c)
- Purpose: Minimal launcher that creates a `GjsContext` and evaluates `portalHelper/main.js` from resources.
- Key symbols/config: search path `resource:///org/gnome/shell`; passes argv through `gjs_context_set_argv`.
- Dependencies: GJS, GLib i18n.
- Integration/risk/study: Small C entrypoint for portal-related helper flow; module load/eval failure logs and returns JS status code.

### [sources/desktop/gnome-shell/src/gnome-shell-test-tool.in](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/src/gnome-shell-test-tool.in)
- Purpose: Automation/performance harness to run GNOME Shell scripts in isolated XDG dirs and collect metrics.
- Key symbols/config: `GSettingsConfig`, `run_performance_test()`, `--perf-warmup`, `--headless`, `--devkit`, `--extension`, `SHELL_PERF_OUTPUT`.
- Dependencies: Python stdlib (`argparse`, `tempfile`, `configparser`, `json`, `subprocess`), local binaries (`gnome-shell`, `gnome-extensions`, `gnome-hwtest-log`).
- Integration/risk/study: Central perf-test wrapper used by CI/lab workflows; broad `except:` blocks and many external command assumptions can hide root-cause failures without richer diagnostics.

### [sources/desktop/gnome-shell/src/gtkactionmuxer.c](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/src/gtkactionmuxer.c)
- Purpose: Aggregates multiple `GActionGroup`s into one namespaced group and propagates observable action events.
- Key symbols/config: `GtkActionMuxer`, `Group`, `Action`, `gtk_action_muxer_insert/remove/set_parent`, `"primary-accel-changed"` signal.
- Dependencies: GObject/GIO actions, Clutter (for event time in platform data), local observer/observable interfaces.
- Integration/risk/study: Core action routing for app/window menu actions (`app.*`, `win.*`), including remote action invocation with startup metadata; risks include observer lifecycle complexity and consistency assumptions during unregister/remove flows.

### [sources/desktop/gnome-shell/src/gtkactionmuxer.h](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/src/gtkactionmuxer.h)
- Purpose: Public API for `GtkActionMuxer`.
- Key symbols/config: create, insert/remove groups, parent chaining, primary accel set/get, `gtk_print_action_and_target()`.
- Dependencies: GIO action APIs.
- Integration/risk/study: Header defines the menu/action composition surface consumed by shell app/action code.

### [sources/desktop/gnome-shell/src/gtkactionobservable.c](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/src/gtkactionobservable.c)
- Purpose: Interface glue for registering/unregistering action observers.
- Key symbols/config: `GtkActionObservable` interface and two delegating wrappers.
- Dependencies: GObject interface system.
- Integration/risk/study: Thin dispatch layer; behavior is fully provided by implementers (e.g., `GtkActionMuxer`).

### [sources/desktop/gnome-shell/src/gtkactionobservable.h](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/src/gtkactionobservable.h)
- Purpose: Declares `GtkActionObservable` interface contract.
- Key symbols/config: vfuncs `register_observer`, `unregister_observer`.
- Dependencies: `gtkactionobserver.h`.
- Integration/risk/study: Defines subscription API used for targeted action-change notifications without global signal fanout.

### [sources/desktop/gnome-shell/src/gtkactionobserver.c](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/src/gtkactionobserver.c)
- Purpose: Interface glue for observer callbacks (`added/removed/enabled/state/primary-accel`).
- Key symbols/config: wrapper methods call interface vfuncs; `primary_accel_changed` is optional.
- Dependencies: GObject interface system.
- Integration/risk/study: Provides typed observer contract to avoid expensive broad signal wiring patterns.

### [sources/desktop/gnome-shell/src/gtkactionobserver.h](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/src/gtkactionobserver.h)
- Purpose: Declares `GtkActionObserver` callback interface.
- Key symbols/config: vfunc set for action lifecycle/state and accel notifications.
- Dependencies: GIO variants/types.
- Integration/risk/study: Paired with `GtkActionObservable` for fine-grained action monitoring.

### [sources/desktop/gnome-shell/src/main.c](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/src/main.c)
- Purpose: Primary GNOME Shell process entrypoint; configures Mutter context, GJS runtime, DBus name, signals, accessibility, perf/profiler, then runs `ui/init.js`.
- Key symbols/config: CLI options (`--mode`, `--list-modes`, `--force-animations`), `SHELL_DBUS_SERVICE`, `shell_introspection_init()`, `shell_profiler_init()`, signal-backtrace machinery.
- Dependencies: Mutter, GJS, GIRepository, Clutter, ATK bridge, GLib/DBus; optional ELF introspection logic.
- Integration/risk/study: This is the lifecycle coordinator across C and JS subsystems. Notable risk: `_shell_debug` flags are parsed after some signal-handler decisions, so early debug-signal behavior depends on initialization ordering.

### [sources/desktop/gnome-shell/src/meson.build](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/src/meson.build)
- Purpose: Build graph for shell src targets, scripts, libraries, introspection, and tools.
- Key symbols/config: `gnome_shell_cflags`, `typelib_cflags`, `libshell_menu`, `libshell`, `gnome_shell_binary`, optional `gnome-shell-portal-helper`.
- Dependencies: Extensive dependency wiring (Mutter, GJS, Clutter, ATK, PipeWire/systemd/NM conditionals).
- Integration/risk/study: Defines compile-time feature matrix and install layout; mis-set options here can silently drop tooling (`extensions_tool`, `have_portal_helper`, etc.).

### [sources/desktop/gnome-shell/src/org.gtk.Application.xml](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/src/org.gtk.Application.xml)
- Purpose: DBus interface spec used for generated client/proxy code (`org.gtk.Application`).
- Key symbols/config: methods `Activate`, `Open`, `CommandLine`; property `Busy`.
- Dependencies: Consumed by `gnome.gdbus_codegen`.
- Integration/risk/study: Enables typed C bindings used by shell app busy-state and activation handling.

### [sources/desktop/gnome-shell/src/run-js-test.c](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/src/run-js-test.c)
- Purpose: CLI tool to execute JS modules in shell’s GJS environment for tests.
- Key symbols/config: `eval_module()`, option pass-through to JS (`ignore_unknown_options`), typelib search paths.
- Dependencies: GJS, GIRepository, shell global init.
- Integration/risk/study: Bridge for JS test execution with shell runtime semantics; exits using module status code and reports non-system-exit errors.

### [sources/desktop/gnome-shell/src/shell-action-modes.h](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/src/shell-action-modes.h)
- Purpose: Bitmask enum defining allowed shell interaction modes for actions.
- Key symbols/config: `SHELL_ACTION_MODE_*` flags and `SHELL_ACTION_MODE_ALL`.
- Dependencies: None beyond C enum usage.
- Integration/risk/study: Widely used policy primitive for keybindings/gestures across lock/login/overview/modal states.

### [sources/desktop/gnome-shell/src/shell-app-cache-private.h](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/src/shell-app-cache-private.h)
- Purpose: Private API for cached app metadata and translated folder names.
- Key symbols/config: `shell_app_cache_get_all/get_info/translate_folder`.
- Dependencies: GIO, `GDesktopAppInfo`.
- Integration/risk/study: Internal service boundary used by app system components to avoid synchronous disk I/O.

### [sources/desktop/gnome-shell/src/shell-app-cache.c](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/src/shell-app-cache.c)
- Purpose: Maintains asynchronously refreshed cache of installed app infos and desktop-directory translations.
- Key symbols/config: `ShellAppCache::changed`, delayed update (`DEFAULT_TIMEOUT_SECONDS=5`), `GAppInfoMonitor`, directory monitors.
- Dependencies: GLib async (`GTask`, `GCancellable`), GIO app info/keyfile/file monitor APIs.
- Integration/risk/study: Prevents compositor-thread I/O stalls by shifting load to worker thread; update throttling may briefly expose stale metadata after install/remove events.

### [sources/desktop/gnome-shell/src/shell-app-private.h](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/src/shell-app-private.h)
- Purpose: Internal constructors/mutators for `ShellApp`.
- Key symbols/config: window-backed constructor, app-info setter, startup sequence and window attach/detach hooks.
- Dependencies: `shell-app.h`, Mutter window/startup types.
- Integration/risk/study: Encapsulates state transitions used by tracker/system internals.

### [sources/desktop/gnome-shell/src/shell-app-system-private.h](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/src/shell-app-system-private.h)
- Purpose: Internal notification hook from `ShellApp` back into `ShellAppSystem`.
- Key symbols/config: `_shell_app_system_notify_app_state_changed`.
- Dependencies: `shell-app-system.h`.
- Integration/risk/study: Keeps running-app index synchronized with per-app state machine.

### [sources/desktop/gnome-shell/src/shell-app-system.c](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/src/shell-app-system.c)
- Purpose: Global app registry for lookup, running-set tracking, WM_CLASS matching, and installed-app change propagation.
- Key symbols/config: maps `id_to_app`, `running_apps`, `startup_wm_class_to_id`; signals `app-state-changed`, `installed-changed`; icon-theme rescan retry loop.
- Dependencies: `ShellAppCache`, `ShellApp`, St texture cache, GDesktopAppInfo search APIs.
- Integration/risk/study: Core glue between app metadata and live windows; WM_CLASS heuristics and vendor-prefix fallbacks are compatibility-critical and can misassociate edge-case apps.

### [sources/desktop/gnome-shell/src/shell-app-system.h](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/src/shell-app-system.h)
- Purpose: Public API for app lookup/search/running/installed queries.
- Key symbols/config: lookup by id, startup WM_CLASS, desktop WM_CLASS; `shell_app_system_search`.
- Dependencies: GIO, Clutter, Mutter window API, `ShellApp`.
- Integration/risk/study: Entry point for higher-level UI components (dash/search/switchers) to resolve apps consistently.

### [sources/desktop/gnome-shell/src/shell-app-usage.c](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/src/shell-app-usage.c)
- Purpose: Tracks app usage scores from focus duration and session idle transitions; persists/restores usage data.
- Key symbols/config: privacy key `org.gnome.desktop.privacy remember-app-usage`, score constants (`FOCUS_TIME_MIN_SECONDS`, `SCORE_MAX`), XML file `application_state`.
- Dependencies: `ShellWindowTracker`, `ShellAppSystem`, session DBus presence proxy, GSettings, GMarkup.
- Integration/risk/study: Feeds “most used” ranking; score compare uses subtraction of floating scores cast to int, which can lose precision/order stability in close-score cases.

### [sources/desktop/gnome-shell/src/shell-app-usage.h](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/src/shell-app-usage.h)
- Purpose: Public API for usage model access and ranking comparison.
- Key symbols/config: `shell_app_usage_get_most_used`, `shell_app_usage_compare`.
- Dependencies: `ShellApp`, `ShellWindowTracker`.
- Integration/risk/study: Consumer-facing surface for ranking logic used in app launchers/search ordering.

### [sources/desktop/gnome-shell/src/shell-app.c](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/src/shell-app.c)
- Purpose: Main application model: identity, windows, activation/launch, actions, busy-state, and state transitions.
- Key symbols/config: `ShellAppRunningState`, app states (`STOPPED/STARTING/RUNNING`), `shell_app_launch*`, `shell_app_activate_action*`, action muxer wiring (`app`/`win` prefixes).
- Dependencies: Mutter window/workspace APIs, GIO/GDBus actions, `GtkActionMuxer`, generated DBus bindings (`org-gtk-application`, switcheroo control), optional systemd journal fd.
- Integration/risk/study: High-impact runtime object used by tracker/UI/sessions; action and window ordering behavior is subtle, and GPU-launch environment selection depends on switcheroo metadata quality.

### [sources/desktop/gnome-shell/src/shell-app.h](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/src/shell-app.h)
- Purpose: Public `ShellApp` API surface.
- Key symbols/config: lifecycle/launch/activate methods, action invocation API, comparison helpers, busy/query methods.
- Dependencies: Clutter, GIO desktop app info, Mutter windows.
- Integration/risk/study: Central ABI for shell app-facing features and JS/C bindings.

### [sources/desktop/gnome-shell/src/shell-blur-effect.c](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/src/shell-blur-effect.c)
- Purpose: Custom `ClutterEffect` implementing actor/background blur with optional brightness and caching.
- Key symbols/config: `ShellBlurMode`, framebuffer cache (`actor/background/brightness`), dynamic downscale algorithm (`MIN_DOWNSCALE_SIZE`, `MAX_RADIUS`), custom brightness GLSL snippet.
- Dependencies: Clutter/Cogl/Graphene, shell global/stage context.
- Integration/risk/study: Visual-performance-sensitive effect used in shell UI; background mode always repaints and is significantly more expensive than actor mode.

### [sources/desktop/gnome-shell/src/shell-blur-effect.h](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/src/shell-blur-effect.h)
- Purpose: Public declaration for blur effect type and mode/properties API.
- Key symbols/config: `shell_blur_effect_new`, radius/brightness/mode getters/setters.
- Dependencies: Clutter.
- Integration/risk/study: Stable interface for attaching blur behavior to actors from other components.

### [sources/desktop/gnome-shell/src/shell-camera-monitor.c](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/src/shell-camera-monitor.c)
- Purpose: Camera-usage monitor object exposing `cameras-in-use` by observing PipeWire camera nodes.
- Key symbols/config: reconnect/backoff (`RECONNECT_DELAY_MS`), delayed disable (`DISABLE_DELAY_MS`), PipeWire registry/core listeners, custom GLib `GSource` for pw loop.
- Dependencies: GLib/GObject; optional PipeWire (`HAVE_PIPEWIRE`) and SPA utilities.
- Integration/risk/study: Provides privacy-indicator state; robust reconnection logic handles core disconnects, but when PipeWire is unavailable it degrades to always-false with a startup message.

### [sources/desktop/gnome-shell/src/shell-camera-monitor.h](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/src/shell-camera-monitor.h)
- Purpose: Public type/API for camera monitor query.
- Key symbols/config: `ShellCameraMonitor` type and `shell_camera_monitor_get_cameras_in_use()`.
- Dependencies: GObject.
- Integration/risk/study: Simple read interface consumed by UI logic that needs camera activity state.

