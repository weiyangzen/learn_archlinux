# Research: sources/graphics/xserver/hw/xnest/xnest-config.h

Source group: `group-022417-84e689c3169d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xnest/.gitignore`
- **Purpose:** Ignore built `Xnest` executable in this subdir.
- **Key config:** Single entry `Xnest`.
- **Dependencies/role:** Build hygiene only; no runtime impact.
- **Risks:** If build output name changes, ignore rule goes stale.
- **Study notes:** Confirms in-tree local builds are expected.

## `sources/graphics/xserver/hw/xnest/Args.c`
- **Purpose:** Parse Xnest-specific CLI flags and publish parsed state via globals.
- **Key symbols/config:** `ddxProcessArgument`, `ddxUseMsg`; globals like `xnestDisplayName`, `xnestSynchronize`, `xnestFullGeneration`, `xnestUserGeometry`, `xnestDoDirectColormaps`, `xnestParentWindow`.
- **Dependencies:** X11 constants (`StaticGray`, etc.), `XParseGeometry`, server logging via `ErrorF`.
- **Integration role:** Feeds startup behavior in `Display.c`, `Init.c`, `Screen.c`, color handling, event mask setup.
- **Risks:** `-cc` intentionally returns `0` (OS layer also parses), which is subtle; weak validation for some numeric inputs.
- **Study notes:** Track each global’s first consumer to understand runtime mode selection.

## `sources/graphics/xserver/hw/xnest/Args.h`
- **Purpose:** Expose argument-derived globals across modules.
- **Key symbols/config:** `extern` declarations for all runtime options and geometry/state fields.
- **Dependencies:** X11 types `Bool`, `Window`.
- **Integration role:** Shared config contract for most xnest source files.
- **Risks:** Global mutable state complicates reasoning/testing.
- **Study notes:** Treat as central runtime configuration surface.

## `sources/graphics/xserver/hw/xnest/Color.c`
- **Purpose:** Colormap lifecycle, installation state, direct colormap sync, color resolution.
- **Key symbols/config:** `xnestCreateColormap`, `xnestInstallColormap`, `xnestSetInstalledColormapWindows`, `xnestResolveColor`, `xnestCreateDefaultColormap`; private keys `xnestColormapPrivateKeyRec`, `cmapScrPrivateKeyRec`.
- **Dependencies:** Xlib colormap APIs, DIX resource lookup, `WalkTree`/`TellLostMap`/`TellGainedMap`, `Args` flag `xnestDoDirectColormaps`.
- **Integration role:** Bridges X server colormap semantics to host X display and WM colormap window hints.
- **Risks:** Heavy manual memory and region/window list caching; behavior differs under `_XSERVER64` and `DUMB_WINDOW_MANAGERS`.
- **Study notes:** Follow install/uninstall path together with focus/enter events in `Events.c`.

## `sources/graphics/xserver/hw/xnest/Color.h`
- **Purpose:** Colormap private structures/macros and function declarations.
- **Key symbols/config:** `xnestPrivColormap`, `xnestInstalledColormapWindows`, `MAXCMAPS/MINCMAPS=1`, `DUMB_WINDOW_MANAGERS`.
- **Dependencies:** DIX private lookup macros, X11 types.
- **Integration role:** Shared ABI for color code and window/GC logic.
- **Risks:** Compile-time `DUMB_WINDOW_MANAGERS` forces legacy path always on.
- **Study notes:** `MAXCMAPS=1` is a strong behavioral constraint.

## `sources/graphics/xserver/hw/xnest/Cursor.c`
- **Purpose:** Realize/unrealize/recolor/set cursor objects on host display.
- **Key symbols/config:** `xnestRealizeCursor`, `xnestUnrealizeCursor`, `xnestSetCursor`, `xnestDeviceCursorInitialize/Cleanup`, global `xnestCursorFuncs`.
- **Dependencies:** Xlib image/pixmap/cursor creation APIs, screen private cursor hooks from `XNCursor.h`.
- **Integration role:** Overrides sprite funcs in `Screen.c` while delegating device init/cleanup to wrapped MI funcs.
- **Risks:** `xnestMoveCursor` is empty; relies on higher layers for pointer motion behavior.
- **Study notes:** Understand with `Screen.c` pointer sprite function replacement.

