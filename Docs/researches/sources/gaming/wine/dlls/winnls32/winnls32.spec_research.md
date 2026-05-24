# Research: sources/gaming/wine/dlls/winnls32/winnls32.spec

Source group: `group-019788-3175b55fc82a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/winnls32/Makefile.in`

**Purpose**  
Build recipe for Wine’s `winnls32.dll` module.

**Important symbols/configuration**  
- `MODULE = winnls32.dll`: declares DLL target name.  
- `IMPORTLIB = winnls32`: generates/imports the corresponding import library.  
- `EXTRADLLFLAGS = -Wb,--prefer-native`: marks this DLL as preferring native implementation when available.  
- `SOURCES = winnls.c`: single C translation unit for this module.

**Dependencies**  
- Wine build system (`Makefile.in` conventions, `-Wb` Wine build flags).  
- Source file `winnls.c`.

**Integration role**  
- Defines how `winnls32` is produced and linked into Wine’s DLL set.  
- The `prefer-native` flag indicates this module is likely a compatibility shim where native behavior is desirable.

**Risks**  
- Single-source minimal implementation suggests limited fallback behavior if native DLL is absent.  
- `prefer-native` can hide incomplete builtin behavior until native is unavailable.

**Study notes**  
- Check how Wine loader resolves `prefer-native` for this module in practice.  
- Compare with other legacy IME/NLS-related Wine DLLs for consistency.

---

## FILE: `sources/gaming/wine/dlls/winnls32/winnls.c`

**Purpose**  
Implements two exported `WINNLS32` APIs with stub-like behavior.

**Important symbols/configuration**  
- `BOOL WINAPI WINNLS32GetEnableStatus(HWND hWnd)` returns `FALSE` unconditionally.  
- `BOOL WINAPI WINNLS32EnableIME(HWND hWnd, BOOL fEnable)` returns `!fEnable` (comment indicates this is a fake previous-status return).  
- Includes: `windef.h`, `winbase.h`, `winnls32.h`.

**Dependencies**  
- Windows type/ABI headers (`HWND`, `BOOL`, `WINAPI`).  
- Export/signature contract defined by `winnls32.spec`.

**Integration role**  
- Provides builtin fallback implementation for a small subset of `winnls32` exports.  
- Behavior is deterministic and minimal, likely to satisfy callers expecting symbol presence rather than full IME state management.

**Risks**  
- Semantics likely inaccurate versus native Windows behavior (explicit TODO-like comment confirms uncertainty).  
- Ignoring `hWnd` and not tracking IME state can break apps relying on real enable/disable status transitions.

**Study notes**  
- Validate expected return semantics of `WINNLS32EnableIME` against native API docs/tests.  
- Add conformance tests if this DLL is exercised by East Asian input workflows.

---

## FILE: `sources/gaming/wine/dlls/winnls32/winnls32.spec`

**Purpose**  
Export table for `winnls32.dll`, mapping ordinals to implemented or stubbed entry points.

**Important symbols/configuration**  
- Implemented exports:  
  - Ordinal `1`: `WINNLS32EnableIME(long long)`  
  - Ordinal `2`: `WINNLS32GetEnableStatus(long)`  
- Stubbed exports: `WINNLS32GetIMEHotKey`, `IMP32GetIME`, `IMP32QueryIME`, `IMP32SetIME`, `IME32SendIMEMessageEx` (ordinals `3, 21, 22, 23, 41`).

**Dependencies**  
- Must match function names/signatures in `winnls.c` and `winnls32.h`.  
- Wine spec/loader machinery for ordinal/name exports and stub dispatch.

**Integration role**  
- Establishes ABI surface expected by applications loading `winnls32`.  
- Signals that most APIs are currently placeholders, with only two active implementations.

**Risks**  
- Stubbed high-level IME functions can cause runtime `stub` failures for apps that require them.  
- Signature drift between `.spec` and C prototypes would produce subtle calling issues.

**Study notes**  
- Cross-check which real-world apps import these ordinals/names.  
- Prioritize non-stub implementations by observed import frequency and crash telemetry.

