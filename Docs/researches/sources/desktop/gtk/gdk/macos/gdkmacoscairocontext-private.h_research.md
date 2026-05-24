# Research: sources/desktop/gtk/gdk/macos/gdkmacoscairocontext-private.h

Source group: `group-010472-f86db9b72189`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Research Notes — group-010472-f86db9b72189

### FILE: `sources/desktop/gtk/gdk/macos/GdkMacosBaseView.c`
- **Purpose:** Base `NSView` + `NSTextInputClient` bridge for macOS event/input behavior used by GDK surfaces.
- **Important symbols/config:** `trackingArea`, `markedRange`, `selectedRange`; text-input data keys (`TIC_*`, `GIC_*`); many selector handlers set `GIC_FILTER_KEY` to `PASSTHRU`/`FILTERED`; `setInputArea()` rebuilds tracking rect.
- **Dependencies:** `GdkMacosWindow`, `GdkMacosSurface`, `GdkMacosDisplay`, GLib object data APIs, Cairo rect/region, AppKit text input APIs.
- **Integration role:** Converts Cocoa IME/key command callbacks into per-surface state for GTK IM context, provides cursor rect for candidate windows, and synthesizes null key events for mouse-driven text changes.
- **Risks:** Heavy reliance on `g_object_set_data()` string keys (type safety/lifetime hazards), use of dynamic `performSelector:`, and control-character filtering may mis-handle edge IME cases.
- **Study notes:** Track lifecycle of `TIC_IN_KEY_DOWN`, `TIC_INSERT_TEXT`, and how higher layers consume them in key translation/IM pipeline.

### FILE: `sources/desktop/gtk/gdk/macos/GdkMacosBaseView.h`
- **Purpose:** Declares the common view abstraction for macOS backend views.
- **Important symbols/config:** `GDK_IS_MACOS_BASE_VIEW`; ivars for tracking area, shadow invalidation, marked/selected ranges; methods for surface/display lookup and input/opaque region updates.
- **Dependencies:** AppKit/Foundation, GDK, macOS display/surface headers.
- **Integration role:** Contract used by `GdkMacosView` and `GdkMacosWindow` for text input and pointer tracking.
- **Risks:** Public ivar-style Objective-C interface can encourage tight coupling with subclasses.
- **Study notes:** Compare subclass behavior (`GdkMacosView`) for rendering-specific overrides.

### FILE: `sources/desktop/gtk/gdk/macos/GdkMacosLayer.c`
- **Purpose:** Custom `CALayer` that partitions content into tiles and updates only damaged regions from an `IOSurface`.
- **Important symbols/config:** `TILE_MAX_SIZE=128`, `TILE_EDGE_MAX_SIZE=512`; `TileInfo`, `Tiler`; `_layoutInvalid`, `_opaqueRegion`, `_isFlipped`; damage overlap checks in `swapBuffer`.
- **Dependencies:** CoreAnimation, Cairo regions, GLib arrays, `GdkMacosBuffer`, `GdkMacosTile`.
- **Integration role:** Core compositor for Cairo path: maps one buffer to many sublayers, reducing full-layer churn and enabling opaque/transparent split.
- **Risks:** Tile reuse heuristic matches only opacity class and sequence; stale layout/ordering bugs are possible on complex region changes.
- **Study notes:** Validate tiler behavior on degenerate/large regions and high-DPI scaling paths (`cr_area_scaled`).

### FILE: `sources/desktop/gtk/gdk/macos/GdkMacosLayer.h`
- **Purpose:** Declares tiled compositor layer API.
- **Important symbols/config:** State bits (`_opaque`, `_layoutInvalid`, `_inSwapBuffer`, `_isFlipped`), tile array, opaque region.
- **Dependencies:** QuartzCore, IOSurface, Cairo, GLib, `gdkmacosbuffer-private.h`.
- **Integration role:** API entry points `setOpaqueRegion()` and `swapBuffer()` used by `GdkMacosView`/Cairo context.
- **Risks:** Header exposes internal mutable state layout; ABI-sensitive if consumed broadly.
- **Study notes:** Confirm ownership rules for `_opaqueRegion` and `_tiles` in lifecycle paths.

