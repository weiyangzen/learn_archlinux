# Research: sources/graphics/xserver/hw/xquartz/pbproxy/trick_autotools.c

Source group: `group-022486-32d58a1ed305`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xquartz/pbproxy/.gitignore`
- Purpose: ignores the `xpbproxy` executable artifact in this directory.
- Important symbols/configuration: single ignore entry `xpbproxy`.
- Dependencies: none.
- Integration role: keeps standalone build output out of version control.
- Risks: if build output name changes, stale binaries may stop being ignored.
- Study notes: check whether Meson outputs in-tree here or only under build dirs.

## `sources/graphics/xserver/hw/xquartz/pbproxy/app-main.m`
- Purpose: standalone app entrypoint/wrappers for `xpbproxy_run()`.
- Important symbols/configuration: `display` stub, `signal_handler`, `ErrorF`, debug-only `xq_asl_log`, `main` sets `xpbproxy_is_standalone = YES`.
- Dependencies: `pbproxy.h`, `x-selection.h`, POSIX signals, stdio/varargs.
- Integration role: only used when standalone binary is enabled; provides logging symbols expected by shared pbproxy code.
- Risks: signal handler writes global state (`xpbproxy_prefs_reload`) without synchronization; non-`SIGHUP` signals force `_exit(EXIT_SUCCESS)`, which may hide failure reason.
- Study notes: compare with non-standalone logging path (`os/log.c` mentioned in header) to understand behavior differences.

## `sources/graphics/xserver/hw/xquartz/pbproxy/main.m`
- Purpose: initializes X11/XQuartz integration and enters runloop.
- Important symbols/configuration: globals `xpbproxy_dpy`, AppleWM/XFixes event bases, `xpbproxy_have_xfixes`, `_selection_object`; `xpbproxy_run()` does display-open retry loop (up to 5), sets X error handlers, selects AppleWM input, creates `x_selection`, registers input callback, then `CFRunLoopRun()`.
- Dependencies: Xlib, AppleWM extension, XFixes, pthread, CFRunLoop, Objective-C runtime.
- Integration role: core bootstrap used by library and standalone mode.
- Risks: generic `x_error_handler` drops all X errors silently; retry strategy is fixed and minimal; `x_io_error_handler` exits thread/process abruptly on server disconnect.
- Study notes: header declares `xpbproxy_set_is_active/get_is_active`, but these are not present in this file snippet (potential stale declaration or external definition).

## `sources/graphics/xserver/hw/xquartz/pbproxy/meson.build`
- Purpose: builds pbproxy static library and optional standalone executable.
- Important symbols/configuration: `xpbproxy` option toggles standalone; defines `-DSTANDALONE_XPBPROXY`; injects `XQUARTZ_DATA_DIR` and bundle id defines.
- Dependencies: `applewm` (>=1.4), `applewmproto`, `xfixes`, `x11`, Cocoa framework.
- Integration role: composes shared implementation (`main.m`, `x-input.m`, `x-selection.m`, defaults category) into `libxpbproxy`; links `app-main.m` for standalone.
- Risks: platform/framework assumptions are macOS-specific; split between static lib and executable means symbol/define mismatches can occur if flags diverge.
- Study notes: confirm build option default and how server build links `libxpbproxy`.

## `sources/graphics/xserver/hw/xquartz/pbproxy/pbproxy.h`
- Purpose: central public/internal interface for pbproxy globals, logging, and cross-file APIs.
- Important symbols/configuration: standalone globals (`xpbproxy_prefs_reload`, `xpbproxy_is_standalone`), runtime globals (`xpbproxy_dpy`, event bases), prototypes (`xpbproxy_run`, `xpbproxy_input_register`), logging macros `ASL_LOG/DebugF/TRACE`.
- Dependencies: Foundation, ASL, X11 headers (with cursor macro workaround), compiler printf attributes.
- Integration role: shared contract among `main.m`, `x-input.m`, `x-selection.*`, and external logging provider.
- Risks: global mutable state across files; ASL API is legacy; declared-but-not-shown symbols can drift from implementations.
- Study notes: macro tricks around `Cursor`/`shape.h` indicate known X11 header conflicts on Objective-C builds.

## `sources/graphics/xserver/hw/xquartz/pbproxy/trick_autotools.c`
- Purpose: autotools compatibility stub.
- Important symbols/configuration: `this_is_just_here_to_make_automake_work()`.
- Dependencies: none.
- Integration role: placeholder translation unit for legacy build systems.
- Risks: dead code can confuse code search if not recognized as build scaffolding.
- Study notes: likely irrelevant for Meson-based builds; useful for historical portability.

## `sources/graphics/xserver/hw/xquartz/pbproxy/x-input.m`
- Purpose: bridges X socket activity into CoreFoundation runloop and dispatches X events.
- Important symbols/configuration: `xpbproxy_dpy_source`, standalone `xpbproxy_prefs_reload`, `last_activation_time`; handlers `x_event_apple_wm_notify`, `xpbproxy_process_xevents`, `x_input_callback`, `xpbproxy_input_register`.
- Dependencies: CoreFoundation sockets/runloop, X11 events, AppleWM, XFixes, `x_selection` object APIs.
- Integration role: event pump layer between `main.m` setup and `x-selection` clipboard/selection logic.
- Risks: single-threaded event loop flushes after each event (may impact performance); `last_activation_time` set but not used in this file; standalone prefs reload piggybacks on incoming socket callback timing.
- Study notes: AppleWM events gate behavior on selection object `is_active`; verify activation semantics against preference toggles.

## `sources/graphics/xserver/hw/xquartz/pbproxy/x-selection.h`
- Purpose: interface for Objective-C selection/pasteboard proxy object and shared structs.
- Important symbols/configuration: `propdata`, `atom_list`, `x_selection` methods for X selection lifecycle, request/notify/property handling, preference reload, ownership management.
- Dependencies: `pbproxy.h`, XFixes headers, AppKit `NSPasteboard`.
- Integration role: primary abstraction for translating between X11 selection protocol and macOS pasteboard.
- Risks: many stateful methods imply complex ordering requirements; public method surface is broad for an internal class.
- Study notes: `pending_copy` and `pending_clipboard` counters are key to understanding race mitigation.

## `sources/graphics/xserver/hw/xquartz/pbproxy/x-selection.m`
- Purpose: full implementation of X11 selection ↔ NSPasteboard synchronization (text/image, PRIMARY/CLIPBOARD, INCR support).
- Important symbols/configuration: `pbproxy_prefs` flags (`active`, `primary_on_grab`, direction toggles); state `request_atom`, `pending` transfer buffer, counters `pending_copy/pending_clipboard`, atom intern table.
- Dependencies: Xlib/Xatom/Xutil/XFixes/ICCCM behaviors, AppKit pasteboard/image classes, `NSUserDefaults+XQuartzDefaults`.
- Integration role: operational core of pbproxy; receives events from `x-input.m`, uses globals initialized in `main.m`, enforces user defaults and extension availability.
- Risks: manual memory management and C buffer assembly are error-prone; some protocol paths are intentionally incomplete (`MULTIPLE` TODO); loops like `own_clipboard` can spin until ownership succeeds; broad reliance on global mutable state and async event ordering.
- Study notes: key flow is `notify_event/property_event` + `get_property` for normal and INCR transfers; preference reload can disable features dynamically (e.g., no XFixes disables `primary_on_grab`); clipboard manager ownership logic intentionally prevents races with other managers.