## `sources/graphics/xserver/hw/xnest/Display.c`
- **Purpose:** Open/close host X display and cache visuals/depths/formats/default drawables/assets.
- **Key symbols/config:** `xnestOpenDisplay`, `xnestCloseDisplay`, `x_io_error_handler`, globals like `xnestVisuals`, `xnestDefaultColormaps`, `xnestDefaultDrawables`, `xnestBitmapGC`.
- **Dependencies:** Xlib connection/visual/depth/pixmap APIs, args globals, icon/screensaver data.
- **Integration role:** Bootstraps all rendering/input proxy state before screens are added.
- **Risks:** Global lifetime/stateful caches; close path assumes full-generation logic; error handler exits process.
- **Study notes:** This is the first runtime boundary from nested server to real X server.

## `sources/graphics/xserver/hw/xnest/Display.h`
- **Purpose:** Public declarations for host-display globals and open/close routines.
- **Key symbols/config:** `MAXDEPTH`, `MAXVISUALSPERDEPTH`, global externs.
- **Dependencies:** `colormap.h`, Xlib types.
- **Integration role:** Shared backing state interface used nearly everywhere.
- **Risks:** Typo `xnestNumDefaultClormaps` (name mismatch) indicates header/source drift risk.
- **Study notes:** Verify all extern declarations match definitions.

## `sources/graphics/xserver/hw/xnest/Drawable.h`
- **Purpose:** Map server `DrawablePtr` to host `Window`/`Pixmap`.
- **Key symbols/config:** `xnestDrawable(pDrawable)` macro.
- **Dependencies:** `XNWindow.h`, `XNPixmap.h`.
- **Integration role:** Core adapter used by GC ops and image/copy/draw paths.
- **Risks:** Macro relies on correct drawable type tagging.
- **Study notes:** Central for protocol forwarding correctness.

## `sources/graphics/xserver/hw/xnest/Events.c`
- **Purpose:** Poll host X events and translate into X server input/exposure behavior.
- **Key symbols/config:** `xnestCollectEvents`, `xnestCollectExposures`, `xnestQueueKeyEvent`, `lastEventTime`, internal `xnest_handle_event`.
- **Dependencies:** Xlib event queue APIs, `QueuePointerEvents/QueueKeyboardEvents`, colormap direct install/uninstall hooks.
- **Integration role:** Runtime event bridge from host display to nested server input/state.
- **Risks:** Unhandled event types only logged; correctness depends on modifier sync (`xnestUpdateModifierState`).
- **Study notes:** Read together with `Handlers.c` and notify-fd path in `Init.c`.

## `sources/graphics/xserver/hw/xnest/Events.h`
- **Purpose:** Event module interface.
- **Key symbols/config:** `ProcessedExpose = LASTEvent + 1`, `lastEventTime`.
- **Dependencies:** X11 core event constants/types.
- **Integration role:** Defines custom pseudo-event marker used by exposure filtering.
- **Risks:** Custom event constant must stay outside real event range.
- **Study notes:** `ProcessedExpose` is consumed in `Window.c`.

## `sources/graphics/xserver/hw/xnest/Font.c`
- **Purpose:** Realize/unrealize server fonts by loading matching host X font.
- **Key symbols/config:** `xnestRealizeFont`, `xnestUnrealizeFont`, `xnestFontPrivateIndex`.
- **Dependencies:** DIX font props (`FONT` atom), libxfont2 private index APIs, Xlib `XLoadQueryFont`.
- **Integration role:** Enables text rendering in GC ops via host font FIDs.
- **Risks:** If FONT property missing/unloadable, realize fails; malloc/private lifecycle must stay paired.
- **Study notes:** Links directly to `XNFont.h` macros used in `GCOps.c`.

