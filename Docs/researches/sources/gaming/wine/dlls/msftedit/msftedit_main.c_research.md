# Research: sources/gaming/wine/dlls/msftedit/msftedit_main.c

Source group: `group-019072-36412f5f43ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msftedit/Makefile.in`

**Purpose**
- Build definition for `msftedit.dll` in Wine’s `dlls/msftedit` component.

**Important symbols/configuration**
- `MODULE = msftedit.dll`: output module name.
- `IMPORTS = uuid riched20`: links/imports against Wine’s `uuid` and `riched20` DLLs.
- `EXTRADLLFLAGS = -Wb,--prefer-native`: signals preference for native implementation when available.
- Version metadata:
  - `VER_FILEDESCRIPTION_STR = "Rich Text Edit Control"`
  - `VER_PRODUCTVERSION = 5,41,15,1509`
- `SOURCES = msftedit_main.c`: only one compilation unit here.

**Dependencies**
- Hard dependency on `riched20` at build/import level.
- `uuid` import suggests COM/GUID symbol usage compatibility.

**Integration role**
- Defines `msftedit` as a thin wrapper DLL around RichEdit/TextServices functionality largely provided by `riched20`.

**Risks**
- `--prefer-native` may cause behavior differences between native/builtin environments.
- Single-source minimal wrapper means most behavior correctness is delegated externally.

**Study notes**
- Pair this file with `msftedit.spec` to understand what is forwarded vs implemented locally.
- Version strings may matter for app compatibility checks.

---

## `sources/gaming/wine/dlls/msftedit/msftedit.spec`

**Purpose**
- Export table specification for `msftedit.dll`: declares exported symbols, forwarded exports, and stubs.

**Important symbols/configuration**
- Forwarded COM/IID exports:
  - `IID_IRichEditOle`, `IID_IRichEditOleCallback`
  - `IID_ITextServices`, `IID_ITextHost`, `IID_ITextHost2` (from `riched20`)
- Forwarded API exports to `riched20`:
  - `CreateTextServices(ptr ptr ptr)`
  - `REExtendedRegisterClass()`
  - `RichEdit10ANSIWndProc(...)`
  - `RichEditANSIWndProc(...)`
- Local/private export:
  - `DllGetVersion(ptr)` marked `-private`.
- Stubbed/unimplemented entries:
  - `SetCustomTextOutHandlerEx`
  - `RichEditWndProc`
  - `RichListBoxWndProc`
  - `RichComboBoxWndProc`

**Dependencies**
- Strong runtime dependency on `riched20` for core text services and window proc behavior.

**Integration role**
- Acts as ABI surface shim: apps targeting `msftedit` can resolve expected symbols while actual logic is mostly routed to `riched20`.

**Risks**
- Stub exports can break apps expecting full behavior.
- Forwarding correctness tightly couples this DLL’s API behavior to `riched20` implementation details/compatibility.

**Study notes**
- Validate which stubs are ever called by target applications.
- Compare with native `msftedit` export set for compatibility gaps.

---

## `sources/gaming/wine/dlls/msftedit/msftedit_main.c`

**Purpose**
- Minimal DLL lifecycle handler (`DllMain`) for `msftedit`; ensures `riched20.dll` is explicitly loaded.

**Important symbols/configuration**
- `DllMain(HINSTANCE inst, DWORD reason, LPVOID reserved)`
- Static module handle: `static HMODULE richedit;`
- `DLL_PROCESS_ATTACH`:
  - `LoadLibraryW(L"riched20.dll")`
  - `DisableThreadLibraryCalls(inst)`
- `DLL_PROCESS_DETACH`:
  - `FreeLibrary(richedit)`

**Dependencies**
- Direct runtime dependency on `riched20.dll`.
- Includes Win32 headers plus RichEdit/TextServices/COM-related headers (`richedit.h`, `textserv.h`, `oleidl.h`, etc.), though only lifecycle APIs are used in this file.

**Integration role**
- Guarantees `riched20` attach-time side effects (notably class registration) occur before `msftedit` usage.
- Complements `.spec` forwarding model by preparing required backend DLL early.

**Risks**
- No null-check around `LoadLibraryW`; detach path still calls `FreeLibrary(richedit)` (safe for `NULL` on Windows, but worth confirming Wine behavior).
- Assumes class registration/initialization in `riched20` occurs during its attach, which is implicit coupling.

**Study notes**
- Main behavior is load-order management, not feature logic.
- For debugging RichEdit class registration issues, this `LoadLibraryW` path is the first place to inspect.

