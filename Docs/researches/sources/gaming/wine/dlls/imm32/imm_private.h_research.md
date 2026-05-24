# Research: sources/gaming/wine/dlls/imm32/imm_private.h

Source group: `group-018908-5be3901b7c87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/imm32/Makefile.in`
- **Purpose:** Build definition for Wine’s `imm32.dll` module (Input Method Manager layer).
- **Important config:**  
  - `MODULE = imm32.dll`, `IMPORTLIB = imm32`  
  - `SOURCES = ime.c imm.c` (core implementation split between default IME behavior and IMM API plumbing)  
  - `VER_PRODUCTVERSION = 5,1,2600,2180` (Windows XP-era version identity for compatibility).
- **Dependencies:** Static imports from `user32`, `gdi32`, `advapi32`, `kernelbase`, `win32u`; delayed import `ole32` (matches lazy COM/spy init paths in `imm.c`).
- **Integration role:** Connects IMM API surface to Wine user/input subsystems and registry/config APIs.
- **Risks/study notes:** Delay-loading `ole32` means COM-related code paths must tolerate unavailable symbols until first use.

## `sources/gaming/wine/dlls/imm32/ime.c`
- **Purpose:** Built-in/default IME implementation used when a real layout IME DLL is absent or fallback is needed.
- **Important symbols/configuration:**  
  - `is_ime_hkl()` heuristically detects IME layouts (language list + `0xe000` high-bit pattern).  
  - `struct ime_private { in_composition, hfont }` stored in `INPUTCONTEXT.hPrivate`.  
  - `ImeInquire` registers UI class `"Wine IME"` and advertises IME capabilities (`IME_PROP_UNICODE | IME_PROP_AT_CARET`, etc.).
- **Core behavior:**  
  - Maintains composition/result strings via `ImmLockIMCC`/`ImmReSizeIMCC`.  
  - Generates `WM_IME_*` message sequences from driver callbacks in `ImeToAsciiEx`.  
  - Owns IME UI popup painting/positioning (`ime_ui_paint`) for caret/default placement policies.
- **Dependencies:** Strong coupling to IMM context handles (`HIMC/HIMCC`), Win32 painting/windowing, and `NtUserMessageCall(...NtUserImeDriverCall...)`.
- **Integration role:** Acts as fallback IME backend and as message producer for app-visible IMM events.
- **Risks/study notes:**  
  - Many APIs are stubs/semi-stubs (`ImeConfigure`, conversion list, word registration, escape/menu APIs).  
  - Fixed local `TRANSMSG[10]` buffers can drop messages (explicit FIXME warns).  
  - Composition UI behavior is heuristic and may diverge from native IME edge cases.

## `sources/gaming/wine/dlls/imm32/imm.c`
- **Purpose:** Main IMM32 API implementation and dispatcher between app-facing `Imm*` exports and per-layout IME backends.
- **Important symbols/configuration:**  
  - `struct ime`: loaded IME module, proc table (`pIme*`), HKL binding, cached `IMEINFO`, UI class.  
  - `struct imc`: per-input-context runtime state (locks, `INPUTCONTEXT`, selected IME, pending vkey, UI hwnd).  
  - Global `ime_list` + `ime_cs` lock for IME lifetime/caching.
- **Core architecture:**  
  - Dynamic IME loading from registry (`ImmGetIMEFileNameW`), with fallback to internal `imm32` IME implementation (`ime.c`).  
  - Per-thread/per-context lifecycle: create, associate, activate/deactivate, destroy; saves/restores IME-private context per HKL switches.  
  - ANSI/Unicode bridge wrappers across many APIs (`ImmConfigureIME[A/W]`, conversion list, register word, escape, composition string retrieval).  
  - Message pipeline: `ImmProcessKey` → `ImmTranslateMessage`/`ImeToAsciiEx` → queued/post/sent `WM_IME_*`.
- **Dependencies:** `win32u`/`NtUser*` input-context syscalls, registry (`advapi32`), GDI/user window messaging, delayed COM init hooks (`ole32` initialize spy).
- **Integration role:** Central compatibility layer that emulates Windows IMM behavior while abstracting backend IME DLL differences.
- **Risks/study notes:**  
  - Significant stub surface (`ImmGetGuideLine*`, soft keyboard, hotkeys, Cicero helpers), so app compatibility varies.  
  - Complex lock/lifetime interplay (`ImmLockIMC`, IME refcount, cached contexts) is error-prone for race/leak regressions.  
  - Several translation paths depend on ACP/DBCS assumptions; nontrivial correctness risk for multibyte edge cases.

## `sources/gaming/wine/dlls/imm32/imm32.spec`
- **Purpose:** Export map for `imm32.dll`, defining which symbols are implemented, forwarded, or stubbed.
- **Important symbols/configuration:**  
  - Broad `Imm*` export coverage; many `CtfImm*` and legacy helper entries marked `stub`.  
  - Aliases/forwards present (e.g., `ImmDisableIME`/`ImmDisableIme` → `NtUserDisableThreadIme`; `ImmGetCompositionString` aliasing A variant).  
  - Includes Wine internal extension `__wine_ime_wnd_proc`.
- **Dependencies:** Export ABI contract with Wine loader and Windows binaries expecting IMM32 entry points.
- **Integration role:** Ensures binary compatibility at symbol/ordinal calling-convention level.
- **Risks/study notes:** Stubbed exports can satisfy linking but fail behaviorally at runtime; spec must stay synchronized with `imm.c` implementations.

## `sources/gaming/wine/dlls/imm32/imm_private.h`
- **Purpose:** Internal shared header for `imm.c`/`ime.c` with includes, globals, and debug helpers.
- **Important symbols/configuration:**  
  - Declares shared globals: `imm32_module`, registered `WM_MSIME_*` message IDs.  
  - `debugstr_wm_ime()` maps standard and MSIME message IDs to readable trace strings.
- **Dependencies:** Pulls in IMM, NTUSER, COM, registry, debug/list infrastructure headers.
- **Integration role:** Common contract between the IMM core and default IME backend; keeps tracing consistent.
- **Risks/study notes:** Message-name helper depends on runtime-registered `WM_MSIME_*` values; tracing clarity depends on initialization timing (`init_messages`).

