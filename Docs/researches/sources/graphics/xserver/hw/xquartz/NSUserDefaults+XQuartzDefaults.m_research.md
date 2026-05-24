# Research: sources/graphics/xserver/hw/xquartz/NSUserDefaults+XQuartzDefaults.m

Source group: `group-022419-3493da65d0ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/hw/xquartz/NSUserDefaults+XQuartzDefaults.h`
- **Purpose:** Declares XQuartz preference keys and `NSUserDefaults` category accessors for preference domains.
- **Important symbols/configuration:** `XQuartzPrefKey*` string constants; `+globalDefaults`, `+dockDefaults`, `+xquartzDefaults`.
- **Dependencies:** Foundation (`NSUserDefaults`, `NSString`).
- **Integration role:** Central key namespace shared by app/event/controller code to avoid hard-coded strings.
- **Risks:** Header/implementation drift (declared keys vs defined keys) can silently break preference reads.
- **Study notes:** Treat this as the canonical preference API surface for ObjC files in this directory.

### `sources/graphics/xserver/hw/xquartz/NSUserDefaults+XQuartzDefaults.m`
- **Purpose:** Defines preference keys and creates per-domain defaults objects with registered defaults.
- **Important symbols/configuration:** Domain names `".GlobalPreferences"`, `"com.apple.dock"`, and `BUNDLE_ID_PREFIX ".X11"`; default dictionary includes input, fullscreen, keymap, pasteboard, auth/tcp, WM behavior.
- **Dependencies:** Foundation, `dispatch_once`, compile-time macros `BUNDLE_ID_PREFIX` and `XQUARTZ_DATA_DIR`.
- **Integration role:** Boot-time/default-value source consumed by `X11Application`/`X11Controller`.
- **Risks:** Manual memory management (`retain`), localized fallback for `window_item_modifiers`, and late override via external `defaults.plist` can make behavior environment-dependent.
- **Study notes:** `registerDefaults:` layering order matters: built-ins first, then system plist override.

### `sources/graphics/xserver/hw/xquartz/X11Application.h`
- **Purpose:** Declares `NSApplication` subclass that multiplexes AppKit events to X11.
- **Important symbols/configuration:** `X11Application` class, global `X11App`, C bridge functions (`X11ApplicationSetWindowMenu`, `...ServerReady`, `...Main`), global `XQuartzScrollInDeviceDirection`.
- **Dependencies:** ObjC/AppKit (`NSApplication`), X11 bool/type headers, controller header.
- **Integration role:** Boundary between Cocoa app lifecycle and X server thread/event machinery.
- **Risks:** Global state and C-callable APIs increase coupling and ordering sensitivity.
- **Study notes:** Most non-ObjC server code calls into UI through these C wrappers.

### `sources/graphics/xserver/hw/xquartz/X11Application.m`
- **Purpose:** Implements app lifecycle, focus/activation handling, AppKit-to-X event translation, and main bootstrap.
- **Important symbols/configuration:** `eventTranslationQueue`, `-sendEvent:`, `-sendX11NSEvent:`, `-read_defaults`, `X11ApplicationMain`, `X11ApplicationCanEnterRandR`.
- **Dependencies:** AppKit/Foundation, Grand Central Dispatch, pthreads, Quartz/Xplugin, XQuartz globals (`darwin*`, `XQuartz*`), keyboard/pointer helpers.
- **Integration role:** Primary runtime hub: receives NSEvents, decides AppKit vs X delivery, queues X-side events, launches helper threads (pbproxy), and initializes server.
- **Risks:** Private AppKit internals hack (`_appFlags`), heavy global mutable state, cross-thread sync (`dispatch_sync` to main), and complex event routing logic prone to regressions.
- **Study notes:** Key behavior pivots are activation state (`x_active`), rootless/fullscreen mode, and key-equivalent swallowing rules.

### `sources/graphics/xserver/hw/xquartz/X11Controller.h`
- **Purpose:** Declares UI/controller delegate that binds nib controls to XQuartz runtime behavior.
- **Important symbols/configuration:** Many IBOutlet preferences/menu fields, `can_quit`, actions (`prefs_changed:`, `toggle_fullscreen:`, app menu editing methods), `X11ControllerMain`.
- **Dependencies:** Cocoa, optional Sparkle updater APIs, x-list utility.
- **Integration role:** User-facing configuration and menu actions bridge to server via `DarwinSendDDXEvent`.
- **Risks:** Broad interface surface; UI state must stay in sync with global C variables and defaults.
- **Study notes:** This is both UI controller and `NSApplication` delegate behavior owner.

