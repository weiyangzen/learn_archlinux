# Research: sources/gaming/wine/dlls/keyboard.drv16/keyboard.drv16.spec

Source group: `group-018969-f242db8b58a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/keyboard.drv16/Makefile.in`
- **Purpose:** Build definition for Wine’s 16-bit keyboard driver module.
- **Important configuration:**
  - `MODULE = keyboard.drv16` names the produced 16-bit driver DLL.
  - `EXTRADLLFLAGS = -m16` forces 16-bit build mode.
  - `IMPORTS = user32` links to Win32 user APIs used by the 16-bit wrapper layer.
  - `SOURCES = keyboard.c` shows the implementation is a single C source file.
- **Dependencies:** Wine build system + `user32` import library.
- **Integration role:** Declares this component as a thin compatibility driver in Wine’s 16-bit subsystem.
- **Risks:** Minimal build surface, but hard dependency on 16-bit toolchain support and `user32` ABI compatibility.
- **Study notes:** Good entry point for understanding legacy module wiring (`.drv16` naming, 16-bit flags, import model).

---

### `sources/gaming/wine/dlls/keyboard.drv16/keyboard.c`
- **Purpose:** Implements 16-bit `KEYBOARD` driver exports, mostly as wrappers around modern Win32 keyboard/charset APIs.
- **Important symbols/configuration:**
  - `WINE_DEFAULT_DEBUG_CHANNEL(keyboard)` enables logging channel.
  - `KBINFO` is `#pragma pack(push,1)` packed for 16-bit structure compatibility.
  - Key exported functions: `Inquire16`, `Enable16`, `Disable16`, `ToAscii16`, conversion functions (`AnsiToOem16`, `OemToAnsi16`, buffer variants), key mapping/query functions (`OemKeyScan16`, `VkKeyScan16`, `GetKeyboardType16`, `MapVirtualKey16`, `GetKBCodePage16`, `GetKeyNameText16`).
- **Behavior highlights:**
  - `Inquire16` hardcodes ranges to zero and `StateSize = 16`, returns `sizeof(KBINFO)`.
  - `Enable16` clears 256-byte key-state array.
  - Most functions directly forward to `A`-suffix Win32 APIs.
  - `SetSpeed16` and `ScreenSwitchEnable16` are explicit stubs (`FIXME`, sentinel return `0xffff` / no-op).
- **Dependencies:** Win32 headers/APIs (`winuser`, `CharToOemA`, `OemToCharA`, `ToAscii`, etc.), Wine 16-bit support header (`wine/winuser16.h`), Wine debug infra.
- **Integration role:** Compatibility shim translating 16-bit KEYBOARD.DRV contract to Wine/Win32 runtime behavior.
- **Risks/limitations:**
  - Stubbed functions can break apps depending on keyboard speed/screen-switch semantics.
  - Uses ANSI APIs, so behavior is codepage-dependent and non-Unicode.
  - `Inquire16` appears minimalistic; some legacy apps may expect richer keyboard range metadata.
  - Potential width/sign truncation at 16-bit boundaries (`INT16`, `UINT16`, `WORD`).
- **Study notes:** Compare each wrapper’s expected 16-bit semantics to underlying Win32 return conventions; stubs and hardcoded metadata are likely compatibility hotspots.

---

### `sources/gaming/wine/dlls/keyboard.drv16/keyboard.drv16.spec`
- **Purpose:** Export table mapping legacy ordinal-based KEYBOARD driver entry points to C implementations/stubs.
- **Important symbols/configuration:**
  - Ordinals `1..7`, `100`, `128..135` map to implemented functions in `keyboard.c`.
  - Many entries are declared `pascal -ret16`, signaling 16-bit calling/return conventions.
  - Several ordinals are `stub` (`INQUIREEX`, `TOASCIIEX`, `VKKEYSCANEX`, etc.); some are commented out (`#8 WEP`, `#126`, `#127`, `#136`, `#137`).
- **Dependencies:** Wine spec-loader machinery for 16-bit modules and ordinal dispatch.
- **Integration role:** ABI contract surface for old Windows apps that call KEYBOARD.DRV by ordinal/name.
- **Risks/limitations:**
  - Stubbed or omitted ordinals indicate incomplete compatibility for advanced/extended keyboard APIs.
  - Any mismatch between spec prototypes and C signatures can cause hard-to-debug stack/calling convention failures.
- **Study notes:** Treat this file as authoritative ABI map; when debugging app failures, verify ordinal usage first, then trace to wrapper implementation/stub status.

