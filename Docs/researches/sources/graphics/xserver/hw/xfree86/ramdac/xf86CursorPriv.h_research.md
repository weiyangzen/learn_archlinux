# Research: sources/graphics/xserver/hw/xfree86/ramdac/xf86CursorPriv.h

Source group: `group-022408-3cae1a0e1c53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/hw/xfree86/ramdac/CURSOR.NOTES`
- **Purpose:** Design note for XFree86/Xorg driver authors on wiring hardware cursor support via the ramdac cursor module.
- **Important symbols/configuration:** Defines required callbacks (`ShowCursor`, `HideCursor`, `SetCursorPosition`, `SetCursorColors`, `LoadCursorImage`), optional callbacks (`RealizeCursor`, `UseHWCursor`), required limits (`MaxWidth`, `MaxHeight`), and behavior/packing flags (mask inversion, source/mask order, interleaving modes, transparency/update policies, bit/nibble ordering, 8bpp color mode).
- **Dependencies:** Conceptual dependency on `xf86Cursor.h` API and mi/software cursor init order (`xf86InitCursor()` after `miDCInitialize`).
- **Integration role:** Acts as implementation contract between chipset drivers and shared ramdac cursor code; explains fallback to software cursor and mode-dependent HW enablement.
- **Risks:** Flag combinations are easy to misconfigure; wrong packing/bit-order yields corrupted cursor glyphs. Transparency behavior requires special handling for `RealizeCursor(NULL)` if `HARDWARE_CURSOR_SHOW_TRANSPARENT` is used.
- **Study notes:** This doc is older and binary-cursor-focused; compare against header/source for newer ARGB/check-callback extensions.

## FILE: `sources/graphics/xserver/hw/xfree86/ramdac/meson.build`
- **Purpose:** Build and install definition for the ramdac cursor subsystem.
- **Important symbols/configuration:** Builds static library `xorg_ramdac` from `xf86CursorRD.c` and `xf86HWCurs.c`; uses `inc`, `xorg_inc`, `common_dep`, `xorg_c_args`; installs public SDK header `xf86Cursor.h` to `xorgsdkdir`.
- **Dependencies:** Meson target depends on shared Xorg build variables and common dependency bundle.
- **Integration role:** Exposes cursor support as reusable static component for Xorg server/driver build graph; publishes API header for out-of-tree consumers.
- **Risks:** Only `xf86Cursor.h` is installed publicly; private header/API assumptions must stay internal or consumers will break.

## FILE: `sources/graphics/xserver/hw/xfree86/ramdac/xf86Cursor.h`
- **Purpose:** Public hardware cursor interface for drivers.
- **Important symbols/configuration:** `xf86CursorInfoRec` (driver callbacks, limits, flags, ARGB hooks), helper inlines (`xf86DriverHas*/Load*/Show*`), exported lifecycle/control APIs (`xf86InitCursor`, create/destroy info rec, reset/force/current cursor), flag bitmask definitions including `HARDWARE_CURSOR_ARGB`.
- **Dependencies:** Includes `xf86str.h` and `mipointer.h`; relies on core Xorg types (`ScreenPtr`, `CursorPtr`, `ScrnInfoPtr`, `Bool`).
- **Integration role:** Driver-facing contract; `xf86HWCurs.c` and `xf86CursorRD.c` consume this struct and flags to choose HW vs SW path and packing/format behavior.
- **Risks:** Helper wrappers assume at least one callback variant exists; callers must satisfy required callbacks before init. Header/doc drift exists (extra `*Check` and ARGB hooks not in `CURSOR.NOTES`).
- **Study notes:** Treat this header as authoritative API over older notes; especially for ARGB and return-value-capable callback variants.

