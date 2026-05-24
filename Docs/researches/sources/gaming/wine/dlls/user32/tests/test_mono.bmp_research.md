# Research: sources/gaming/wine/dlls/user32/tests/test_mono.bmp

Source group: `group-019560-fc7033a9c1f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/user32/tests/sysparams.c`

**Purpose**
- Large Wine `user32` conformance test suite for `SystemParametersInfo*`, `GetSystemMetrics*`, display settings APIs, and DPI-awareness behavior.
- Verifies both functional return values and side effects: registry persistence, broadcast/configuration messages, and metric derivations.

**Important symbols / configuration**
- Dynamic function pointers for optional/newer APIs (e.g., `pSetThreadDpiAwarenessContext`, `pSystemParametersInfoForDpi`, `pGetDpiForWindow`), enabling version-tolerant tests.
- Global state for test orchestration:
  - `strict`, `dpi`, `real_dpi`
  - message tracking (`change_counter`, `change_last_param`)
  - display-change synchronization (`displaychange_sem`, `displaychange_ok`)
- Extensive registry key/value constants mapping many `SPI_SET*` actions.
- Core helpers:
  - `test_error_msg()` for skip/fail triage by `GetLastError()`
  - `_test_reg_key()` / macros for registry assertions
  - `metricfromreg()` and `lffromreg()` for registry-to-metric/font conversions
  - `run_in_process_()` for process-isolated DPI process-context tests

**Dependencies**
- Win32 subsystems: window messaging, display config, registry, GDI text/font metrics, monitor enumeration, DPI APIs.
- Wine test framework (`wine/test.h`) macros (`ok`, `skip`, `todo_wine`, `broken`, etc.).
- Relies on interactive desktop availability and permission to mutate desktop/user settings.

**Integration role**
- Acts as a high-value compatibility guardrail for Wine `user32` behavior across Windows versions.
- Encodes many real-world quirks (Win95/XP/7/10/11 differences) through `broken()` / `todo_wine`, preserving known divergence documentation.
- Validates cross-API consistency: SPI values ↔ registry ↔ `GetSystemMetrics` ↔ window/DPI mapping behavior.

**Risks / fragility**
- Highly environment-sensitive: display mode changes, DPI, monitor count, themes, privileges, interactive station requirements.
- Mutates user-visible settings (wallpaper, work area, icon spacing, mouse/keyboard prefs); restoration is attempted but not guaranteed after failures.
- Some tests are knowingly flaky/version-dependent (`todo_wine`, long waits, optional messages).
- Contains legacy assumptions and compatibility shims that can make refactors risky without broad matrix testing.

**Study notes**
- Read as grouped subsuites:
  1. SPI set/get + registry/message side effects
  2. `GetSystemMetrics` derivation checks
  3. display/DEVMODE enumeration
  4. DPI context/window/mapping semantics
- Pay attention to “cooked vs raw” values (`NONCLIENTMETRICS`) and DPI scaling helpers (`scale_*`), which explain many non-obvious expectations.
- `START_TEST(sysparams)` is the execution map; `SysParamsThreadFunc()` runs the mutating SPI sequence, while main thread pumps messages.

---

### `sources/gaming/wine/dlls/user32/tests/test_mono.bmp`

**Purpose**
- Tiny monochrome BMP fixture for `user32` tests needing deterministic bitmap input.

**Important symbols / configuration**
- Binary BMP blob; appears to be minimal 1bpp image (very small dimensions, palette-based).

**Dependencies**
- Consumed by tests that load bitmap resources/files via Win32 image APIs (not shown in this snippet).

**Integration role**
- Stable test asset for bitmap-path coverage without external dependencies.

**Risks / fragility**
- Opaque binary fixture: easy to break accidentally, hard to review in diffs.
- If parser behavior changes (header strictness, palette handling), this file may expose regressions quickly.

**Study notes**
- Treat as a golden input; verify with a hex/BMP parser before replacing.
- Keep exact bytes unless intentionally updating expected behavior.

---

### `sources/gaming/wine/dlls/user32/tests/testdll.c`

**Purpose**
- Auxiliary test DLL exporting a hook callback used by other `user32` tests.

**Important symbols / configuration**
- `dummy_hook_proc(int code, WPARAM wp, LPARAM lp)` returns `CallNextHookEx(...)`.
- Contains `#pragma makedep testdll` (under `#if 0`) to support Wine build metadata tooling.

**Dependencies**
- Win32 hook chain API (`CallNextHookEx`).
- Built as DLL export defined by matching `.spec`.

**Integration role**
- Provides a minimal external module for tests that must load/call hook procs from a DLL boundary.

**Risks / fragility**
- Very low logic risk; main risk is ABI/export mismatch with `.spec` or calling convention drift.

**Study notes**
- Keep signature/calling convention aligned with `.spec` and expected hook proc ABI.

---

### `sources/gaming/wine/dlls/user32/tests/testdll.spec`

**Purpose**
- Wine `.spec` export definition for `testdll`.

**Important symbols / configuration**
- `@ stdcall dummy_hook_proc(long ptr ptr)` defines exported symbol and stdcall argument layout.

**Dependencies**
- Must stay synchronized with `testdll.c` function signature and calling convention.

**Integration role**
- Enables dynamic linking/export resolution in tests that consume `testdll`.

**Risks / fragility**
- Any mismatch here can cause runtime load/call failures that look like hook/test bugs.

**Study notes**
- When changing hook proc types, update `.c` and `.spec` together; verify with test loader paths.