### FILE: `sources/desktop/gtk/gdk/macos/GdkMacosTile.c`
- **Purpose:** Minimal per-tile layer that swaps buffer reference and texture rect.
- **Important symbols/config:** Asynchronous drawing enabled; `swapBuffer()` uses `setContentsChanged` fast-path when IOSurface unchanged.
- **Dependencies:** AppKit, QuartzCore, `GdkMacosTile.h`.
- **Integration role:** Leaf layer primitive used by `GdkMacosLayer`.
- **Risks:** Relies on private/protocol method support (`CanSetContentsChanged`) from layer implementation.
- **Study notes:** Useful hotspot for profiling contentsRect churn.

### FILE: `sources/desktop/gtk/gdk/macos/GdkMacosTile.h`
- **Purpose:** Declares tile layer and optional `setContentsChanged` protocol.
- **Important symbols/config:** `CanSetContentsChanged`; `swapBuffer(IOSurfaceRef, CGRect)`.
- **Dependencies:** QuartzCore, macOS buffer private header.
- **Integration role:** Internal rendering primitive; no public GDK API.
- **Risks:** Protocol is unofficial/fragile across OS changes.
- **Study notes:** Check runtime selector availability on target macOS versions.

### FILE: `sources/desktop/gtk/gdk/macos/GdkMacosView.c`
- **Purpose:** Rendering-focused view subclass over `GdkMacosBaseView`.
- **Important symbols/config:** `isFlipped=YES`, `_nextFrameDirty`; `mouseDown` “shadow click-through quirk”; no-op for non-`GdkMacosLayer` (Metal/Vulkan path).
- **Dependencies:** `GdkMacosLayer`, `GdkMacosWindow`, optional `CAMetalLayer`.
- **Integration role:** Connects content view frame/opaque region/buffer swaps to layer backend.
- **Risks:** Divergent behavior between CALayer and Metal layer paths can hide bugs.
- **Study notes:** Verify `_nextFrameDirty` sequencing with resize + first frame.

### FILE: `sources/desktop/gtk/gdk/macos/GdkMacosView.h`
- **Purpose:** Declares concrete drawable view subclass.
- **Important symbols/config:** `_nextFrameDirty` flag; methods for opaque region and swap.
- **Dependencies:** Cairo, base view, buffer private API.
- **Integration role:** Content view class used by `GdkMacosWindow`.
- **Risks:** `_nextFrame` ivar exists but not used in shown code (possible dead state).
- **Study notes:** Search for external users of `_nextFrame`.

### FILE: `sources/desktop/gtk/gdk/macos/GdkMacosWindow.c`
- **Purpose:** `NSWindow` subclass bridging Cocoa windowing, movement/resizing, DnD, fullscreen, and surface state to GDK.
- **Important symbols/config:** Static `contentViewClass`; flags for manual move/resize/fullscreen transitions; toolbar/button visibility via `showButtonCount`; delegate callbacks synthesize GDK state/events.
- **Dependencies:** MacOS display/surface/toplevel/popup/drag/drop/pasteboard internals; AppKit delegate + dragging protocols.
- **Integration role:** Central native window object backing each `GdkMacosSurface`; coordinates focus, visibility, configure events, manual geometry ops, and DnD callbacks.
- **Risks:** Large state machine with many boolean flags; easy to desync move/resize/focus states, especially around fullscreen transitions and event routing.
- **Study notes:** Build a state-transition map for `inMove`, `inManualMove`, `inManualResize`, `inFullscreenTransition`, and interaction with `sendEvent:`.

### FILE: `sources/desktop/gtk/gdk/macos/GdkMacosWindow.h`
- **Purpose:** Declares window subclass interface and mutable state fields.
- **Important symbols/config:** Manual resize metadata (`initialResizeLocation`, `resizeEdge`), fullscreen and button count flags, content view class override API.
- **Dependencies:** AppKit/Foundation/IOSurface/GDK headers.
- **Integration role:** Used by surfaces/display code to invoke native behaviors.
- **Risks:** Many flags are public to implementation unit; correctness depends on disciplined transitions.
- **Study notes:** Cross-check all write sites for each flag.

### FILE: `sources/desktop/gtk/gdk/macos/gdkdisplaylinksource.c`
- **Purpose:** GLib `GSource` wrapper around `CVDisplayLink` for frame scheduling.
- **Important symbols/config:** `needs_dispatch`, `presentation_time`, `refresh_rate`, `refresh_interval`; posts `NSEventTypeApplicationDefined` to wake loop; deprecated API guarded with ignore deprecations.
- **Dependencies:** CoreVideo, mach timebase conversion, AppKit event posting, GDK event subtype constants.
- **Integration role:** Provides frame clock timing per monitor for render loop synchronization.
- **Risks:** Uses deprecated CVDisplayLink (macOS 15+ deprecation), cross-thread flag updates via volatile/atomics are minimal; wakeup strategy tied to AppKit loop assumptions.
- **Study notes:** Candidate future migration point (e.g., modern display timing API).