## FILE: `sources/graphics/xserver/hw/xfree86/ramdac/xf86CursorPriv.h`
- **Purpose:** Internal/private state and function declarations for cursor subsystem implementation.
- **Important symbols/configuration:** `xf86CursorScreenRec` tracks SW/HW state (`SWCursor`, `isUp`), cursor position/hotspot/current/saved pointers, wrapped screen/scrn callbacks, colormap/palette state, forced-HW counters, cached transparent cursor data; declares internal entry points (`xf86SetCursor`, `xf86MoveCursor`, recolor/init/check helpers) and private keys.
- **Dependencies:** Public header plus `mipointrst.h`; depends on many Xorg callback typedefs and private-key infra.
- **Integration role:** Shared glue contract between `xf86CursorRD.c` (screen/pointer wrapping) and `xf86HWCurs.c` (HW realization/set/move/recolor logic).
- **Risks:** State-heavy struct increases lifecycle complexity; callback wrapping/unwrapping must stay balanced to avoid crashes or leaked hooks.

## FILE: `sources/graphics/xserver/hw/xfree86/ramdac/xf86CursorRD.c`
- **Purpose:** Runtime dispatcher that hooks screen/pointer/scrn callbacks and arbitrates between software sprite cursor and hardware cursor paths.
- **Important symbols/configuration:** `xf86InitCursor`, `xf86CursorCloseScreen`, wrapped `QueryBestSize`/`RecolorCursor`/`InstallColormap`, wrapped `EnableDisableFBAccess`/`SwitchMode`, mi sprite hooks (`Realize/Unrealize/Set/Move`), control helpers (`xf86CursorResetCursor`, `xf86ForceHWCursor`, `xf86CurrentCursor`), private keys (`xf86CursorScreenKeyRec`, `xf86ScreenCursorBitsKeyRec`).
- **Dependencies:** Xorg DIX private-key APIs, miPointer sprite interface, input core pointer (`inputInfo.pointer`), scrn/screen lifecycle callbacks, helpers from `xf86HWCurs.c`.
- **Integration role:** Central integration layer: stores per-screen cursor state, delegates HW operations to `xf86SetCursor/Move/Recolor`, falls back to software sprite funcs, coordinates VT/FB-access/mode-switch transitions.
- **Risks:** Concurrency/lifecycle edge cases around mode switch and FB access toggles; cursor refcount correctness is critical (`RefCursor`/`FreeCursor`/`UnrefCursor`). MPX/master-pointer gating means only VCP gets HW updates; secondary sprite behavior can be subtle.
- **Study notes:** This file is policy/state machine; actual bit-packing/driver calls live in `xf86HWCurs.c`.

## FILE: `sources/graphics/xserver/hw/xfree86/ramdac/xf86HWCurs.c`
- **Purpose:** Hardware-cursor backend: validates capabilities, checks multi-screen HW eligibility, loads/moves/recolors cursor, and realizes source/mask bitmaps into hardware-specific layouts.
- **Important symbols/configuration:** `xf86InitHardwareCursor` required-callback validation + `RealizeCursor` selector by interleave flags; `xf86CheckHWCursor` and per-secondary scanout checks; `xf86SetCursor`/`xf86MoveCursor`/`xf86SetTransparentCursor`; `xf86RecolorCursor_locked`; realization functions `RealizeCursorInterleave{0,1,8,16,32,64}` plus bit/nibble/mask transformations from flags.
- **Dependencies:** DIX input locks (`input_lock/input_unlock`), RandR secondary screen list and `RRHasScanoutPixmap`, DIX private storage for per-screen cursor bits, many core Xorg structs.
- **Integration role:** Executes driver callbacks from `xf86CursorInfoRec` and enforces consistent behavior across primary + secondary GPU screens; provides default realization for common hardware packing schemes.
- **Risks:** High bit-manipulation sensitivity; wrong flags produce hard-to-debug visual artifacts. Recursive call pattern in secondary failure path (`xf86SetCursor(...NullCursor...)`) relies on lock behavior and is delicate. Hot-plug GPU private-key relocation gap forces SW fallback.
- **Study notes:** Realization code assumes `MaxWidth` multiple-of-32 and sizes memory from `MaxWidth*MaxHeight`; verify driver-provided dimensions/flags carefully when porting.