## `sources/graphics/xserver/hw/xnest/GC.c`
- **Purpose:** Create/manage per-GC host `GC` and synchronize GC state/clip state.
- **Key symbols/config:** `xnestCreateGC`, `xnestChangeGC`, `xnestChangeClip`, `xnestDestroyClip`, function tables `xnestFuncs`/`xnestOps`.
- **Dependencies:** Xlib GC APIs, region utilities, font/pixmap/color adapters.
- **Integration role:** Core state propagation layer before drawing ops in `GCOps.c`.
- **Risks:** `xnestValidateGC` empty (no incremental validation); clip conversion paths are subtle and memory-sensitive.
- **Study notes:** Validate mask handling against all GC bits used by X server core.

## `sources/graphics/xserver/hw/xnest/GCOps.c`
- **Purpose:** Implement drawing/data transfer ops by forwarding to host Xlib.
- **Key symbols/config:** `xnestPutImage/GetImage`, `xnestCopyArea/CopyPlane`, poly/text ops, `xnestBitBlitHelper`.
- **Dependencies:** Drawable/GC/font adapters, Xlib rendering and expose event semantics.
- **Integration role:** Main rendering backend for nested server windows/pixmaps.
- **Risks:** Several ops are unimplemented (`FillSpans`, glyph blits); `xnestGetImage` suppresses BadMatch globally during call.
- **Study notes:** Missing ops likely drive compatibility gaps with some clients.

## `sources/graphics/xserver/hw/xnest/GCOps.h`
- **Purpose:** Declarations for GC operation backend.
- **Key symbols/config:** Full drawing/copy/text API list used by `xnestOps`.
- **Dependencies:** Server drawable/GC/region types.
- **Integration role:** Contract between screen GC wiring and implementation.
- **Risks:** Header/API drift can silently break function table expectations.
- **Study notes:** Cross-check signatures with `GC.c` table initialization.

## `sources/graphics/xserver/hw/xnest/Handlers.c`
- **Purpose:** Block/wakeup handlers for event loop integration.
- **Key symbols/config:** `xnestBlockHandler`, `xnestWakeupHandler`.
- **Dependencies:** `xnestCollectExposures`, `xnestCollectEvents`, Xlib `XFlush`.
- **Integration role:** Ensures pending exposures/events are processed around server sleep/wakeup.
- **Risks:** If host event volume is high, processing here can affect latency.
- **Study notes:** Complements `SetNotifyFd` path in `Init.c`.

## `sources/graphics/xserver/hw/xnest/Handlers.h`
- **Purpose:** Declarations for loop handlers.
- **Key symbols/config:** Function prototypes only.
- **Dependencies:** None beyond core types.
- **Integration role:** Used when registering handlers during input init.
- **Risks:** Minimal.
- **Study notes:** Pure interface file.

## `sources/graphics/xserver/hw/xnest/Init.c`
- **Purpose:** X server DDX init entry points for output/input and teardown.
- **Key symbols/config:** `InitOutput`, `InitInput`, `CloseInput`, `ddxGiveUp`, `xnestDoFullGeneration`.
- **Dependencies:** Display bootstrap, screen add/open, device allocation, MI event queue, notify-fd API.
- **Integration role:** Top-level glue that wires all xnest subsystems into server lifecycle.
- **Risks:** Global mode flip `xnestDoFullGeneration = xnestFullGeneration` changes resource lifecycle across generations.
- **Study notes:** Start here when mapping full control flow.

## `sources/graphics/xserver/hw/xnest/Init.h`
- **Purpose:** Export generation-mode global.
- **Key symbols/config:** `extern Bool xnestDoFullGeneration`.
- **Dependencies:** X11 `Bool`.
- **Integration role:** Lets other modules guard full-generation-only behavior.
- **Risks:** Global mutable toggle can create phase bugs.
- **Study notes:** Used heavily in display open/close behavior.