### `sources/graphics/xserver/hw/xquartz/X11Controller.m`
- **Purpose:** Implements menu population, prefs panel logic, launch-client flow, app delegate hooks, and quit handling.
- **Important symbols/configuration:** `awakeFromNib`, `set_window_menu*`, `prefs_changed:`, `prefs_show:`, `launch_client:`, `applicationShouldTerminate:`, pending app queue.
- **Dependencies:** Cocoa UI APIs, defaults category, AppleWM constants/events, UNIX process primitives (`fork`, `execvp`, pipes), ASL logging.
- **Integration role:** Executes user actions and menu/window management signals to X server; persists settings back to defaults.
- **Risks:** Fork/exec path complexity, command execution from app menu entries, manual retain/release, and mixed UI/global-state mutation.
- **Study notes:** Preference toggles immediately update both persisted defaults and active runtime globals, then emit `kXquartzReloadPreferences`.

### `sources/graphics/xserver/hw/xquartz/applewm.c`
- **Purpose:** Implements AppleWM X extension protocol handling inside server.
- **Important symbols/configuration:** Request dispatchers (`ProcAppleWM*`), event subscription list (`WMEventRec`), `AppleWMSendEvent`, `_NATIVE_SCREEN_ORIGIN` / `_APPLE_NO_ORDER_IN` atoms.
- **Dependencies:** Xorg DIX resource/event/property internals, AppleWM protocol headers, `X11Application` C bridge hooks, `AppleWMProcs` callbacks.
- **Integration role:** Protocol endpoint for local WM-aware clients; routes some requests to Cocoa layer and frame/window backend callbacks.
- **Risks:** Manual request parsing (window menu bytes), resource list bookkeeping, local-client-only enforcement, and potential protocol misuse edge cases.
- **Study notes:** `eventMask` is aggregated across registered clients and queried by UI validation logic elsewhere.

### `sources/graphics/xserver/hw/xquartz/applewmExt.h`
- **Purpose:** Declares AppleWM extension backend interface and exported helper functions.
- **Important symbols/configuration:** `AppleWMProcsRec` callback table (`DisableUpdate`, frame ops, `SendPSN`, `AttachTransient`), `AppleWMExtensionInit`, `AppleWMSendEvent`.
- **Dependencies:** X window/screen types and Xplugin frame enums.
- **Integration role:** Contract between extension protocol layer (`applewm.c`) and platform/window backend implementation.
- **Risks:** Function-pointer ABI mismatch can break extension behavior at runtime.
- **Study notes:** Useful map for tracing which AppleWM operations are server-generic vs backend-specific.

### `sources/graphics/xserver/hw/xquartz/darwin.c`
- **Purpose:** Core DDX initialization for XQuartz: screens, input device registration, command-line options, logging setup.
- **Important symbols/configuration:** global runtime vars (`darwinFakeButtons`, `darwinDesiredDepth`, device pointers), `InitOutput`, `InitInput`, `ddxProcessArgument`, `DarwinParseModifierList`.
- **Dependencies:** Xorg core subsystems (fb/mi/xkb/XI), Quartz mode hooks, ASL logging.
- **Integration role:** Entry-point glue between Xorg DIX and Quartz-specific mode/input layers.
- **Risks:** Many globals mutated from prefs/CLI; deprecated APIs (ASL, legacy HID paths); invalid depth/options cause fatal exits.
- **Study notes:** Screen origin normalization (`DarwinAdjustScreenOrigins`) is foundational for later pointer coordinate conversions.

### `sources/graphics/xserver/hw/xquartz/darwin.h`
- **Purpose:** Shared declarations/macros for Darwin/XQuartz DDX globals and helpers.
- **Important symbols/configuration:** extern globals for devices/preferences/screen origin; logging macros `DEBUG_LOG`/`ASL_LOG`; `SCREEN_PRIV` accessor.
- **Dependencies:** Xorg internal headers, ASL, Darwin framebuffer header.
- **Integration role:** Common dependency umbrella for most xquartz C files.
- **Risks:** Global-variable heavy API encourages tight coupling and implicit side effects.
- **Study notes:** Good starting header to understand process-wide state model.

