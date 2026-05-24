# Research: sources/gaming/wine/dlls/windebug.dll16/windebug.dll16.spec

Source group: `group-019650-7faee7b8f239`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/windebug.dll16/Makefile.in`
- **Purpose:** Defines build metadata for Wine’s 16-bit `windebug` DLL module.
- **Important symbols/config:**  
  - `MODULE = windebug.dll16` selects module name/output identity.  
  - `EXTRADLLFLAGS = -m16` forces 16-bit build mode.  
  - `SOURCES = windebug.c` declares the only compilation unit.
- **Dependencies:** Relies on Wine’s `Makefile.in`-driven build system and toolchain support for 16-bit targets.
- **Integration role:** Build glue that registers this component into Wine’s DLL set as a legacy 16-bit module.
- **Risks:** 16-bit build path is niche/fragile; single-source module means all runtime behavior is concentrated in one stub-heavy file.
- **Study notes:** Confirm how `-m16` is handled in current toolchain/config and whether this module is always built or conditionally included.

### `sources/gaming/wine/dlls/windebug.dll16/windebug.c`
- **Purpose:** Implements `WinNotify16`, the exported 16-bit WINDEBUG notification entrypoint, mostly as a stub.
- **Important symbols/config:**  
  - `WINE_DEFAULT_DEBUG_CHANNEL(dll)` sets debug channel to `dll`.  
  - `void WINAPI WinNotify16(CONTEXT *context)` is the core function.  
  - Uses `LOWORD(context->Eax)` as operation selector.  
  - Emits `FIXME` log for each call; most opcodes are no-op placeholders.  
  - For opcode `0x0050`, sets carry flag via `context->EFlags |= 0x0001` (error indication).
- **Dependencies:** `windef.h` (types/macros like `CONTEXT`, `WINAPI`, `LOWORD`) and `wine/debug.h` (logging macros).
- **Integration role:** Compatibility shim for old 16-bit debug API interactions; preserves call surface without full behavior.
- **Risks:**  
  - Behavior is undocumented in comments (“without any docu”), so semantics may diverge from Windows.  
  - Most cases are unimplemented (“do something complicated”), potentially breaking apps that depend on real behavior.  
  - Error signaling only implemented for one case (`0x0050`), possibly incomplete.
- **Study notes:** Track callsites and expected AX operation codes in legacy apps/tests; compare with native behavior docs or historical Wine notes before implementing missing branches.

### `sources/gaming/wine/dlls/windebug.dll16/windebug.dll16.spec`
- **Purpose:** Declares exported 16-bit WINDEBUG DLL entrypoints and calling conventions.
- **Important symbols/config:**  
  - `1 stub WINDEBUG` exports ordinal 1 as stub.  
  - `# 2 stub WEP` is commented out (not exported currently).  
  - `3 pascal -register WinNotify() WinNotify16` exports ordinal 3 (`WinNotify`) with Pascal/register convention mapped to C symbol `WinNotify16`.
- **Dependencies:** Wine spec-file loader/export mechanism and 16-bit thunk/calling-convention support.
- **Integration role:** ABI contract layer between 16-bit callers and the C implementation.
- **Risks:** Stubbed/absent exports can satisfy linking but fail at runtime behaviorally; calling-convention mismatch would be high-impact if spec and implementation diverge.
- **Study notes:** Verify ordinal expectations from historical WINDEBUG consumers and confirm whether omitted `WEP` is intentional compatibility policy or technical debt.

