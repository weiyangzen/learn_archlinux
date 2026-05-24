# Research: sources/gaming/wine/programs/winetest/winetest.manifest

Source group: `group-020457-3bfdf31f2447`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/programs/winetest/Makefile.in`
- **Purpose:** Build script for `winetest.exe`, the Wine conformance test runner shell.
- **Key config:** `IMPORTS` pulls core Win32 libs; `DELAYIMPORTS = ole32`; `EXTRADLLFLAGS = -mconsole`; `INSTALL_TEST = winetest.exe`.
- **Inputs/outputs:** Compiles `gui.c`, `main.c`, `send.c`, `util.c`, `winetest.rc`, `winetest.svg`; links `build.res` as `EXTRA_OBJS`.
- **Integration role:** Central build wiring that combines runner logic, UI resources, and test-resource object payload.
- **Risk notes:** Library/import set is broad and legacy (`wsock32`), so portability/runtime behavior depends on old Windows/Wine API surface.

### `sources/gaming/wine/programs/winetest/gui.c`
- **Purpose:** Reporting/UI layer with three modes: GUI dialogs, text-only console, and quiet mode.
- **Important symbols:** `report()` dispatcher; `R_*` handlers (`text*`, `gui*`, `q*`); global UI state (`dialog`, progress counters/scaling, `initEvent`).
- **Dependencies:** `resource.h` control IDs, globals from `main.c` (`tag`, `email`, `aborting`), helpers from `util.c` (`vstrmake`, `xalloc`), Win32 dialog/progress APIs.
- **Integration role:** All user-facing status, warnings/errors, progress bars, and tag/email prompts flow through this file.
- **Risks:** Global mutable state + cross-thread dialog initialization can be fragile; `report()` recursively self-reports internal failures; message-box prompts can block automation unless switched to text/quiet mode.

### `sources/gaming/wine/programs/winetest/main.c`
- **Purpose:** Core orchestrator: parse CLI, extract embedded tests, discover subtests, execute with timeout, collect logs/JUnit XML, optionally submit.
- **Important symbols/config:**
- `SKIP_LIMIT`, `FAILURES_LIMIT`, `MAX_OUTPUT_SIZE`.
- `struct wine_test` and arrays tracking extracted tests/subtests.
- Filtering controls (`filters`, `exclude_tests`, `test_filtered_out()`).
- Execution path (`run_ex()`, `run_test()`, `run_tests()`), output/JUnit generation (`report_test_done()`).
- Environment checks (`running_under_wine`, desktop visibility, mount manager, WoW64 keys, display).
- **Dependencies:** Heavy Win32 API usage (process, token/UAC, registry, resources, activation context, version APIs), plus shared helpers (`report`, `send_file`, allocation/string utilities).
- **Integration role:** The program’s control plane; `gui.c` is UI/reporting backend and `send.c` is submission backend.
- **Risks:** Strong coupling to specific test output format (`--list`, summary line parsing); many global state variables; PATH mutation per test DLL; large function complexity increases regression risk.

### `sources/gaming/wine/programs/winetest/resource.h`
- **Purpose:** Numeric IDs for dialogs, controls, icon, and string resources.
- **Important symbols:** `IDD_STATUS/ABOUT/TAG/EMAIL`, progress/text control IDs (`IDC_ST*`, `IDC_PB*`), `IDI_WINE`, `IDS_BUILD_ID`.
- **Integration role:** Contract between `winetest.rc` resources and `gui.c` dialog logic.
- **Risk:** `IDC_TAG` and `IDC_EMAIL` both map to `2002` (works across separate dialogs, but easy to misuse if dialogs evolve).

### `sources/gaming/wine/programs/winetest/send.c`
- **Purpose:** Multipart upload of test logs to WineHQ (or URL override for WinINet path).
- **Important symbols/config:** `USER_AGENT`, default `SERVER_NAME`/`URL_PATH`, multipart boundary/body templates; two send implementations (`send_file_wininet`, `send_file_direct`).
- **Dependencies:** WinINet dynamic loading, Winsock fallback, file I/O, shared `report()` and formatting helpers.
- **Integration role:** Called from `main.c` for post-run submission and `-s` submit-only mode.
- **Risks:**
- `send_file()` uses `send_file_wininet(...) || send_file_direct(...)`; because success is `0`, this can still execute fallback and potentially submit twice.
- Direct path is plaintext HTTP/1.0 to fixed host and ignores alternate URL.
- Legacy networking APIs and manual parsing reduce robustness/security.

### `sources/gaming/wine/programs/winetest/util.c`
- **Purpose:** Memory-safe-ish helpers, formatting helpers, output writer, and tag validation.
- **Important symbols:** `xalloc/xrealloc/xstrdup`, `vstrmake/strmake`, `output()`, `goodtagchar/findbadtagchar`.
- **Dependencies:** `report(R_FATAL, ...)` for OOM/write failures.
- **Integration role:** Shared utility layer used across `main.c`, `gui.c`, and `send.c`.
- **Risk:** `output()` loops until buffer drained; relies on `WriteFile` making forward progress (normally true, but partial/zero-write edge cases are sensitive).

### `sources/gaming/wine/programs/winetest/winetest.h`
- **Purpose:** Shared public interface and globals for the winetest program.
- **Important symbols:** `enum report_type`, `report()`, `send_file()`, allocation/string utility declarations, globals (`tag`, `email`, `aborting`), `MAXTAGLEN`.
- **Dependencies:** `wine/debug.h`, Win32 types (`HANDLE`, `BOOL`), std headers.
- **Integration role:** Glue contract across all C units.
- **Risk/study note:** Declares `fatal()`/`warning()` not shown in provided sources, suggesting legacy/stale declarations or implementation elsewhere.

### `sources/gaming/wine/programs/winetest/winetest.ico`
- **Purpose:** Compiled multi-resolution icon asset used by dialogs/window branding.
- **Integration role:** Embedded via `winetest.rc` as `IDI_WINE`.
- **Risk/study note:** Binary blob with multiple formats/sizes; edits should be done via source artwork/tooling, not manual patching.

### `sources/gaming/wine/programs/winetest/winetest.manifest`
- **Purpose:** Application manifest enabling modern common controls and DPI-awareness.
- **Important config:** Depends on `Microsoft.Windows.Common-Controls` v6; `<dpiAware>true</dpiAware>`.
- **Integration role:** Linked through `.rc` (`RT_MANIFEST`) to affect runtime UI behavior.
- **Risk:** `dpiAware=true` (system DPI aware) may still have scaling limitations on per-monitor-DPI systems.

### `sources/gaming/wine/programs/winetest/winetest.rc`
- **Purpose:** Defines dialogs/resources: tag prompt, email prompt, status window, about dialog, icon, manifest.
- **Important symbols:** `IDD_*` layouts and controls (`IDC_ST*`, `IDC_PB*`, `IDC_SB`, `IDABORT`, `IDHELP`).
- **Dependencies:** `resource.h`, common controls classes (`PROGRESS_CLASSA`, `STATUSCLASSNAMEA`), external files `winetest.manifest` and `winetest.ico`.
- **Integration role:** UI surface consumed by `gui.c`; also embeds executable metadata/assets.
- **Risk:** Fixed-size classic dialog layouts can clip under localization/high DPI despite manifest settings.

### `sources/gaming/wine/programs/winetest/winetest.svg`
- **Purpose:** Source vector artwork for icon/theme assets.
- **Important content:** Inkscape-authored SVG with many gradients/filters and embedded base64 PNG image variants.
- **Integration role:** Build input/source-of-truth for icon generation workflow (alongside `.ico`).
- **Risk/study note:** Very large, tool-generated XML with embedded rasters; hard to review manually and prone to noisy diffs if edited in GUI tools.

