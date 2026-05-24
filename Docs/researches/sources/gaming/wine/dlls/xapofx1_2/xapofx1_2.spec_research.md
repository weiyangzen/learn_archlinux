# Research: sources/gaming/wine/dlls/xapofx1_2/xapofx1_2.spec

Source group: `group-019877-b20e66cb2d20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/xapofx1_2/Makefile.in`

**Purpose**
- Defines how Wine builds `xapofx1_2.dll`, likely the XAPOFX 1.2 effect DLL shim/implementation layer.

**Important symbols / configuration**
- `EXTRADEFS = -DXAPOFX1_VER=2 -DXAUDIO2_VER=3`
  - Compile-time version switches that gate code paths for XAPOFX/XAudio compatibility.
- `MODULE = xapofx1_2.dll`
  - Output module identity.
- `PARENTSRC = ../xaudio2_7`
  - Reuses/shared source logic from `xaudio2_7` tree, signaling tight coupling.
- `SOURCES`
  - `xapo.c`, `xapofx.c`, `xaudio_allocator.c`, `xaudio_classes.idl` are the local compilation units and interface definitions.

**Dependencies**
- `IMPORTS = $(FAUDIO_PE_LIBS) ole32`
  - Pulls in FAudio-related PE libs plus COM base support (`ole32`).
- `EXTRAINCL = $(FAUDIO_PE_CFLAGS)`
  - Requires FAudio include/compiler flags during build.

**Integration role**
- Sits between Wine’s DLL export surface and FAudio-backed audio/effects plumbing.
- IDL source suggests COM-style class/interface registration or marshaling glue as part of module integration.

**Risks**
- Version macro mismatch (`XAPOFX1_VER`, `XAUDIO2_VER`) can silently alter ABI/behavior.
- Parent-source coupling (`../xaudio2_7`) can introduce regressions when shared code changes.
- Dependency drift in `FAUDIO_PE_*` variables can break build/link portability.

**Study notes**
- Next files to inspect for behavior: `xapofx.c` (effect creation/dispatch), `xapo.c` (base XAPO handling), `xaudio_classes.idl` (class/interface contract).
- Verify how `CreateFX` is implemented and mapped to specific effect CLSIDs.

---

### `sources/gaming/wine/dlls/xapofx1_2/xapofx1_2.spec`

**Purpose**
- Declares this DLL’s exported entry points for Wine loader/PE export generation.

**Important symbols / configuration**
- `@ cdecl CreateFX(ptr ptr)`
  - Exports `CreateFX` using `cdecl` calling convention with two pointer arguments.
  - `@` indicates ordinal-based export entry in Wine spec syntax.

**Dependencies**
- Implies caller-facing contract depends on matching function signature and calling convention in implementation (`xapofx.c`/related source).

**Integration role**
- Primary public API surface for effect object creation from client code (likely XAudio/XAPOFX consumers).

**Risks**
- Calling-convention or signature mismatch vs implementation can cause stack corruption/crashes.
- If ordinal/name mapping changes, binary compatibility with apps relying on this export can break.

**Study notes**
- Confirm exact implementation symbol and prototype match in source.
- Check whether export forwards into FAudio-backed factory logic and how errors are surfaced.