## `sources/graphics/xserver/hw/xnest/Keyboard.c`
- **Purpose:** Initialize keyboard device mapping/XKB and forward bell/control/state sync.
- **Key symbols/config:** `xnestKeyboardProc`, `xnestUpdateModifierState`, `xnestBell`, `DDXRingBell`.
- **Dependencies:** Xlib/XKB APIs, server input/XKB internals, event queue helper.
- **Integration role:** Converts host keymap/modifier state into nested server keyboard behavior.
- **Risks:** Potential off-by-one in `for (i = 0; i <= nmap; i++) map[i] = i;`; complex XKB fallback paths.
- **Study notes:** Modifier reconciliation logic is critical for stuck-modifier bugs.

## `sources/graphics/xserver/hw/xnest/Keyboard.h`
- **Purpose:** Keyboard interface and event mask definition.
- **Key symbols/config:** `XNEST_KEYBOARD_EVENT_MASK`, `xnestKeyboardDevice`, proc prototypes.
- **Dependencies:** Core input types.
- **Integration role:** Shared contract for event selection and keyboard operations.
- **Risks:** Event mask composition affects focus/key behavior.
- **Study notes:** Pair with `Pointer.h` to understand total selected event mask.

## `sources/graphics/xserver/hw/xnest/Pixmap.c`
- **Purpose:** Create/destroy/reshape pixmaps and convert bitmaps to regions.
- **Key symbols/config:** `xnestCreatePixmap`, `xnestDestroyPixmap`, `xnestModifyPixmapHeader`, `xnestPixmapToRegion`, `xnestPixmapPrivateKeyRec`.
- **Dependencies:** Xlib pixmap/image APIs, MI pixmap header helper, region APIs.
- **Integration role:** Provides pixmap backing for draw operations and shape/clip conversion.
- **Risks:** Manual pixmap lifetime + `refcnt` handling; `PixmapBytePad(width, depth)` assumptions.
- **Study notes:** `xnestPixmapToRegion` is used by clip handling in `GC.c`.

## `sources/graphics/xserver/hw/xnest/Pointer.c`
- **Purpose:** Initialize pointer device mapping/labels and apply pointer control to host.
- **Key symbols/config:** `xnestPointerProc`, `xnestChangePointerControl`, `xnestPointerDevice`.
- **Dependencies:** Xlib pointer APIs, XI property atoms, server pointer init helpers.
- **Integration role:** Enables mouse button/motion event forwarding and acceleration sync.
- **Risks:** Same potential off-by-one pattern (`i <= nmap`) when normalizing map.
- **Study notes:** Device ON/OFF toggles shared `xnestEventMask` like keyboard path.

## `sources/graphics/xserver/hw/xnest/Pointer.h`
- **Purpose:** Pointer interface and event mask constants.
- **Key symbols/config:** `MAXBUTTONS`, `XNEST_POINTER_EVENT_MASK`.
- **Dependencies:** Input core types.
- **Integration role:** Used for event subscription and pointer proc wiring.
- **Risks:** Large `MAXBUTTONS` helps compatibility but needs careful bounds use.
- **Study notes:** Combined with keyboard mask to form per-window `XSelectInput` mask.

## `sources/graphics/xserver/hw/xnest/Screen.c`
- **Purpose:** Build nested `Screen` objects, wire all per-screen ops, create top-level host windows.
- **Key symbols/config:** `xnestOpenScreen`, `xnestCloseScreen`, `xnestDefaultWindows`, `xnestScreenSaverWindows`, shape/cursor/saver helpers.
- **Dependencies:** MI screen init, DIX private keys, all subsystems (window/gc/pixmap/font/color/cursor/events/visual).
- **Integration role:** Central integration hub mapping server screen API to xnest backend implementations.
- **Risks:** Visual de-dup loop uses `break` on duplicate, potentially truncating processing; heavy manual memory/free paths.
- **Study notes:** Most important file for architectural understanding after `Init.c`.