### FILE: `sources/desktop/gtk/gdk/macos/gdkdisplaylinksource.h`
- **Purpose:** Declares display-link source struct/API.
- **Important symbols/config:** Embedded `GSource`, `display_link`, pause bit, volatile timing/dispatch fields.
- **Dependencies:** GLib, QuartzCore/CoreVideo types.
- **Integration role:** Internal timing primitive used by backend frame clock code.
- **Risks:** Struct is exposed in header; any external misuse can break invariants.
- **Study notes:** Ensure only backend internals allocate/manipulate this type.

### FILE: `sources/desktop/gtk/gdk/macos/gdkmacos.h`
- **Purpose:** Public umbrella header for macOS GDK backend API types.
- **Important symbols/config:** `__GDKMACOS_H_INSIDE__` include guard convention.
- **Dependencies:** core GDK and public macOS backend headers.
- **Integration role:** Single include for users building against macOS backend types.
- **Risks:** None notable; standard aggregation point.
- **Study notes:** Useful boundary between public and private backend APIs.

### FILE: `sources/desktop/gtk/gdk/macos/gdkmacosbuffer-private.h`
- **Purpose:** Private API for IOSurface-backed buffer object.
- **Important symbols/config:** creation parameters (size, scale, pixel format args), lock/read-lock APIs, damage and flipped flags.
- **Dependencies:** CoreGraphics/Foundation/IOSurface, Cairo, GObject.
- **Integration role:** Shared pixel storage for renderers (`Cairo`, potentially GL paths) and layer swap logic.
- **Risks:** Lock ordering and caller discipline required; private API easy to misuse.
- **Study notes:** Trace lock/unlock pairing across all render backends.

### FILE: `sources/desktop/gtk/gdk/macos/gdkmacosbuffer.c`
- **Purpose:** Implements IOSurface allocation, damage tracking, lock semantics, and metadata access.
- **Important symbols/config:** `create_surface()` sets BGRA format and aligned row/alloc sizes; `lock_count` hard assertions; damage clipped to buffer bounds.
- **Dependencies:** IOSurface, CoreFoundation dictionaries, GObject, Cairo regions.
- **Integration role:** Low-level memory container powering swap-buffer pipeline.
- **Risks:** Dispose while locked triggers critical; no multi-lock support (strict single lock); assumes 4-byte pixel copies in copy paths elsewhere.
- **Study notes:** Validate damage nullability handling (`cairo_region_copy(damage)`) expectations from callers.

### FILE: `sources/desktop/gtk/gdk/macos/gdkmacoscairocontext-private.h`
- **Purpose:** Private type declaration for macOS Cairo draw context subclass.
- **Important symbols/config:** Type macros and `get_type`.
- **Dependencies:** `gdkcairocontextprivate.h`.
- **Integration role:** Allows display class to instantiate macOS-specific Cairo context.
- **Risks:** Minimal.
- **Study notes:** Pair with implementation for frame lifecycle hooks.

### FILE: `sources/desktop/gtk/gdk/macos/gdkmacoscairocontext.c`
- **Purpose:** Implements Cairo rendering path to IOSurface-backed buffers and layer attachment.
- **Important symbols/config:** `begin_frame/end_frame`; creates `cairo_image_surface_create_for_data`; clips to damage; clears for non-opaque windows; copies unchanged regions from previous front buffer.
- **Dependencies:** Cairo, CATransaction, `GdkMacosBuffer`, `GdkMacosLayer`, `GdkMacosSurface`.
- **Integration role:** Software-render path that feeds `GdkMacosLayer` tile compositor.
- **Risks:** Region-copy correctness is critical; assumes ARGB32 4-byte pixels; front/back buffer sync bugs can cause stale artifacts.
- **Study notes:** Inspect `_gdk_macos_surface_swap_buffers()` behavior to confirm damage propagation contract.

### FILE: `sources/desktop/gtk/gdk/macos/gdkmacosclipboard-private.h`
- **Purpose:** Private clipboard type and helper declarations.
- **Important symbols/config:** constructor and external-modification check API.
- **Dependencies:** AppKit, clipboard/pasteboard display internals.
- **Integration role:** Backend-specific clipboard bridge around `NSPasteboard`.
- **Risks:** None in header.
- **Study notes:** Follow polling trigger points in display sorting path.

