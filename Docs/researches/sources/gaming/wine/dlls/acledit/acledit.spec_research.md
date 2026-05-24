# Research: sources/gaming/wine/dlls/acledit/acledit.spec

Source group: `group-018415-ec812a1d52e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/acledit/Makefile.in`
- **Purpose**: Declares build metadata for Wine’s `acledit.dll` module.
- **Important symbols/configuration**:
  - `MODULE = acledit.dll`: names the produced DLL.
  - `EXTRADLLFLAGS = -Wb,--prefer-native`: requests Wine loader behavior that prefers native Windows DLL when available.
  - `SOURCES = main.c`: only one C source is compiled into this module.
- **Dependencies**: Implicitly depends on Wine build system rules and whatever headers/libs `main.c` includes.
- **Integration role**: Registers `acledit` as a Wine DLL shim with minimal compiled code, likely to satisfy app imports.
- **Risks**:
  - `--prefer-native` can mask Wine implementation gaps during testing because native DLL may be used instead.
  - Single-source/stub-heavy module suggests limited functionality.
- **Study notes**:
  - Compare with other Wine stub DLL Makefiles to confirm this is a compatibility placeholder pattern.
  - Check if any build-time conditions alter `prefer-native` behavior in parent make logic.

---

### `sources/gaming/wine/dlls/acledit/acledit.spec`
- **Purpose**: Defines exported entry points and ordinals for `acledit.dll`.
- **Important symbols/configuration**:
  - Ordinals `1,2,3,6,7,8` are `stub` exports (`EditAuditInfo`, `EditOwnerInfo`, etc.).
  - `4 stdcall FMExtensionProcW(long long long)`: only non-stub public export mapped to implemented function.
  - `5 stdcall -private DllMain(long long ptr)`: private DLL entrypoint export.
- **Dependencies**:
  - Wine spec/PE export generation pipeline.
  - Function signatures must match calling conventions expected by Windows callers.
- **Integration role**: Provides ABI compatibility (ordinals + names) so binaries linking against `acledit.dll` can load.
- **Risks**:
  - Stubbed ACL editor APIs may break software needing real ACL UI/editor behavior.
  - Ordinal/signature mismatch would cause runtime crashes or unresolved imports (not indicated here, but key sensitivity).
- **Study notes**:
  - Cross-check with native `acledit.dll` export table to validate completeness/order.
  - Track which applications call the stubbed functions to prioritize implementation.

---

### `sources/gaming/wine/dlls/acledit/main.c`
- **Purpose**: Minimal implementation for the `acledit` DLL, currently only `FMExtensionProcW`.
- **Important symbols/configuration**:
  - `WINE_DEFAULT_DEBUG_CHANNEL(acledit)`: enables categorized debug logging.
  - `LONG WINAPI FMExtensionProcW(HWND, WPARAM, LPARAM)`: logs `FIXME` stub message and returns `0`.
- **Dependencies**:
  - Windows type/function headers: `windef.h`, `winbase.h`, `winuser.h`, `wfext.h`.
  - Wine debug infrastructure via `wine/debug.h`.
- **Integration role**: Serves as callable placeholder for file-manager extension callback export, enough for load/link paths.
- **Risks**:
  - Always-return-`0` stub may lead to silent feature no-op or incorrect control flow in callers.
  - `FIXME` indicates unimplemented behavior; heavy call frequency could spam logs.
- **Study notes**:
  - Investigate expected `FMExtensionProcW` contract in `wfext.h`/Windows docs to infer correct return semantics.
  - If implementing, start with minimal event handling for common `wEvent` values rather than full ACL editor behavior.

