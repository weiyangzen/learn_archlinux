# Research: sources/gaming/wine/programs/clock/clock.manifest

Source group: `group-020340-7df7373606b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/gaming/wine/programs/clock/Makefile.in](/home/sansha/Github/learn_archlinux/sources/gaming/wine/programs/clock/Makefile.in)
- **Purpose:** Build recipe for Wine’s `clock.exe` program.
- **Important symbols/configuration:** `MODULE=clock.exe`; `EXTRADLLFLAGS=-mwindows` (GUI subsystem); `SOURCES` are `clock.rc`, `main.c`, `winclock.c`.
- **Dependencies:** Links against `comdlg32`, `shell32`, `user32`, `gdi32`, `comctl32`.
- **Integration role:** Defines the compilation/link boundary for this app inside Wine’s programs tree.
- **Risks:** Import list is tightly coupled to APIs used in C files; missing/extra imports can break link or hide dead dependencies.
- **Study notes:** Good entry point for understanding runtime DLL surface before reading implementation.

### [sources/gaming/wine/programs/clock/clock.manifest](/home/sansha/Github/learn_archlinux/sources/gaming/wine/programs/clock/clock.manifest)
- **Purpose:** Windows application manifest embedded into `clock.exe`.
- **Important symbols/configuration:** `assemblyIdentity` name `Wine.Clock`; Common Controls v6 dependency; `<dpiAware>true</dpiAware>`.
- **Dependencies:** Activation context for `Microsoft.Windows.Common-Controls` (visual styles).
- **Integration role:** Controls process-level UI behavior (theming + DPI awareness), independent of core clock logic.
- **Risks:** DPI-aware mode without full per-monitor DPI handling can cause scaling quirks on modern setups.
- **Study notes:** Explains why UI may use themed controls and how rendering expectations differ from non-manifested apps.

### [sources/gaming/wine/programs/clock/clock.rc](/home/sansha/Github/learn_archlinux/sources/gaming/wine/programs/clock/clock.rc)
- **Purpose:** Resource script: menus, strings, and manifest embedding.
- **Important symbols/configuration:** `MAIN_MENU` with property toggles (`IDM_ANALOG`, `IDM_DIGITAL`, `IDM_FONT`, etc.); `IDS_CLOCK` string; `1 RT_MANIFEST clock.manifest`.
- **Dependencies:** IDs from `clock_res.h`; loaded at runtime by menu/string APIs.
- **Integration role:** Defines user-facing command surface consumed by `WM_COMMAND` handler in `main.c`.
- **Risks:** ID drift between `.rc` and command switch in C code causes silent no-op actions.
- **Study notes:** Menu structure directly maps to feature toggles and is useful for behavioral test coverage.

### [sources/gaming/wine/programs/clock/clock_res.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/programs/clock/clock_res.h)
- **Purpose:** Central numeric ID definitions for resources and commands.
- **Important symbols/configuration:** Menu IDs (`0x101`-`0x113`), `MAIN_MENU`, and string ID `IDS_CLOCK`.
- **Dependencies:** Included by resource compiler and C headers (`main.h`), ensuring shared constants.
- **Integration role:** Contract layer between resource data (`clock.rc`) and message dispatch (`main.c`).
- **Risks:** Manual hex constants can collide if extended carelessly.
- **Study notes:** Any new menu command should be added here first, then wired in RC + `WM_COMMAND` switch.

### [sources/gaming/wine/programs/clock/main.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/programs/clock/main.c)
- **Purpose:** App entry point, window procedure, menu command handling, paint/timer orchestration.
- **Important symbols/configuration:** Global state `Globals`; timer ID `1`; default size `200`; mode toggles (`bAnalog`, `bSeconds`, `bDate`, `bWithoutTitle`, `bAlwaysOnTop`).
- **Dependencies:** Win32 UI APIs (`user32/gdi32`), font dialog (`comdlg32`), `ShellAboutW` (`shell32`), `InitCommonControls` (`comctl32`), drawing helpers in `winclock.c`.
- **Integration role:** Coordinator between UI events and rendering primitives (`AnalogClock`, `DigitalClock`, `SizeFont`).
- **Risks:** `Globals.hInstance` appears never assigned before some `LoadStringW(Globals.hInstance, ...)` calls; potential incorrect resource-handle usage. Window region handling in borderless analog mode may be sensitive to resize/state transitions. Frequent timer invalidation can be CPU-heavy on some environments.
- **Study notes:** Core behavior is message-driven; read `CLOCK_MenuCommand`, `CLOCK_WndProc`, and `CLOCK_Paint` in sequence to understand feature flow.

### [sources/gaming/wine/programs/clock/main.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/programs/clock/main.h)
- **Purpose:** Shared app-level declarations and global state struct.
- **Important symbols/configuration:** `CLOCK_GLOBALS` fields for font/window/menu handles, mode flags, and client dimensions; `MAX_STRING_LEN`.
- **Dependencies:** Pulls resource IDs via `clock_res.h`; Win32 types via included headers there.
- **Integration role:** Defines mutable runtime state contract between `main.c` and other units.
- **Risks:** Monolithic global state simplifies coding but increases coupling and makes reentrancy/thread-safety weak.
- **Study notes:** Useful checklist for persistence/configuration if adding settings save/restore in future.

### [sources/gaming/wine/programs/clock/winclock.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/programs/clock/winclock.c)
- **Purpose:** Rendering/math backend for analog face/hands and digital time text sizing/drawing.
- **Important symbols/configuration:** Color macros from system colors; `SHADOW_DEPTH=2`; static hand geometry (`HourHand`, `MinuteHand`, `SecondHand`); `SizeFont` scaling based on current formatted time string.
- **Dependencies:** `math.h` trig (`sin/cos`), Win32 GDI and time APIs (`GetLocalTime`, `GetTimeFormatW`).
- **Integration role:** Pure drawing helper layer called by `main.c` paint and resize/font-reset paths.
- **Risks:** Repeated `CreatePen`/`DeleteObject` per paint can be inefficient; sizing based on current time string may vary with locale/time format and cause subtle clipping in edge cases.
- **Study notes:** `PositionHands` + `DrawHands` is the analog pipeline; `SizeFont` + `DigitalClock` is the digital pipeline.

### [sources/gaming/wine/programs/clock/winclock.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/programs/clock/winclock.h)
- **Purpose:** Public interface for clock rendering helper module.
- **Important symbols/configuration:** Exposes `AnalogClock`, `SizeFont`, `DigitalClock`.
- **Dependencies:** Relies on Win32 types (`HDC`, `HFONT`, `LOGFONTW`, `BOOL`) via includer context.
- **Integration role:** Boundary separating event/control logic (`main.c`) from drawing implementation (`winclock.c`).
- **Risks:** Header depends on callers already including Windows type definitions; include-order mistakes can break builds if reused elsewhere.
- **Study notes:** Minimal API surface makes this module easy to test/fuzz with synthetic `HDC` contexts.