### `sources/graphics/xserver/hw/xquartz/darwinEvents.c`
- **Purpose:** Implements event queue bridge and thread-safe delivery from Cocoa/aux threads into X server input/event machinery.
- **Important symbols/configuration:** `DarwinSendDDXEvent`, `DarwinEventHandler`, `DarwinSendPointerEvents/KeyboardEvents/ScrollEvents/TabletEvents`, modifier tracking (`darwin_all_modifier_flags`).
- **Dependencies:** mieq/input locks, Quartz/RandR hooks, AppleWM event sender, pthread sync primitives.
- **Integration role:** Central dispatcher translating high-level XQuartz events into core server actions and queued input events.
- **Risks:** Concurrency complexity (condition variables, fd addition queue), static state for fake buttons/modifiers, potential ordering/race bugs.
- **Study notes:** `wait_for_mieq_init()` gating is critical for safe cross-thread event enqueue before input system is ready.

### `sources/graphics/xserver/hw/xquartz/darwinEvents.h`
- **Purpose:** Declares Darwin event/input bridge API and custom `ET_XQuartz` subtype enum.
- **Important symbols/configuration:** subtype constants (`kXquartzActivate`, `...ReloadPreferences`, `...DisplayChanged`), send/queue function prototypes, modifier mask globals.
- **Dependencies:** Xorg device/screen/event types.
- **Integration role:** Shared contract for posting control events from ObjC/UI code to server thread.
- **Risks:** Enum growth/order sensitivity if producers/consumers diverge.
- **Study notes:** The enum is the canonical vocabulary for cross-thread control messages.

### `sources/graphics/xserver/hw/xquartz/darwinXinput.c`
- **Purpose:** Stub implementation for XInput extension hooks in XQuartz.
- **Important symbols/configuration:** `SetDeviceMode`, `SetDeviceValuators`, `ChangeDeviceControl`, `NewInputDeviceRequest` mostly return `BadMatch`/`BadValue`.
- **Dependencies:** XInput/XI stubs interfaces and `darwin.h` logging.
- **Integration role:** Satisfies extension linkage while signaling limited dynamic XInput device-management support.
- **Risks:** Features expecting full XI configurability will fail by design.
- **Study notes:** Explicitly marked as temporary copy of stubs; indicates future expansion point.

### `sources/graphics/xserver/hw/xquartz/darwinfb.h`
- **Purpose:** Defines per-screen framebuffer descriptor and ARGB mask macros.
- **Important symbols/configuration:** `DarwinFramebufferRec` fields (`framebuffer`, geometry, depth, masks), `RM_ARGB`/`GM_ARGB`/`BM_ARGB` macros.
- **Dependencies:** Xorg screen/pixel types.
- **Integration role:** Storage for screen mode data used during `fbScreenInit` and visual setup.
- **Risks:** Mask macros assume bit-layout arithmetic correctness; misuse can break visuals/colors.
- **Study notes:** Paired with `SCREEN_PRIV`/`darwinScreenKey` in runtime screen init.

### `sources/graphics/xserver/hw/xquartz/defaults.plist`
- **Purpose:** System-wide default overrides shipped with XQuartz.
- **Important symbols/configuration:** Defines `apps_menu` default entry launching `xterm` via “Terminal” menu item.
- **Dependencies:** Loaded by `NSUserDefaults+XQuartzDefaults` from `XQUARTZ_DATA_DIR/defaults.plist`.
- **Integration role:** Post-register override layer for packaged defaults.
- **Risks:** Packaging/path mistakes silently drop defaults; malformed plist causes load failure to nil.
- **Study notes:** Currently minimal; intended for admin/system-level default seeding.

### `sources/graphics/xserver/hw/xquartz/keysym2ucs.c`
- **Purpose:** Bidirectional conversion between X11 keysyms and UCS/Unicode code points.
- **Important symbols/configuration:** sorted `keysymtab[]` mapping table, `keysym2ucs()`, `ucs2keysym()`, lazily built/sorted `reverse_keysymtab`.
- **Dependencies:** Standard C library (`qsort`, `malloc`, `memcpy`), header macro `ARRAY_SIZE`.
- **Integration role:** Used by keyboard mapping code to translate macOS Unicode output into X11 keysyms (and reverse).
- **Risks:** Requires table sort invariants; reverse table is lazy global without explicit locking; generated file should not be hand-edited.
- **Study notes:** Supports direct UCS encoding via keysym range `0x01000000..0x01ffffff` as fallback.

### `sources/graphics/xserver/hw/xquartz/keysym2ucs.h`
- **Purpose:** Public interface for keysym/Unicode conversion helpers.
- **Important symbols/configuration:** `keysym2ucs(int)`, `ucs2keysym(long)`, `ARRAY_SIZE` macro.
- **Dependencies:** None beyond standard C compilation.
- **Integration role:** Consumed by `quartzKeyboard.c` during keymap construction.
- **Risks:** `ARRAY_SIZE` misuse on pointers is a classic pitfall.
- **Study notes:** Small but central to keyboard correctness for non-Latin layouts.

