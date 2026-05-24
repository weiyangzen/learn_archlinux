# Research: sources/gaming/wine/dlls/imm.dll16/imm.dll16.spec

Source group: `group-018907-ea9312e1978b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/imm.dll16/Makefile.in`

**Purpose**
- Declares build metadata for Wine’s 16-bit `imm.dll16` module (legacy Input Method Manager surface).

**Important symbols / configuration**
- `MODULE = imm.dll16`: names the produced 16-bit DLL target.
- `EXTRADLLFLAGS = -m16 -Wb,--main-module,imm32.dll`:
  - `-m16` forces 16-bit build mode.
  - `--main-module,imm32.dll` ties this DLL to `imm32.dll` as its main companion module (thunk/compat linkage intent).

**Dependencies**
- Build-time dependency on Wine’s 16-bit DLL toolchain.
- Runtime/integration dependency implied on `imm32.dll` for main-module association.

**Integration role**
- Acts as a compatibility shim layer in Wine for old 16-bit IMM entrypoints while modern behavior likely lives in 32-bit IMM paths.

**Risks**
- 16-bit path can silently rot if rarely exercised.
- Tight coupling to `imm32.dll` means interface drift there can break legacy call flows.

**Study notes**
- Next file (`imm.dll16.spec`) is critical to see exported API surface and implementation completeness.
- Check whether any non-stub exports exist elsewhere for this module.

---

### `sources/gaming/wine/dlls/imm.dll16/imm.dll16.spec`

**Purpose**
- Defines the export table (by ordinal/name) for `imm.dll16`; in this snapshot all listed exports are `stub`.

**Important symbols / configuration**
- Ordinal-based stub exports for core IMM APIs, including:
  - Context lifecycle: `IMMCREATECONTEXT`, `IMMDESTROYCONTEXT`, `IMMGETCONTEXT`, `IMMRELEASECONTEXT`, `IMMASSOCIATECONTEXT(Ex)`.
  - Composition/candidate APIs: `IMMGET/SETCOMPOSITIONSTRINGA`, `IMMGETCANDIDATELIST*`, `IMMGET/SETCOMPOSITIONWINDOW`, `IMMGET/SETCANDIDATEWINDOW`.
  - IMC/IMCC memory-style handlers: `IMMLOCKIMC`, `IMMUNLOCKIMC`, `IMMCREATEIMCC`, `IMMRESIZEIMCC`, etc.
  - Status/config/hotkey paths: `IMMGET/SETOPENSTATUS`, `IMMGET/SETCONVERSIONSTATUS`, `IMMGET/SETHOTKEY`, `IMMSIMULATEHOTKEY`.
- Commented-out ordinals (`#...`) indicate intentionally not-exported or placeholder historical entries.

**Dependencies**
- Export names align with Win16 IMM contract and likely map conceptually to `imm32`/IME infrastructure, but this file alone exposes no implementation bindings.

**Integration role**
- Provides ABI presence for legacy applications expecting Win16 IMM symbols.
- Because exports are stubs, it primarily prevents load-time missing-symbol failures rather than delivering full IMM behavior.

**Risks**
- Functional gaps are explicit: all listed functions are stubs, so runtime behavior may degrade to unimplemented paths.
- Apps depending on actual IME operations may fail, misbehave, or lose input-method features despite successful symbol resolution.

**Study notes**
- Validate stub handling behavior in Wine (return codes/logging) to estimate app compatibility impact.
- Compare with `imm32` implementations to identify which APIs could be thunked or partially implemented.
- Track ordinals carefully; legacy binaries may import by ordinal, so ordering/stability matters.

