# Research: sources/gaming/wine/dlls/user32/tests/winstation.c

Source group: `group-019561-7697ec78a587`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/user32/tests/text.c`

- **Purpose:** Large conformance suite for USER32 text APIs, mainly `DrawText*`/`DrawTextEx*`, tab expansion metrics, `DrawStateA`, and OEM/ANSI/Unicode conversion helpers. It codifies many edge-case Windows behaviors (including legacy NT4/2000/XP divergences).
- **Important symbols/configuration:** `MODIFIED` / `EMPTY` rect macros; `conform_xp` gate for behavior drift; `DRAWTEXTPARAMS` (`cbSize`, margins, `iTabLength`, `uiLengthDrawn`); exhaustive flag combos (`DT_CALCRECT`, `DT_SINGLELINE`, `DT_WORDBREAK`, `DT_EDITCONTROL`, `DT_EXPANDTABS`, `DT_TABSTOP`, etc.); invalid-handle probes with `0xdeadbeef`.
- **Dependencies:** USER32/GDI/windowing primitives (`CreateWindowExA`, `GetDC`, fonts, map modes), NLS conversion (`MultiByteToWideChar`), Wine test harness (`ok`, `broken`, `win_skip`, `trace`).
- **Integration role:** Acts as behavioral contract for Wine’s text layout/formatting and conversion paths across ANSI/Wide entry points; catches regressions in rectangle computation, return values, length-drawn semantics, and error handling.
- **Risks:** Highly environment-sensitive (font metrics, code page, map mode, legacy platform quirks); many assertions allow historical exceptions, so tightening implementation may require adjusting `broken()/win_skip` expectations carefully.
- **Study notes:** Focus on patterns where `DrawTextA` vs `DrawTextExA` and `A` vs `W` are compared directly; these are strongest compatibility anchors. The `uiLengthDrawn` and tab-stop blocks are especially useful for validating layout parser behavior.

## `sources/gaming/wine/dlls/user32/tests/uitools.c`

- **Purpose:** Targeted tests for rectangle/UI utility APIs: `FillRect`, `SubtractRect`, `EqualRect`, `IsRectEmpty`, `SetRect`.
- **Important symbols/configuration:** `WINE_NO_INLINE_RECT` (forces API call paths rather than inline rect helpers); explicit geometry fixtures, including negative and degenerate rects; destination-aliasing checks in `SubtractRect`.
- **Dependencies:** USER32/GDI basic DC/bitmap/brush operations and rectangle APIs; Wine test macros.
- **Integration role:** Provides low-level correctness baseline for ubiquitous geometry helpers used by higher-level painting/layout code.
- **Risks:** Small suite but sensitive to exact Win32 semantics for malformed rects and aliasing (`dest == src`). One test appears to validate aliased `SubtractRect` but inspects `rectr`, so this area merits careful reading when debugging failures.
- **Study notes:** Good quick sanity target when touching rectangle normalization/subtraction logic; failures here often indicate foundational geometry regressions.

## `sources/gaming/wine/dlls/user32/tests/winstation.c`

- **Purpose:** Comprehensive conformance tests for window station/desktop object lifecycle, handle semantics, enumeration, security/query APIs, input desktop behavior, and foreground-window behavior across desktops.
- **Important symbols/configuration:** `DESKTOP_ALL_ACCESS` local define; dynamic `NtQueryObject` (`pNtQueryObject`); recursive thread desktop-switch test; callbacks for `EnumWindowStationsA` / `EnumDesktopsA`; child-process path for invisible window-station scenario; extensive `SetLastError` invariants.
- **Dependencies:** USER32 desktop/winstation APIs, threading/process APIs, security/token APIs (`GetTokenInformation`, `GetUserObjectSecurity`), NTDLL object query, system parameters (`SPI_*`), message loop primitives.
- **Integration role:** High-value contract for Wine object-manager integration with USER32 desktop model: ownership rules, access masks, cross-thread/process behavior, and restrictions affecting input/foreground activation.
- **Risks:** Privilege- and environment-dependent (`ERROR_ACCESS_DENIED` branches), timing-sensitive (`Sleep`, async window threads), and platform-divergent (`todo_wine`, `broken`, NT4 skips). Potential flakiness around focus/desktop switching and race-prone window creation.
- **Study notes:** Separate concerns when reading: handle semantics (`test_handles`), enumeration behavior, input routing (`test_inputdesktop*`), and focus policy (`test_foregroundwindow`). The child invisible-winstation test is a useful model for isolation and metric validation.

## `sources/gaming/wine/dlls/user32/tests/wsprintf.c`

- **Purpose:** Validates legacy `wsprintfA/W` formatting semantics plus `CharUpperA`/`CharLowerA` pointer-form behavior.
- **Important symbols/configuration:** `i64_formats` matrix for `%I64`, `%I32`, `%I`, `%p` width differences on `_WIN64`; multibyte/Unicode edge cases for `%s/%S/%c/%C`; codepage-gated paths via `GetCPInfo`/`GetCPInfoExW`; `my_btowc()` helper for ACP-byte expectations.
- **Dependencies:** USER32 formatting/case APIs, NLS conversion (`WideCharToMultiByte`, `MultiByteToWideChar`, codepage info), Wine test harness.
- **Integration role:** Locks down compatibility for old-style formatting APIs still used by legacy code; ensures cross-arch numeric formatting and ACP/DBCS character handling don’t regress.
- **Risks:** Locale/codepage dependent branches can mask issues on single-byte ACP systems; behavior differences in unsupported format extensions are handled by early skip logic.
- **Study notes:** If touching formatter internals, prioritize `%I*` integer-width handling and `%S/%C` ACP conversion rules; the final `CharUpper/CharLower` tests guard a subtle ABI contract (16-bit-in/16-bit-out for pointer-encoded char form).