## `sources/graphics/xserver/hw/xnest/Screen.h`
- **Purpose:** Screen module interface and root window arrays.
- **Key symbols/config:** `xnestDefaultWindows`, `xnestScreenSaverWindows`, `xnestScreen`, open/close prototypes.
- **Dependencies:** X11 types.
- **Integration role:** Cross-module access to host windows per screen.
- **Risks:** Global arrays depend on `MAXSCREENS` and consistent `myNum` indexing.
- **Study notes:** Used in input/event/color/window code paths.

## `sources/graphics/xserver/hw/xnest/Visual.c`
- **Purpose:** Map server visuals/IDs to host visuals and default colormap lookup.
- **Key symbols/config:** `xnestVisual`, `xnestVisualFromID`, `xnestDefaultVisualColormap`.
- **Dependencies:** Visual tables prepared in `Display.c`/`Screen.c`.
- **Integration role:** Critical adapter for window/colormap creation and rendering assumptions.
- **Risks:** Matching by many fields assumes stable host visual descriptors.
- **Study notes:** Use when debugging visual/class/depth mismatch failures.

## `sources/graphics/xserver/hw/xnest/Visual.h`
- **Purpose:** Visual mapping API and default visual macro.
- **Key symbols/config:** `xnestDefaultVisual(pScreen)` macro.
- **Dependencies:** X11 visual types.
- **Integration role:** Common utility used by display/color/cursor/gc/window code.
- **Risks:** Macro hides lookup cost and potential NULL returns.
- **Study notes:** Ensure callers can tolerate missing visual mapping.

## `sources/graphics/xserver/hw/xnest/Window.c`
- **Purpose:** Create/configure/map/unmap/destroy host windows for server windows; shape and exposure mediation.
- **Key symbols/config:** `xnestCreateWindow`, `xnestConfigureWindow`, `xnestChangeWindowAttributes`, `xnestWindowExposures`, `xnestShapeWindow`, `xnestWindowPtr`.
- **Dependencies:** Xlib window/shape APIs, colormap/resource lookup, region APIs, events marker `ProcessedExpose`.
- **Integration role:** Main window-management bridge; keeps host stacking/shape/colormap behavior aligned with nested server.
- **Risks:** Complex stacking/shape synchronization and sibling tracking; empty `xnestCopyWindow` may leave optimization gaps.
- **Study notes:** Cross-read with `Events.c` exposure collection logic.

## `sources/graphics/xserver/hw/xnest/XNCursor.h`
- **Purpose:** Cursor private storage and cursor hook declarations.
- **Key symbols/config:** `xnestPrivCursor`, screen private keys, accessor macros, `xnestCursorFuncRec`.
- **Dependencies:** MI pointer sprite APIs and DIX screen-private APIs.
- **Integration role:** Enables per-screen cursor object mapping and wrapped sprite funcs.
- **Risks:** Macro-based private access assumes initialization always happened.
- **Study notes:** Required context for `Cursor.c` + cursor override in `Screen.c`.

## `sources/graphics/xserver/hw/xnest/XNFont.h`
- **Purpose:** Font private data macros and realize/unrealize declarations.
- **Key symbols/config:** `xnestPrivFont`, `xnestFontPrivateIndex`, `xnestFontStruct`, `xnestFont`.
- **Dependencies:** Font private API (`FontGetPrivate`), Xlib `XFontStruct`.
- **Integration role:** Allows GC text ops to resolve host font IDs.
- **Risks:** Invalid private index usage would crash macro dereference.
- **Study notes:** Validate index allocation in `Init.c` before any font usage.

## `sources/graphics/xserver/hw/xnest/XNGC.h`
- **Purpose:** GC private wrapper definitions and GC lifecycle API.
- **Key symbols/config:** `xnestPrivGC`, `xnestGCPrivateKeyRec`, `xnestGC(pGC)` macro.
- **Dependencies:** GC struct/privates headers, Xlib GC type aliasing.
- **Integration role:** Used by `GC.c` and `GCOps.c` to access host GC handle.
- **Risks:** Includes `include/gcstruct.h` path coupling could be fragile across tree layout changes.
- **Study notes:** Check include path assumptions in build system.

