# Research: sources/gaming/wine/dlls/mouse.drv16/mouse.drv16.spec

Source group: `group-019038-fa668301b69e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/mouse.drv16/Makefile.in`

**Purpose**
- Build recipe for Wine’s 16-bit mouse driver module (`mouse.drv16`).

**Important symbols / configuration**
- `MODULE = mouse.drv16`: names the produced 16-bit driver DLL.
- `IMPORTS = user32`: links against Win32 user subsystem APIs (even though implementation here is minimal).
- `EXTRADLLFLAGS = -m16`: forces 16-bit build mode.
- `VER_FILEDESCRIPTION_STR = "Wine mouse driver"`: version/resource description metadata.
- `SOURCES = mouse.c`: single compilation unit.

**Dependencies**
- Wine build system conventions (`Makefile.in` variables).
- `user32` import at link/load level.

**Integration role**
- Defines how this legacy driver is packaged into Wine’s driver set for 16-bit compatibility paths.

**Risks**
- Only one source file means all behavior is centralized; any ABI/export mismatch will break runtime consumers.
- 16-bit build flag implies stricter ABI/packing expectations and potential fragility on toolchain changes.

**Study notes**
- Cross-check with `.spec` and function signatures in `mouse.c` to ensure export ordinals/calling conventions stay aligned.
- Useful anchor for understanding how Wine keeps minimal 16-bit driver shims buildable.

---

## `sources/gaming/wine/dlls/mouse.drv16/mouse.c`

**Purpose**
- Implements a minimal 16-bit `MOUSE` driver API surface for compatibility.

**Important symbols / configuration**
- `#pragma pack(push,1)` + `MOUSEINFO`: tightly packed structure for 16-bit ABI compatibility.
- `Inquire16(LPMOUSEINFO)`:
  - Reports mouse presence and static capabilities.
  - Key fields: `msExist=TRUE`, `msRelative=FALSE`, `msNumButtons=2`, `msRate=34`.
  - Returns `sizeof(MOUSEINFO)`.
- `Enable16(FARPROC16 proc)` and `Disable16(void)`:
  - No-op stubs.
- Includes 16-bit Wine headers: `wine/winbase16.h`, `wine/winuser16.h`.

**Dependencies**
- Windows/Wine type system (`BYTE`, `WORD`, `FARPROC16`, `WINAPI`).
- Assumes caller passes valid writable `LPMOUSEINFO` (no null check).

**Integration role**
- Supplies callable entry points mapped by ordinal via `mouse.drv16.spec`.
- Gives old 16-bit software/control components enough behavior to detect a mouse driver without full hardware/event logic.

**Risks**
- `Inquire16` dereferences `mouseInfo` unconditionally; invalid pointer can crash.
- Hardcoded capability values may diverge from expectations of some legacy apps.
- `Enable16`/`Disable16` being empty means no callback/event hookup despite API presence.

**Study notes**
- Packing is critical; removing/changing it could break binary compatibility.
- No runtime state is maintained, indicating this module is primarily a compatibility stub, not a functional input backend.

---

## `sources/gaming/wine/dlls/mouse.drv16/mouse.drv16.spec`

**Purpose**
- Declares exported 16-bit driver entry points and ordinals for Wine loader/ABI compatibility.

**Important symbols / configuration**
- Ordinal exports:
  - `1 pascal -ret16 Inquire(ptr) Inquire16`
  - `2 pascal -ret16 Enable(segptr) Enable16`
  - `3 pascal -ret16 Disable() Disable16`
- Stubbed/unimplemented ordinals:
  - `4 MOUSEGETINTVECT`
  - `5 GETSETMOUSEDATA`
  - `7 POWEREVENTPROC`
- Comment indicates `CPLAPPLET` intentionally not exported/stubbed at ordinal 6 to avoid Control Panel assuming implementation.

**Dependencies**
- Wine `.spec` format and 16-bit calling convention metadata (`pascal`, `-ret16`, `segptr`).

**Integration role**
- ABI contract between legacy callers and the C implementations in `mouse.c`.
- Controls what legacy subsystems detect as “implemented.”

**Risks**
- Ordinal/signature drift from historical Windows expectations can break compatibility.
- Stubbed functions may satisfy load-time linking but fail behaviorally if called.
- The deliberate omission of ordinal 6 is behavior-sensitive; accidental addition could alter Control Panel behavior.

**Study notes**
- This file is the authoritative export surface; changes here require careful compatibility validation with 16-bit consumers.
- Pair spec review with call-site tracing in Wine tree to see which stubs are actually exercised.