### FILE: `sources/desktop/gtk/gdk/macos/gdkmacosclipboard.c`
- **Purpose:** Implements `GdkClipboard` backend using macOS pasteboard.
- **Important symbols/config:** `last_change_count` tracking; `claim()` pushes local provider to pasteboard; async read delegated to pasteboard helpers.
- **Dependencies:** `NSPasteboard`, `GdkMacosPasteboardItem`, GDK clipboard/content APIs.
- **Integration role:** Synchronizes GTK clipboard ownership/content with system clipboard.
- **Risks:** External changes detected opportunistically (not continuously); timing windows may miss immediate updates until certain display activity.
- **Study notes:** Understand `_gdk_macos_clipboard_check_externally_modified()` call frequency.

### FILE: `sources/desktop/gtk/gdk/macos/gdkmacoscursor-private.h`
- **Purpose:** Private declaration for converting `GdkCursor` to `NSCursor`.
- **Important symbols/config:** `_gdk_macos_cursor_get_ns_cursor`.
- **Dependencies:** AppKit, GDK cursor types.
- **Integration role:** Shared helper for device cursor updates and drag cursor updates.
- **Risks:** None directly.
- **Study notes:** Implementation uses private selectors; see next file.

### FILE: `sources/desktop/gtk/gdk/macos/gdkmacoscursor.c`
- **Purpose:** Maps named/custom GDK cursors to macOS `NSCursor`, including undocumented core cursor types.
- **Important symbols/config:** `gdkCoreCursor` overrides `_coreCursorType`; mapping table `cursors_by_name`; blank cursor and texture-based cursor construction.
- **Dependencies:** AppKit private behaviors, GDK texture downloader.
- **Integration role:** Cursor fidelity layer for pointer UX and DnD feedback.
- **Risks:** Uses private/undocumented selectors and cursor types (`_windowResize...`, `_coreCursorType`), potentially brittle across macOS releases/App Store policies.
- **Study notes:** High-risk portability point; monitor OS regressions here first for cursor issues.

### FILE: `sources/desktop/gtk/gdk/macos/gdkmacosdevice-private.h`
- **Purpose:** Private helper for device state query.
- **Important symbols/config:** `gdk_macos_device_query_state`.
- **Dependencies:** GDK device/surface internals.
- **Integration role:** Shared pointer state utility.
- **Risks:** None in header.
- **Study notes:** Compare with public `surface_at_position` behavior.

### FILE: `sources/desktop/gtk/gdk/macos/gdkmacosdevice.c`
- **Purpose:** Implements `GdkDevice` backend hooks for cursor setting, pointer location, and grabs.
- **Important symbols/config:** `set_surface_cursor`, `surface_at_position`, no-op successful `grab`, `ungrab` serial reset/update, axis initialization X/Y.
- **Dependencies:** Display/surface/cursor helpers, GDK grab internals.
- **Integration role:** Device abstraction glue between GDK input model and macOS pointer state.
- **Risks:** Grab behavior is simplified (no real desktop-wide grab); consumers expecting strict grab semantics may observe differences.
- **Study notes:** Correlate with grab-breaking logic in display translate layer.

### FILE: `sources/desktop/gtk/gdk/macos/gdkmacosdevice.h`
- **Purpose:** Public type declaration for macOS device backend class.
- **Important symbols/config:** include restrictions via `__GDKMACOS_H_INSIDE__`/`GTK_COMPILATION`.
- **Dependencies:** GDK public headers.
- **Integration role:** Exposes type for backend-aware code.
- **Risks:** Minimal.
- **Study notes:** Mostly boilerplate public API wrapper.

### FILE: `sources/desktop/gtk/gdk/macos/gdkmacosdisplay-feedback.c`
- **Purpose:** Registers system notifications for monitor/settings changes.
- **Important symbols/config:** observers for `NSApplicationDidChangeScreenParametersNotification` and `NSUserDefaultsDidChangeNotification`.
- **Dependencies:** CFNotificationCenter, display/surface internals.
- **Integration role:** Triggers monitor reload and settings reload; propagates monitor-change updates to all surfaces.
- **Risks:** `destroy` removes from distributed center with possibly mismatched center/name pairing for first observer; worth verifying symmetry.
- **Study notes:** Audit observer add/remove correctness and notification centers used.

