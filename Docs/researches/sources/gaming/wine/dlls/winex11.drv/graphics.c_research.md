# Research: sources/gaming/wine/dlls/winex11.drv/graphics.c

Source group: `group-019765-e8c3e872e375`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/winex11.drv/graphics.c`

- **Purpose**
  - Implements core GDI drawing operations for Wine’s X11 driver: lines, arcs/chords/pies, ellipse/rectangle/round-rect, polygons/poly-polygons/poly-polylines, path stroke/fill, region paint, set-pixel, flood-fill, and gradient-fill.
  - Translates Win32 DC semantics (ROP2, brush/pen styles, mapping modes, clipping, RTL layout) into Xlib GC operations and draw calls.

- **Important symbols / configuration**
  - `X11DRV_XROPfunction[16]`: Win32 R2 raster op to X11 `GX*` mapping.
  - `get_device_rect()`: LP->DP transform + RTL mirroring correction.
  - `X11DRV_GetRegionData()`: converts Win32 region rects into `XRectangle` list, clamps to `short` limits.
  - `update_x11_clipping()`, `X11DRV_SetDeviceClipping()`, `add_extra_clipping_region()`/`restore_clipping_region()`: clip management bridge.
  - `X11DRV_SetupGCForPatBlt()`, `X11DRV_SetupGCForPen()`: central GC state programming (function, colors, fill style, dash/cap/join).
  - `x11drv_stroke_and_fill_path()`: shared implementation for `FillPath`, `StrokePath`, `StrokeAndFillPath`.
  - `X11DRV_GradientFill()`: native horizontal/vertical gradients for depth > 16; fallback to next physdev otherwise.
  - `init_icm_profile()`: pulls `_ICC_PROFILE` from X root window, writes hashed `.icm` file, updates `HKLM\...\ICM\mntr`.

- **Dependencies**
  - Heavy Xlib usage (`XDraw*`, `XFill*`, `XSetClip*`, `XGetImage`, `XPutImage`, `XChangeGC`, etc.).
  - Wine NT/GDI syscalls (`NtGdi*`, `NtUser*`), palette helpers, coordinate transforms (`lp_to_dp`), bounds tracking helpers.
  - Global X11 state from driver (`gdi_display`, `root_window`, visuals/palette mappings).

- **Integration role**
  - Registered as dc callbacks in `init.c` (`pArc`, `pLineTo`, `pRectangle`, `pGradientFill`, etc.).
  - Sits at the lowest drawing backend layer for classic GDI paths when using X11 driver.

- **Risks / edge cases**
  - Multiple historical compatibility hacks (`GXinvert` replacement, XFree86-specific arc/roundrect tweaks) may diverge on non-XFree86 servers.
  - Precision/rounding behavior is intentionally Windows-like in places but brittle (arc endpoint math, inside-frame width adjustments).
  - Region conversion drops/clamps out-of-range rectangles to X11 `short` coordinate limits.
  - Flood fill relies on `XGetImage` (can fail with `BadMatch`) and recursive scanline fill logic.
  - Comment notes incomplete `GM_ADVANCED` compliance.

- **Study notes**
  - Focus first on GC setup functions and coordinate/clip transforms; most draw APIs rely on those invariants.
  - For rendering bugs, inspect bounds updates (`add_pen_device_bounds`, `add_device_bounds`) and LP/DP conversion order.
  - Color-management path (`init_icm_profile`) is separate from draw path but important for monitor profile exposure to Wine apps.

---

## `sources/gaming/wine/dlls/winex11.drv/init.c`

- **Purpose**
  - Initializes and wires the X11 user/GDI driver into Wine, creates/destroys X11-backed physical DCs, and manages client-surface/offscreen presentation behavior.

- **Important symbols / configuration**
  - `gdi_display`: global X display used by all GDI operations.
  - `device_init()` (once-only): initializes XRender, Xcursor, palette, and stock bitmap pixmap.
  - `create_x11_physdev()`: allocates `X11DRV_PDEVICE`, creates GC, sets `IncludeInferiors`.
  - `X11DRV_CreateDC()` / `X11DRV_CreateCompatibleDC()` / `X11DRV_DeleteDC()`: lifecycle for root-window and memory DC backends.
  - Bounds handling: `add_device_bounds()`, `X11DRV_SetBoundsRect()`.
  - Offscreen decision pipeline: `needs_offscreen_rendering()` + child clipping checks + DPI checks.
  - Escape bridge:
    - `X11DRV_SET_DRAWABLE`, `X11DRV_GET_DRAWABLE`
    - exposure collection via `X11DRV_START_EXPOSURES` / `X11DRV_END_EXPOSURES`.
  - Client surface subsystem (`x11drv_client_surface_*`): create, geometry update, detach/destroy, present via `StretchBlt` from offscreen src to destination drawable.
  - `x11drv_funcs`: large dispatch table connecting dc/user callbacks.
  - `init_user_driver()`: exports this function table to Wine core.

- **Dependencies**
  - Xlib, optional XComposite (`SONAME_LIBXCOMPOSITE`), XRender init path.
  - Wine windowing/GDI internals (`NtUser*`, `NtGdi*`, driver-chain `GET_NEXT_PHYSDEV`, escape structs, client_surface framework).
  - Window metadata helpers (`get_win_data`, attach/detach client window, visible/client rect conversions).

- **Integration role**
  - Central registration point for this driver: almost every X11 backend callback is exposed here.
  - Coordinates when rendering is direct-to-window vs redirected/offscreen, then presents into target drawable respecting region/DPI constraints.

- **Risks / edge cases**
  - Offscreen toggling creates/destroys DCs dynamically; race/order issues may cause stale drawables if geometry/state updates lag.
  - Escape `SET_DRAWABLE` recreates GC each time; callers must keep GC assumptions minimal.
  - Exposure aggregation loop assumes expected X event ordering (`GraphicsExpose`/`NoExpose`).
  - Compositing behavior varies with XComposite availability and window hierarchy/DPI combinations.

- **Study notes**
  - Read `x11drv_client_surface_update_offscreen()` and `X11DRV_client_surface_present()` together; they define modern presentation behavior.
  - The dispatch table is the quickest map from Win32 operation to implementation file.

---

## `sources/gaming/wine/dlls/winex11.drv/keyboard.c`

- **Purpose**
  - Implements X11 keyboard input translation to Win32 semantics: key event handling, async key state sync, layout detection/mapping, and API behaviors (`ToUnicodeEx`, `MapVirtualKeyEx`, `VkKeyScanEx`, `GetKeyNameText`).

- **Important symbols / configuration**
  - Global mapping state:
    - `min_keycode`, `max_keycode`, `keysyms_per_keycode`
    - `keyc2vkey[256]`, `keyc2scan[256]`
    - modifier masks (`NumLockMask`, `ScrollLockMask`, `AltGrMask`, `ControlMask`).
  - Layout model:
    - `struct layout` list (`xkb_layouts`) with group/name/lang/klid/layout_id.
    - Huge static keyboard signature tables (`main_key_*`) + `main_key_tab[]` index used for fuzzy detection.
    - `layout_ids[]` maps XKB layout tokens to Win32 `LANGID`.
    - `klid_map[]` maps specific layout variants to known KLIDs.
  - Core translators:
    - `EVENT_event_to_vkey()`
    - `init_keycode_mappings()`
    - `detect_keyboard_layout()`
    - `KEYBOARD_MapDeadKeysym()`
    - `X11DRV_KeyEvent()` and `X11DRV_ToUnicodeEx()`.
  - State sync paths:
    - `X11DRV_KeymapNotify()` reconciles async key state after focus/grab changes.
    - `update_lock_state()` / `adjust_lock_state()` keep Caps/Num/Scroll lock aligned between X and Wine.
  - Optional `libxkbregistry` loading for cleaner layout name→layout/variant resolution; fallback is fuzzy detection.

- **Dependencies**
  - Xlib/XKB (`Xkb*`, `XLookupString`, `XmbLookupString`, modifier maps, keysyms).
  - Wine server/user APIs (`NtUserSendHardwareInput`, async keystate, window focus/active APIs, registry helpers).
  - NLS conversion (`ntdll_wcstoumbs`, `ntdll_umbstowcs`) and registry lookup for layout IDs.

- **Integration role**
  - Supplies the keyboard-related callbacks in `x11drv_funcs` (`pMapVirtualKeyEx`, `pToUnicodeEx`, `pVkKeyScanEx`, `pGetKeyNameText`, `pActivateKeyboardLayout`, `pBeep`).
  - Converts raw X11 key events into Win32 `INPUT` events and keeps key state coherent across X11 focus/WM behavior.

- **Risks / edge cases**
  - Fuzzy layout detection may choose closest match with mismatches; warns but still proceeds.
  - Mapping tables are large/manual and sensitive to XKB differences, dead-key behavior, and locale encodings.
  - Hooks can block lock-key state transitions; code force-corrects async state to avoid drift.
  - Many legacy compatibility hacks (Shift+Tab, keypad decimal/separator, Ctrl+Alt behavior) can be fragile across environments.
  - Non-Latin / multibyte paths depend on current Unix codepage conversion assumptions.

- **Study notes**
  - For debugging wrong key output: inspect `init_keyboard_layouts()` -> `detect_keyboard_layout()` -> `init_keycode_mappings()` chain.
  - For runtime event issues: trace `X11DRV_KeyEvent()` plus lock-state correction and `KeymapNotify` resync behavior.
  - `WINEDEBUG=+key,+keyboard` is explicitly supported by the code’s tracing paths for diagnosis.