## `sources/graphics/xserver/hw/xnest/XNPixmap.h`
- **Purpose:** Pixmap private wrapper and pixmap API declarations.
- **Key symbols/config:** `xnestPrivPixmap`, `xnestPixmapPrivateKeyRec`, `xnestPixmap`, `xnestSharePixmap`.
- **Dependencies:** DIX private lookup, region/pixmap types.
- **Integration role:** Access host pixmap IDs from server pixmaps.
- **Risks:** `xnestSharePixmap` macro only bumps refcount; caller must manage release discipline.
- **Study notes:** Pair with destroy semantics in `Pixmap.c`.

## `sources/graphics/xserver/hw/xnest/XNWindow.h`
- **Purpose:** Window private state layout, helper macros, window API declarations.
- **Key symbols/config:** `xnestPrivWin`, parent/sibling macros, `CWParent` aliasing (`CWSibling`), `CWStackingOrder` aliasing.
- **Dependencies:** DIX private APIs, `xnestDefaultWindows`.
- **Integration role:** Core mapping from server `WindowPtr` to host `Window`.
- **Risks:** Bitmask alias macros are non-obvious and easy to misuse.
- **Study notes:** Essential for following stack/order and reparent code in `Window.c`.

## `sources/graphics/xserver/hw/xnest/Xnest.h`
- **Purpose:** Xlib/X server type-compatibility shim, especially for `_XSERVER64`.
- **Key symbols/config:** Temporary redefinitions of XID-related types and Xlib `GC` aliasing.
- **Dependencies:** Xlib, Xutil, shape extension headers.
- **Integration role:** Allows compiling xnest against environments with 64-bit Xlib vs 32-bit server internals.
- **Risks:** Macro/type remapping is brittle and affects many translation units.
- **Study notes:** Critical preprocessor contract; include ordering matters.

## `sources/graphics/xserver/hw/xnest/icon`
- **Purpose:** Static 32x32 monochrome bitmap used as window icon.
- **Key symbols/config:** `icon_width`, `icon_height`, `icon_bits[]`.
- **Dependencies:** Consumed by `Display.c` via `XCreateBitmapFromData`.
- **Integration role:** Cosmetic host window metadata.
- **Risks:** None beyond static data size consistency.
- **Study notes:** Not logic-bearing.

## `sources/graphics/xserver/hw/xnest/meson.build`
- **Purpose:** Build/install recipe for Xnest binary and man page.
- **Key symbols/config:** `srcs` list, executable `Xnest`, dependencies (`common_dep`, `xnest_dep`), linked libs, `-DHAVE_XNEST_CONFIG_H`.
- **Dependencies:** Meson project-level variables/libs; includes `../../mi/miinitext.*`.
- **Integration role:** Defines compilation unit boundaries and linkage against xserver internals.
- **Risks:** Build breakage if source/header lists drift from code.
- **Study notes:** Good map of module composition.

## `sources/graphics/xserver/hw/xnest/screensaver`
- **Purpose:** Static 256x256 bitmap pattern for software screensaver window background.
- **Key symbols/config:** `screensaver_width`, `screensaver_height`, `screensaver_bits[]`.
- **Dependencies:** Used in `Display.c` with `XCreatePixmapFromBitmapData`.
- **Integration role:** Visual asset for `xnestScreenSaverWindows`.
- **Risks:** Large static blob; low maintainability.
- **Study notes:** Data-only artifact.

## `sources/graphics/xserver/hw/xnest/xnest-config.h`
- **Purpose:** Local config shim for xnest build.
- **Key symbols/config:** Includes `dix-config.h`, `xkb-config.h`; `#undef MITSHM`.
- **Dependencies:** X server generated/config headers.
- **Integration role:** Central compile-time feature toggles for xnest modules.
- **Risks:** Forcing `MITSHM` off may affect performance/feature expectations.
- **Study notes:** Check against project-wide config policy when investigating feature differences.

