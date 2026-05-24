# Research: sources/gaming/wine/programs/control/control.manifest

Source group: `group-020347-16deca731f01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/programs/control/Makefile.in`
- **Purpose:** Build definition for Wine’s `control.exe` launcher program.
- **Important config/symbols:**
  - `MODULE = control.exe` declares output binary.
  - `IMPORTS = shell32 user32 comctl32` links Win32 UI/shell DLL interfaces.
  - `EXTRADLLFLAGS = -mwindows -municode` makes a GUI-subsystem Unicode executable (no console entrypoint).
  - `SOURCES = control.c control.rc` compiles logic + resources.
- **Dependencies:** Wine build system conventions + imported DLL stubs.
- **Integration role:** Registers this tool in `programs/control` as the command-compatible Control Panel entrypoint (`control.exe` behavior).
- **Risks:** Minimal build-time risk; runtime behavior depends heavily on imported control-panel/shell APIs.
- **Study notes:** `-municode` aligns with `wWinMain` usage in `control.c`.

### `sources/gaming/wine/programs/control/control.c`
- **Purpose:** Implements `control.exe` command behavior: open full Control Panel or dispatch known legacy aliases to specific `.cpl` targets.
- **Important symbols/configuration:**
  - `extern void WINAPI Control_RunDLLW(...)` is the core dispatcher (implemented elsewhere, typically shell/control infrastructure).
  - `launch(LPCWSTR what)` wraps `Control_RunDLLW(...)` then hard-exits via `ExitProcess(0)`.
  - `wWinMain(...)` initializes common controls, parses command line, handles specific aliases (`COLOR`, `DATE/TIME`, `MOUSE`, etc.), otherwise passes raw input to `Control_RunDLLW`.
- **Dependencies:** `windows.h`, `commctrl.h`, `shellapi.h`; runtime dependence on shell control-panel implementation that understands `.cpl` command strings.
- **Integration role:** Compatibility shim for Windows `control` command semantics inside Wine; bridges CLI aliases to canonical CPL invocations.
- **Risks:**
  - Exact-string matching only (`lstrcmpiW`) means no trimming/token parsing; extra spaces/arguments may miss alias handling.
  - Unconditional `ExitProcess(0)` in `launch` prevents post-dispatch error handling/reporting.
  - Behavior correctness is delegated to `Control_RunDLLW`; if that backend changes, this frontend may silently misroute.
- **Study notes:** Alias mappings encode historical Windows shortcuts; useful reference for legacy command compatibility tests.

### `sources/gaming/wine/programs/control/control.manifest`
- **Purpose:** Application manifest for `control.exe` enabling modern common controls and DPI awareness.
- **Important symbols/configuration:**
  - Assembly identity: `Wine.Control`, version `0.0.0.0`.
  - Dependency on `Microsoft.Windows.Common-Controls` `6.0.0.0`.
  - `<dpiAware>true</dpiAware>` under asm.v3 windows settings.
- **Dependencies:** Windows side-by-side manifest loader behavior and common-controls v6 availability in Wine’s emulation layer.
- **Integration role:** Ensures consistent visual style/comctl behavior and declares DPI intent for UI launched under this executable context.
- **Risks:** DPI declaration may expose scaling issues in downstream UI if components are not fully DPI-safe.
- **Study notes:** Manifest complements `InitCommonControls()` in code; both signal expectation of comctl-based UI compatibility.

### `sources/gaming/wine/programs/control/control.rc`
- **Purpose:** Resource script binding manifest into the executable.
- **Important symbols/configuration:**
  - `1 RT_MANIFEST control.manifest` embeds the manifest as resource ID 1.
  - `/* @makedep: control.manifest */` ensures build dependency tracking.
- **Dependencies:** Resource compiler + presence of `control.manifest`.
- **Integration role:** Delivers manifest metadata at runtime through PE resources, activating comctl v6 / DPI settings.
- **Risks:** If manifest embedding breaks, runtime falls back to legacy defaults (visual style/DPI behavior regressions).
- **Study notes:** Very thin file; key value is deterministic manifest inclusion in final binary.

