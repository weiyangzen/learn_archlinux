# Research: sources/gaming/wine/dlls/uxtheme/uxtheme.manifest

Source group: `group-019568-0efde9cd3550`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/uxtheme/system.c`

- **Purpose:** Core UXTheme runtime state manager for Wine: loads/saves active theme, applies theme changes, exposes many `uxtheme.dll` exports, and installs USER hook callbacks for themed drawing.
- **Important symbols/configuration:**
  - Global state: `bThemeActive`, `szCurrentTheme`, `szCurrentColor`, `szCurrentSize`, `dwThemeAppProperties`.
  - Registry roots:
    - `HKCU\Software\Microsoft\Windows\CurrentVersion\ThemeManager`
    - `HKCU\Control Panel\Colors`
    - Dark-mode checks under `...\Themes\Personalize`.
  - Window property atoms: `atWindowTheme`, `atSubAppName`, `atSubIdList`, `atDialogThemeEnabled`.
  - `struct system_metrics` snapshot/restore path for color + nonclient SPI settings.
- **Dependencies:**
  - Internal: `msstyles.*` (`MSSTYLES_OpenThemeFile`, `MSSTYLES_SetActiveTheme`, class open/close, property lookup), `uxini.*` for docs fallback, `uxthemedll.h` hooks API.
  - Win32: registry APIs, `SystemParametersInfoW`, `SetSysColors`, window props, message broadcast (`WM_THEMECHANGED`), DPI context APIs.
- **Integration role:** Central orchestrator tying theme file parsing/render support (`msstyles`) to system persistence and app/window-facing UXTheme APIs (`OpenThemeData*`, `SetWindowTheme`, `EnableTheming`, dark mode helpers).
- **Risks / limitations:**
  - Many exports are stubs (`IsCompositionActive`, `SetWindowThemeAttribute`, dark-mode setters/checks for window, etc.).
  - Global mutable state appears process-wide with no explicit synchronization.
  - Registry/string handling has legacy constraints (fixed-size buffers, compatibility-focused behavior).
  - Broadcast on theme apply can be broad (`EnumWindows` + children), with possible performance/message-order side effects.
- **Study notes:** Read `UXTHEME_SetActiveTheme()` first (state transitions), then `open_theme_data()` (per-window theme binding), then undocumented ordinal wrappers (`ApplyTheme`, `EnumTheme*`) for compatibility behavior.

## `sources/gaming/wine/dlls/uxtheme/uxini.c`

- **Purpose:** Lightweight parser for theme INI-like resources embedded in `.msstyles` modules.
- **Important symbols/configuration:**
  - `UXINI_FILE` tracks a non-null-terminated buffer window (`lpIni`, cursor, end).
  - Public parser ops: `UXINI_LoadINI`, `UXINI_CloseINI`, `UXINI_FindSection`, `UXINI_FindValue`, plus iteration helpers.
  - Parsing rules: `;` comments, section syntax `[section]`, key-value split at first `=`, case-insensitive key/section matching via `CompareStringW`.
- **Dependencies:** Resource APIs (`FindResourceW`, `LoadResource`, `SizeofResource`), locale compare (`CompareStringW`), ctype/winnls whitespace checks.
- **Integration role:** Used by theme metadata paths (e.g., documentation fallback in `system.c`) when string-table resource lookup fails.
- **Risks / limitations:**
  - Assumes resource format is valid UTF-16 text; minimal validation/error reporting.
  - No escaping/quoting semantics; simple parser may diverge from full Windows edge cases.
  - Cursor-based API means call order matters; consumer must manage section/value scan flow carefully.
- **Study notes:** The parser is intentionally minimal and pointer-based for speed/low allocation; behavior is best understood by tracing `UXINI_GetNextLine()` and `UXINI_GetNextValue()`.

## `sources/gaming/wine/dlls/uxtheme/uxtheme.manifest`

- **Purpose:** Assembly manifest metadata for `uxtheme`.
- **Important symbols/configuration:**
  - `assemblyIdentity`: `name="Uxtheme" version="1.0.0.0"`.
  - Declares dependency on `Microsoft.Windows.Common-Controls` v6 (`publicKeyToken=6595b64144ccf1df`).
- **Dependencies:** Side-by-side assembly binding for common controls visual styles.
- **Integration role:** Ensures themed common-controls context is declared for module activation environment.
- **Risks / limitations:** Static manifest metadata; behavior depends on loader/SxS environment and host process manifest interplay.
- **Study notes:** Small but important for visual-style activation expectations in Windows compatibility.

## `sources/gaming/wine/dlls/uxtheme/uxtheme.spec`

- **Purpose:** Wine export table specification mapping ordinals/names/calling conventions/stubs for `uxtheme.dll`.
- **Important symbols/configuration:**
  - Undocumented ordinal exports (`1`, `2`, `4`, etc.) mapped to implemented or stub functions.
  - Standard named exports list defines ABI surface (`OpenThemeData`, `DrawTheme*`, `GetTheme*`, etc.).
  - Flags such as `-noname` indicate ordinal-only compatibility exports.
- **Dependencies:** Must stay aligned with implementations in `system.c` and other source files; ABI contract for Wine loader/callers.
- **Integration role:** Canonical DLL interface declaration controlling what external apps can call and how.
- **Risks / limitations:**
  - Large stub footprint means incomplete app compatibility in less-used API areas.
  - ABI mismatches here can cause runtime crashes even if C code compiles.
- **Study notes:** Use this as the index of required API coverage; compare against stubs/FIXME logs to prioritize implementation gaps.

## `sources/gaming/wine/dlls/uxtheme/uxthemedll.h`

- **Purpose:** Internal header for cross-file UXTheme declarations, undocumented callback types, and hook entry points.
- **Important symbols/configuration:**
  - Typedefs: `HTHEMEFILE`, `EnumThemeProc`, `ParseThemeIniFileProc`, `THEMENAMES`.
  - Internal lifecycle APIs: `UXTHEME_InitSystem`, `UXTHEME_SetActiveTheme`, `UXTHEME_UninitSystem`.
  - Hook plumbing: external `user_api` and themed drawing/wndproc callbacks.
  - Alpha mode constants: `ALPHABLEND_NONE/BINARY/FULL`.
- **Dependencies:** Includes Win32 headers and `msstyles.h`; tightly coupled with `system.c`, nonclient/scrollbar drawing units.
- **Integration role:** Shared contract between uxtheme implementation units and USER hook integration points.
- **Risks / limitations:** Undocumented APIs are intentionally compatibility-driven; comments note unknown semantics (e.g., `ParseThemeIniFileProc` entry types).
- **Study notes:** Good map of module boundaries: what is public export surface vs internal hook/theme-engine interfaces.

## `sources/gaming/wine/dlls/uxtheme/window.c`

- **Purpose:** Themed drawing override for specific non-client menu buttons via USER API hooks.
- **Important symbols/configuration:**
  - `UXTHEME_NonClientButtonDraw()` hook entry.
  - `uxtheme_draw_menu_button()` maps `NONCLIENT_BUTTON_TYPE` to `Window` class parts (`WP_MDICLOSEBUTTON`, etc.) and states (`MINBS_*`).
  - Uses `OpenThemeDataForDpi(NULL, L"Window", GetDpiForWindow(hwnd))` for DPI-aware theming.
- **Dependencies:** `user_api` fallback callbacks, themed draw APIs (`DrawThemeBackground`, `IsThemeBackgroundPartiallyTransparent`, `DrawThemeParentBackground`), `vssym32.h` part/state constants.
- **Integration role:** Concrete rendering extension used after `ThemeHooksInstall()` in `system.c`; preserves fallback to original USER drawing when theme open fails or part unsupported.
- **Risks / limitations:**
  - Handles only a subset of button types explicitly; default path falls back.
  - Relies on theme class availability (`Window`) and correct part/state mappings.
- **Study notes:** Small file but critical for visual correctness of hooked non-client controls; behavior is conservative (fallback-first).