### FILE: `sources/desktop/gtk/gdk/macos/gdkmacosdisplay-private.h`
- **Purpose:** Central private interface/state for macOS display backend.
- **Important symbols/config:** text-input key constants (`TIC_*`, `GIC_*`), display bounds fields, monitor/surface queues, active drag/drop hash tables, many backend-private APIs.
- **Dependencies:** AppKit, GDK private display APIs, keymap/surface types.
- **Integration role:** Core contract connecting event translation, monitor/layout logic, input mapping, DnD, and surface management.
- **Risks:** Broad surface area; any invariant break (queue membership, keyboard surface, coordinate bounds) can cascade widely.
- **Study notes:** Treat this as primary map when tracing cross-file interactions.

### FILE: `sources/desktop/gtk/gdk/macos/gdkmacosdisplay-settings.c`
- **Purpose:** Loads macOS user/defaults/accessibility settings and exposes them via GDK setting keys.
- **Important symbols/config:** cached `GdkMacosSettings`; keys like `gtk-xft-dpi`, `gtk-double-click-time`, `gtk-interface-reduced-motion`, `gtk-font-name`.
- **Dependencies:** `NSUserDefaults`, `NSWorkspace`, GDK setting change notification.
- **Integration role:** Supplies desktop settings values and emits `gdk_display_setting_changed()` on changes.
- **Risks:** Uses static global cache shared across display instance(s); assumptions okay now because backend appears singleton, but non-reentrant design.
- **Study notes:** Check semantic mapping accuracy (e.g., font size choice comments indicate approximation).

### FILE: `sources/desktop/gtk/gdk/macos/gdkmacosdisplay-translate.c`
- **Purpose:** Main event translation engine from `NSEvent` to `GdkEvent`.
- **Important symbols/config:** resize suppression (`GDK_LION_RESIZE`), modifier/button mapping helpers, grab-aware surface resolution, gesture/scroll translation, native button/titlebar suppression, manual move/resize bypass.
- **Dependencies:** `GdkMacosWindow`, base view, keymap/seat/surface/display internals, AppKit events.
- **Integration role:** Central correctness point for input behavior, focus/grab semantics, enter/leave synthesis, and window activation quirks.
- **Risks:** High complexity and many special cases; fragile around coordinate transforms, grabs, and OS edge events. Static state in pinch conversion can couple concurrent gesture sequences.
- **Study notes:** Build targeted tests for titlebar clicks, shadow click-through, owner-events grabs, precise scroll stop events, and IME-related key path.

### FILE: `sources/desktop/gtk/gdk/macos/gdkmacosdisplay-wm.c`
- **Purpose:** Window-placement policy helper for top-level surfaces.
- **Important symbols/config:** warp offsets (`15x15`), parent-centered placement, monitor clamping, collision avoidance with existing origins.
- **Dependencies:** display/monitor/surface/toplevel internals, NSEvent mouse location.
- **Integration role:** Chooses initial/derived positions to avoid unusable placement and stacking overlaps.
- **Risks:** Collision strategy is simple and may still cluster windows in dense scenarios.
- **Study notes:** Confirm behavior with multi-monitor negative coordinates and very large windows.

### FILE: `sources/desktop/gtk/gdk/macos/gdkmacosdisplay.c`
- **Purpose:** Implements `GdkDisplay` backend object lifecycle, event pump, monitor management, surface ordering, drag/drop registries, serial generation.
- **Important symbols/config:** singleton-like open guard (`static self`), global event source and `event_map` (size 10), monitor bounds conversion, `main_surfaces`/`sorted_surfaces` queues, clipboard polling on sorting rebuild.
- **Dependencies:** AppKit, event source, monitor/seat/keymap/clipboard/renderer backends, GDK private display/event APIs.
- **Integration role:** Backend orchestrator tying together initialization, queueing translated events, focus/main tracking, coordinate conversion, and per-display services.
- **Risks:** Singleton and global state reduce extensibility; bounded event map may drop correlations under bursty loads; queue/state invalidation bugs can affect focus/input routing.
- **Study notes:** Key file for end-to-end tracing of event flow (`_get_pending` -> translate -> queue -> mapping).

### FILE: `sources/desktop/gtk/gdk/macos/gdkmacosdisplay.h`
- **Purpose:** Public macOS display type declaration.
- **Important symbols/config:** public aliasing behavior (`typedef GdkDisplay GdkMacosDisplay` outside GTK compilation).
- **Dependencies:** GDK public API.
- **Integration role:** Public entry point type for macOS backend display.
- **Risks:** Minimal.
- **Study notes:** Mostly type plumbing.

