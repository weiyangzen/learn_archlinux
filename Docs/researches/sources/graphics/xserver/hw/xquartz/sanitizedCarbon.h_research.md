# Research: sources/graphics/xserver/hw/xquartz/sanitizedCarbon.h

Source group: `group-022420-54704bf74350`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xquartz/quartzRandR.c`

- **Purpose**: Implements XQuartz’s RandR bridge to CoreGraphics display modes, including real CG modes and two synthetic “fake” modes for rootless/fullscreen behavior.
- **Important symbols/configuration**:
  - `ignore_next_fake_mode_update`: suppresses self-triggered display-change feedback.
  - Fake refresh sentinels: `FAKE_REFRESH_ROOTLESS=1`, `FAKE_REFRESH_FULLSCREEN=2`.
  - `DEFAULT_REFRESH=60`; usable mode filter via `kDisplayModeUsableFlags`.
  - Core flow: `QuartzRandREnumerateModes`, `QuartzRandRSetMode`, `QuartzRandRSetConfig`, `_QuartzRandRUpdateFakeModes`, `QuartzRandRInit`.
- **Dependencies**:
  - CoreGraphics APIs (`CGDisplayCopyAllDisplayModes`, `CGDisplaySetDisplayMode`, etc.), CF memory management (`CFRelease`, `CFRetain`).
  - Xorg RandR internals (`RRScreenInit`, `RRRegisterSize`, `RRSetCurrentConfig`, `rrScrPriv` hooks).
  - XQuartz globals/functions (`XQuartzIsRootless`, `aquaMenuBarHeight`, `QuartzShowFullscreen`, `X11ApplicationCanEnterRandR`).
- **Integration role**:
  - Registers per-screen RandR callbacks (`rrGetInfo`, `rrSetConfig`) and maps X RandR requests to macOS mode changes.
  - Keeps X-side model consistent by maintaining `rootlessMode/fullscreenMode/currentMode`.
- **Risks/edge cases**:
  - Sentinel refresh values (`1`,`2`) could theoretically collide with real refresh rates.
  - Mixed ownership semantics around `ref` (`CGDisplayModeRef`/legacy `CFDictionaryRef`) rely on careful retain/release discipline.
  - `doRegister` parameter in `QuartzRandRSetMode` is unused, suggesting stale API surface.
  - Multi-display behavior is simplified to `displayIDs[0]` for real mode enumeration/switching.
- **Study notes**:
  - Track mode lifecycle through `QuartzRandRUpdateFakeModes -> RRGetInfo -> QuartzRandRGetInfo`.
  - Verify how `kXquartzDisplayChanged` is emitted/consumed to confirm suppression logic correctness.

## `sources/graphics/xserver/hw/xquartz/quartzRandR.h`

- **Purpose**: Declares Quartz RandR data structures and public entry points for mode updates/init/toggles.
- **Important symbols/configuration**:
  - `QuartzModeInfo`: width/height/refresh + `RRScreenSizePtr` + opaque mode `ref`.
  - `QuartzScreenRec`: display mapping (`displayCount`, `displayIDs`) and cached fake/current modes.
  - `QUARTZ_PRIV(pScreen)`: private lookup macro via `quartzScreenKey`.
  - Public APIs: `QuartzRandRUpdateFakeModes`, `QuartzRandRInit`, fake mode setters, fullscreen toggle.
- **Dependencies**:
  - `randrstr.h` types; `CGDirectDisplayID` and screen-private storage from surrounding XQuartz headers.
- **Integration role**:
  - Contract boundary between Quartz RandR implementation and other XQuartz components (startup/UI/input paths calling fake-mode helpers).
- **Risks/edge cases**:
  - `ref` is intentionally typeless (`void*`), so type correctness depends on caller discipline.
- **Study notes**:
  - Cross-check every mutation of `QuartzScreenRec` fields in `.c` to validate invariants (`currentMode` always mirrors one fake/real mode).

## `sources/graphics/xserver/hw/xquartz/quartzStartup.c`

- **Purpose**: Boots XQuartz by launching the X server (`dix_main`) on a secondary thread while AppKit/UI runs on main thread.
- **Important symbols/configuration**:
  - `QuartzInitServer`: allocates arg bundle, starts detached server thread, blocks selected signals on AppKit thread.
  - `server_main`: unsets `CFProcessPath`, creates nonblocking pipe for Darwin events, handles `-showconfig`/`-version`, then enters `X11ControllerMain`.
  - Global FD wiring: `darwinEventReadFD`, `darwinEventWriteFD`.
- **Dependencies**:
  - `pthread` threading primitives, POSIX pipe/fcntl/signal APIs.
  - XQuartz controller/event subsystems (`X11ControllerMain`, `darwinEvents.h`).
- **Integration role**:
  - Core process bootstrap and thread topology setup for XQuartz’s split UI/server model.
- **Risks/edge cases**:
  - `create_thread` does not check `pthread_create` return code directly.
  - `if (!create_thread(...))` treats `pthread_t` as boolean success indicator, which is non-portable/fragile.
  - `assert(pipe(fd)==0)` aborts hard in non-debug/production assertions-enabled builds if pipe creation fails.
- **Study notes**:
  - Inspect where `darwinEventReadFD/WriteFD` are consumed to understand event handoff and shutdown behavior.

## `sources/graphics/xserver/hw/xquartz/sanitizedCarbon.h`

- **Purpose**: Safe shim for Carbon/ApplicationServices includes, preventing namespace collisions with X11 symbols.
- **Important symbols/configuration**:
  - Temporary macro remaps before include: `Cursor`, `WindowPtr`, `Picture`, `BOOL`, `EventType`.
  - Includes Carbon/CoreServices/ApplicationServices and low-level IOKit + byte-order headers.
  - Restores original names via `#undef` after includes.
- **Dependencies**:
  - macOS legacy framework headers and HID/event driver interfaces.
- **Integration role**:
  - Central compatibility boundary so X11 code can consume Apple headers without symbol breakage.
- **Risks/edge cases**:
  - Missing this wrapper (or including raw Apple headers first) can reintroduce hard-to-debug type/macro conflicts.
- **Study notes**:
  - Verify include-order assumptions in files that mix X11 and Apple frameworks.

## `sources/graphics/xserver/hw/xquartz/sanitizedCocoa.h`

- **Purpose**: Cocoa/Foundation equivalent of sanitized header strategy, plus portability macros for ownership attributes.
- **Important symbols/configuration**:
  - Same temporary remaps (`Cursor`, `WindowPtr`, `Picture`, `BOOL`, `EventType`) around `#import <Cocoa/Cocoa.h>`.
  - Compatibility fallback for `__has_feature` on non-clang compilers.
  - Conditional definitions for `NS_RETURNS_*` and `CF_RETURNS_*` attributes.
- **Dependencies**:
  - Objective-C Cocoa/Foundation toolchain and compiler feature detection.
- **Integration role**:
  - Enables Objective-C XQuartz code to use Cocoa APIs while keeping X11 namespace clean and annotation macros available across compilers.
- **Risks/edge cases**:
  - If compiler feature macros diverge from expectations, ownership annotations may silently degrade to no-ops.
- **Study notes**:
  - Check Objective-C headers/usages for reliance on these attribute macros in ARC/manual-retain code paths.

