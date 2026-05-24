# Research: sources/gaming/wine/dlls/ctl3d.dll16/ctl3d.dll16.spec

Source group: `group-018592-aa223d311e2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/ctl3d.dll16/Makefile.in`
- **Purpose:** Build definition for Wine’s 16-bit `ctl3d` compatibility DLL.
- **Important configuration/symbols:**
  - `MODULE = ctl3d.dll16`
  - `IMPORTS = user32`
  - `EXTRADLLFLAGS = -m16 -Wb,--main-module,ctl3d32.dll`
  - `SOURCES = ctl3d.c`
- **Dependencies:** Declares `user32` import; uses Wine build tooling and 16-bit build mode (`-m16`).
- **Integration role:** Positions this as a 16-bit side module tied to `ctl3d32.dll` as the main module, suggesting coexistence with 32-bit implementation for legacy app compatibility.
- **Risks/limitations:** Only one C source and no extra objects implies minimal functionality; behavior likely intentionally stubbed.
- **Study notes:** `--main-module,ctl3d32.dll` is the key clue for cross-module coordination (16-bit façade over broader ctl3d support).

---

### `sources/gaming/wine/dlls/ctl3d.dll16/ctl3d.c`
- **Purpose:** 16-bit CTL3D/CTL3DV2 API **stub** implementation for legacy Windows apps.
- **Important symbols/behavior:**
  - Global state: `static BOOL16 CTL3D16_is_auto_subclass`.
  - Version report: `Ctl3dGetVer16()` returns `MAKEWORD(31,2)` (v2.31 style value).
  - State toggles:
    - `Ctl3dAutoSubclass16` / `Ctl3dAutoSubclassEx16` set state `TRUE`.
    - `Ctl3dUnAutoSubclass16` and `Ctl3dUnregister16` clear state.
    - `Ctl3dIsAutoSubclass16` exposes current state.
  - Most operational APIs return inert values (`FALSE`, `0`) and do no real subclassing/painting.
- **Dependencies:** Includes `wine/winbase16.h` and `wine/winuser16.h`; uses Win16 types (`HWND16`, `HDC16`, `BOOL16`, etc.).
- **Integration role:** Provides ABI-compatible entry points so old installers/apps can load and call CTL3D without missing-import failure, while mostly disabling true 3D-control behavior.
- **Risks/limitations:**
  - Functional mismatch: claims version presence but effectively disabled (`Ctl3dEnabled16` is `FALSE`).
  - UI behavior regressions possible in apps expecting real subclassing/owner-draw painting.
  - Return-value semantics may diverge from native expectations (e.g., unregister/autosubclass success patterns are inconsistent).
- **Study notes:** This file is compatibility scaffolding, not a feature-complete ctl3d renderer; focus analysis on which calls are “presence-only” vs stateful.

---

### `sources/gaming/wine/dlls/ctl3d.dll16/ctl3d.dll16.spec`
- **Purpose:** Export/ordinal map for 16-bit `CTL3D` API surface and calling conventions.
- **Important symbols/configuration:**
  - Ordinal-based exports `1..27` (with gaps) using `pascal` signatures.
  - `-ret16` used on many BOOL/WORD-returning APIs.
  - One explicit unimplemented export: `19 stub Ctl3dSetStyle`.
  - Maps each exported name to its `*16` C implementation.
- **Dependencies:** Couples directly to `ctl3d.c` symbol names and Wine’s spec/loader machinery for 16-bit DLL exports.
- **Integration role:** Defines binary contract expected by legacy apps (name + ordinal + calling convention), which is critical for load-time compatibility.
- **Risks/limitations:**
  - ABI sensitivity: any mismatch in signature, ordinal, or return convention can break app calls.
  - `Ctl3dWinIniChange` is marked `-ret16` in spec while C function is `void`; worth verifying whether this is intentional Wine convention or a potential inconsistency.
  - `Ctl3dSetStyle` intentionally stubbed can leave behavior gaps in apps that depend on style configuration.
- **Study notes:** For compatibility debugging, this `.spec` file is the first checkpoint: ordinals and `pascal` prototypes usually explain call failures faster than C logic.