### `sources/graphics/xserver/hw/xquartz/meson.build`
- **Purpose:** Build definition for XQuartz static library, bundle options, optional Sparkle integration, and install rules.
- **Important symbols/configuration:** options `bundle-id-prefix`, `sparkle-*`, computed `bundle_version*`, compile defs (`XQUARTZ_DATA_DIR`, `XSERVER_VERSION`, `BUNDLE_ID_PREFIX`), `srcs_libxquartz`.
- **Dependencies:** Meson options/deps (`Sparkle` extraframework, xproto/pixman, rootless/pseudoramiX libs).
- **Integration role:** Controls feature flags and macros that runtime code relies on for defaults domain/path identity.
- **Risks:** Misconfigured options change preference domains/data dir and can alter runtime behavior significantly.
- **Study notes:** `defaults.plist` install path is directly tied to runtime load in `NSUserDefaults+XQuartzDefaults`.

### `sources/graphics/xserver/hw/xquartz/quartz.c`
- **Purpose:** Quartz-mode core: output/input initialization hooks, visibility/rootless/fullscreen transitions, screen updates.
- **Important symbols/configuration:** globals (`XQuartzIsRootless`, `XQuartzServerVisible`, `XQuartzFullscreenVisible`), `QuartzShow/Hide`, `QuartzSetRootless`, `QuartzShowFullscreen`, `QuartzUpdateScreens`.
- **Dependencies:** Quartz mode procs table, RandR, AppleWM helpers, rootless subsystem, Xplugin APIs.
- **Integration role:** Platform-mode orchestrator used by DDX and app event handlers to apply display/windowing state transitions.
- **Risks:** State-machine complexity across rootless/fullscreen/visibility; legacy synchronization (`OSSpinLock`), cross-subsystem assumptions.
- **Study notes:** `QuartzUpdateScreens` is critical for display reconfiguration and pointer constraints after monitor layout changes.

### `sources/graphics/xserver/hw/xquartz/quartz.h`
- **Purpose:** Defines Quartz mode abstraction (`QuartzModeProcs`) and exports shared state/functions.
- **Important symbols/configuration:** callback typedefs for display/screen/input/cursor/rootless/glx-surface operations; extern mode/state globals.
- **Dependencies:** Xorg screen/window/pixmap types and private-key infra.
- **Integration role:** Interface contract between generic xquartz glue and concrete backend mode implementation (`xpr`, etc.).
- **Risks:** ABI-style struct contract; missing/incorrect callbacks can fail at runtime.
- **Study notes:** Useful map for understanding which responsibilities are delegated to backend-specific code.

### `sources/graphics/xserver/hw/xquartz/quartzKeyboard.c`
- **Purpose:** Builds and applies X keyboard maps from macOS input source data, handles modifier translation and key repeat setup.
- **Important symbols/configuration:** `DarwinKeyboardInit`, `DarwinKeyboardReloadHandler`, `QuartsResyncKeymap`, `DarwinModifier*` conversion helpers, fallback tables (`known_keys`, keypad/dead-key hacks).
- **Dependencies:** Carbon/TIS/UCKeyTranslate APIs, XKB internals, `keysym2ucs`, dispatch/pthread synchronization.
- **Integration role:** Keyboard translation engine connecting macOS layout semantics to X11 keysyms/modifier maps and live reload events.
- **Risks:** Thread/main-queue interactions for TIS calls, hack tables for missing/broken mappings, typo’d function name `QuartsResyncKeymap` propagates widely.
- **Study notes:** Option-key behavior (`XQuartzOptionSendsAlt`) mutates modifier semantics during map build and affects downstream shortcuts.

### `sources/graphics/xserver/hw/xquartz/quartzKeyboard.h`
- **Purpose:** Declares keyboard constants and keyboard/modifier translation APIs for xquartz.
- **Important symbols/configuration:** keycode bounds (`NUM_KEYCODES`, `MIN_KEYCODE`, `MAX_KEYCODE`), `GLYPHS_PER_KEY`, `QuartsResyncKeymap`, modifier conversion declarations.
- **Dependencies:** X11 keysym definitions, X input device types.
- **Integration role:** Shared header for event handling (`darwinEvents.c`), keyboard init (`darwin.c`), and app event translation layers.
- **Risks:** Hard-coded keycode count assumptions may age poorly across platforms/layouts.
- **Study notes:** Captures the cross-file keyboard contract; follow this with `quartzKeyboard.c` for actual mapping logic.

