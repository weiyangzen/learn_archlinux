# Research: sources/gaming/wine/dlls/sound.drv16/sound.drv16.spec

Source group: `group-019480-bc9dc1502440`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/sound.drv16/Makefile.in`

**Purpose**
- Defines the Wine build unit for the 16-bit sound driver module `sound.drv16`.

**Important symbols/configuration**
- `MODULE = sound.drv16`: names the produced 16-bit DLL module.
- `EXTRADLLFLAGS = -m16 -Wb,--main-module,winmm.dll`:
  - `-m16` indicates 16-bit build mode.
  - `--main-module,winmm.dll` links this legacy module to the broader multimedia stack centered on `winmm.dll`.
- `SOURCES = sound.c`: single implementation file.

**Dependencies**
- Build-system dependency on Wine’s 16-bit DLL toolchain and linker wrapper (`-Wb,...` behavior).
- Runtime coupling implied to `winmm.dll`.

**Integration role**
- Acts as a compatibility shim module in Wine’s multimedia area, exposing old 16-bit sound entry points while deferring real behavior (mostly stubs in `sound.c`).

**Risks**
- 16-bit build paths are niche and easy to break during toolchain/build-system changes.
- Tight naming/linkage assumptions to `winmm.dll` could cause load/integration regressions if main-module mapping changes.

**Study notes**
- If behavior issues appear, verify whether callers load `sound.drv16` directly or through `winmm` thunk paths.
- Confirm how Wine currently routes 16-bit multimedia APIs to 32/64-bit implementations (if at all).

---

## `sources/gaming/wine/dlls/sound.drv16/sound.c`

**Purpose**
- Implements exported 16-bit SOUND APIs, almost entirely as stubs for legacy compatibility.

**Important symbols/configuration**
- `WINE_DEFAULT_DEBUG_CHANNEL(sound)`: all diagnostics use the `sound` debug channel.
- Exported functions `*16` correspond to SOUND ordinals 1–17 (e.g., `OpenSound16`, `SetVoiceNote16`, `DoBeep16`).
- Logging style: most functions emit `FIXME(...)` and return neutral/failure placeholders.
- Notable return behavior:
  - `OpenSound16` returns `-1` (failure-like).
  - Many others return `0`.
  - `GetThresholdEvent16` returns `NULL`.
  - `StartSound16`/`StopSound16` return `0` without `FIXME`, implying silent no-op.

**Dependencies**
- Headers: `windef.h`, `winbase.h`, `wine/windef16.h`, `wine/debug.h`.
- Uses Win16 types (`INT16`, `LPINT16`, `DWORD`) and `WINAPI`.

**Integration role**
- Provides ABI surface expected by old Win16 apps/drivers, preventing missing-entry failures.
- Current implementation prioritizes loader/runtime compatibility over actual sound synthesis.

**Risks**
- Functional gap: applications relying on real voice/note/beep behavior will not work correctly.
- Return-value ambiguity (`0` as success/no-op) may mislead apps into assuming sound operations succeeded.
- Frequent `FIXME` logs can generate noisy diagnostics in legacy workloads.

**Study notes**
- Compare each stub’s return contract against historical Win16 semantics before implementing real behavior.
- Track which APIs are actually used by target apps; prioritize those for incremental implementation.
- Audit whether any higher-level Wine components already emulate these functions to avoid duplicated logic.

---

## `sources/gaming/wine/dlls/sound.drv16/sound.drv16.spec`

**Purpose**
- Declares the Win16 export table (ordinals, calling convention, signatures) for `sound.drv16`.

**Important symbols/configuration**
- Ordinals `1..17` map to functions in `sound.c` with `pascal` calling convention.
- Many entries use `-ret16`, explicitly marking 16-bit return handling.
- Signature examples:
  - `SetVoiceSound(word long word)` → `SetVoiceSound16`
  - `GetThresholdEvent()` (no `-ret16`) → pointer-returning `GetThresholdEvent16`
- `18 stub MYOPENSOUND # W1.1, W2.0`: reserved/unimplemented export kept for compatibility with historical Windows versions.

**Dependencies**
- Depends on exact function names and prototypes in `sound.c`.
- Consumed by Wine build tools to generate export/thunk metadata.

**Integration role**
- ABI contract file between Win16 callers and module implementation.
- Ensures ordinal-based linking compatibility for legacy binaries.

**Risks**
- Any mismatch between `.spec` signatures and C prototypes can cause stack/ABI corruption in 16-bit call paths.
- Changing ordinals or conventions would break binary compatibility immediately.
- Stubbed ordinal 18 may be required by some applications expecting presence (even without implementation).

**Study notes**
- Validate `.spec` vs C function declarations during modifications.
- Keep ordinal stability as a hard constraint; add new behavior behind existing ordinals only.
- If implementing missing APIs, preserve calling convention and return-width annotations exactly.