### FILE: `sources/desktop/gtk/gdk/macos/gdkmacosdrag-private.h`
- **Purpose:** Private drag object declaration and helpers.
- **Important symbols/config:** drag surface/cursor/hotspot/start/last position fields, action mapping helpers.
- **Dependencies:** `gdkdragprivate.h`, drag surface private header.
- **Integration role:** Internal state carrier for source-side DnD on macOS.
- **Risks:** State flags (`did_update`, `cancelled`) can drift if callbacks reorder.
- **Study notes:** Verify all state mutations across session lifecycle callbacks in window class.

### FILE: `sources/desktop/gtk/gdk/macos/gdkmacosdrag.c`
- **Purpose:** Implements source-side DnD behavior, cursor updates, and cancel animation.
- **Important symbols/config:** zoomback animation (`ANIM_TIME=500000`, ease-out cubic), begin session with `GdkMacosPasteboardItem`, action selection logic based on modifiers/buttons.
- **Dependencies:** drag surface, display drag registry, cursor helper, GDK drag internals, AppKit dragging session.
- **Integration role:** Bridges GTK drag model to `NSDraggingSession` and provides UX polish on canceled drops.
- **Risks:** Timing/resource ownership around drop_done/cancel/animation is subtle; cursor updates depend on unsupported cursor mappings.
- **Study notes:** Confirm refcount lifecycle in success/failure completion paths.

### FILE: `sources/desktop/gtk/gdk/macos/gdkmacosdragsurface-private.h`
- **Purpose:** Private declaration for temporary drag icon surface type.
- **Important symbols/config:** type macros and constructor `_gdk_macos_drag_surface_new`.
- **Dependencies:** macOS surface private base.
- **Integration role:** Dedicated surface type for drag visuals.
- **Risks:** None in header.
- **Study notes:** Implementation sets borderless high-level always-on-top window.

### FILE: `sources/desktop/gtk/gdk/macos/gdkmacosdragsurface.c`
- **Purpose:** Implements `GdkDragSurface` on top of `GdkMacosSurface`.
- **Important symbols/config:** `present()` does move/resize/show; constructed borderless transparent `GdkMacosWindow` at `NSStatusWindowLevel`, ignores mouse events, uses idle frame clock.
- **Dependencies:** drag surface interface, display coord conversion, macOS window/surface utils.
- **Integration role:** Visual carrier for drag icon snapshot and movement.
- **Risks:** Level and non-interactive window behavior may vary with Mission Control/spaces; potential z-order edge cases.
- **Study notes:** Check behavior across multiple monitors and scale factors.

### FILE: `sources/desktop/gtk/gdk/macos/gdkmacosdrop-private.h`
- **Purpose:** Private declaration for destination-side drop object.
- **Important symbols/config:** tracks `pasteboard`, `all_actions`, `preferred_action`, `finish_action`.
- **Dependencies:** AppKit dragging info, GDK drop internals, surface private header.
- **Integration role:** State object used during drop enter/update/perform lifecycle.
- **Risks:** None in header.
- **Study notes:** Ensure action fields are updated before operation queries.

### FILE: `sources/desktop/gtk/gdk/macos/gdkmacosdrop.c`
- **Purpose:** Implements destination-side DnD (status, data reads, finish, action mapping).
- **Important symbols/config:** `_update_actions()` maps `NSDragOperation` to GDK actions; `_operation()` picks preferred action order (link > move > copy).
- **Dependencies:** pasteboard read helpers, display drag registry, clipboard/drop internals.
- **Integration role:** Receives drag data from system pasteboard and feeds GTK drop pipeline.
- **Risks:** Preferred-action priority may not match all app expectations; finish action must be set by consumer to return success semantics.
- **Study notes:** Trace finish_action consumption in caller path (`performDragOperation` in window class).

### FILE: `sources/desktop/gtk/gdk/macos/gdkmacoseventsource-private.h`
- **Purpose:** Private API for macOS event source feeding GDK main loop.
- **Important symbols/config:** `GdkMacosEventSubType` includes `GDK_MACOS_EVENT_SUBTYPE_EVENTLOOP`; pending/get/check functions.
- **Dependencies:** AppKit, macOS display type.
- **Integration role:** Entry point used by display queueing and display-link wakeups.
- **Risks:** Event subtype namespace must stay consistent with posted synthetic events.
- **Study notes:** Pair with event-source implementation file (not included here) to understand runloop integration and wake policy.

