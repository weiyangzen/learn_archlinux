# Research: sources/gaming/wine/dlls/msftedit/tests/Makefile.in

Source group: `group-019073-352ca7e9b6f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/msftedit/tests/Makefile.in`
- **Purpose**: Defines the Wine test module for `msftedit` OLE/TOM behavior.
- **Important symbols/configuration**:
  - `TESTDLL = msftedit.dll`: binds tests to the `msftedit` target.
  - `IMPORTS = ole32 oleaut32 user32`: explicit runtime link dependencies for COM/OLE, automation, and windowing.
  - `SOURCES = richole.c`: single test source file in this group.
- **Dependencies**: Wine test build system + Windows-style DLL import libs listed above.
- **Integration role**: Entry point in test build wiring; ensures `richole.c` is compiled and executed in the `msftedit` test suite.
- **Risks**:
  - Missing/changed import requirements can cause link/runtime failures.
  - Narrow source list means all coverage here is concentrated in one file.
- **Study notes**:
  - If expanding coverage, this is where new test C files and extra imports must be registered.

### `sources/gaming/wine/dlls/msftedit/tests/richole.c`
- **Purpose**: Validates `IRichEditOle` and related Text Object Model interfaces (`ITextDocument`, `ITextSelection`, `ITextDocument2`, `ITextDocument2Old`) for `msftedit`.
- **Important symbols/configuration**:
  - `msftedit_hmodule`: loaded via `LoadLibraryA("msftedit.dll")`, used as HINSTANCE for window creation.
  - `EXPECT_REF` / `_expect_ref`: helper asserting COM refcount behavior via `AddRef`/`Release`.
  - `new_window(...)`: creates a `MSFTEDIT_CLASS` control with multiline/scroll styles.
  - `test_Interfaces()`: core behavioral test:
    - obtains OLE interface using `EM_GETOLEINTERFACE`,
    - checks identity/refcount stability across repeated queries,
    - verifies `QueryInterface` support/rejection sets,
    - handles OS-version split (`ITextDocument2` available post-Win8; fallback to `ITextDocument2Old`),
    - checks post-destruction behavior (`CO_E_RELEASED` from `ITextSelection_CanEdit`).
- **Dependencies**:
  - Headers: `ole2.h`, `richedit.h`, `richole.h`, `tom.h`, `wine/test.h`.
  - APIs: `CreateWindowW`, `SendMessageA`, COM `QueryInterface`/`Release`, `DestroyWindow`.
  - GUID-driven interface checks (`IID_*` constants).
- **Integration role**:
  - Acts as compatibility/contract test between Wine `msftedit` implementation and expected Windows COM/TOM semantics.
  - Guards regressions in interface exposure, pointer identity, lifetime management, and error codes.
- **Risks**:
  - Refcount assertions are brittle if internal lifetime strategy changes while still being externally valid.
  - Version-conditional expectations (`S_OK` vs `E_NOINTERFACE`) can hide subtle regressions if platform emulation changes.
  - Window/control creation failure short-circuits coverage.
- **Study notes**:
  - Good map of expected COM surface for `EM_GETOLEINTERFACE`.
  - Key behavioral anchors: same object returned on repeated selection fetches, specific `E_NOINTERFACE` cases, and `CO_E_RELEASED` after document teardown.

