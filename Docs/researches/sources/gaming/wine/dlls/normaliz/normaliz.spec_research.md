# Research: sources/gaming/wine/dlls/normaliz/normaliz.spec

Source group: `group-019230-269f585f338c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/normaliz/Makefile.in`

**Purpose**
Build definition for Wine’s `normaliz.dll` shim module and its import library.

**Important symbols/configuration**
- `MODULE = normaliz.dll`: names the produced DLL.
- `IMPORTLIB = normaliz`: builds an import library for link-time use.
- `EXTRADLLFLAGS = -Wb,--data-only`: marks this DLL as data-only in Wine’s build tooling.
- `SOURCES = normaliz.spec`: no C sources; exports are driven purely by the spec file.

**Dependencies**
- Depends on Wine build system handling `.spec`-only DLL generation.
- Functionality dependency is indirect via exports mapped in `normaliz.spec` (to `kernel32`).

**Integration role**
- Acts as a compatibility forwarding layer so apps importing `normaliz.dll` can resolve symbols without standalone implementation here.
- Keeps API surface minimal and centralized in the spec.

**Risks**
- If forwarded symbols/signatures drift from upstream Windows expectations, callers may fail at runtime.
- Data-only/module flag assumptions could break if future implementation requires code sections.

**Study notes**
- Verify how `-Wb,--data-only` affects loader/runtime behavior for forwarding-only DLLs.
- Cross-check whether all expected `normaliz` exports are covered for target Wine version.

---

## `sources/gaming/wine/dlls/normaliz/normaliz.spec`

**Purpose**
Defines exported `normaliz.dll` entry points and forwards them directly to `kernel32` equivalents.

**Important symbols/configuration**
Exports (all `stdcall`) with forwarded targets:
- `IdnToAscii(...) -> kernel32.IdnToAscii`
- `IdnToNameprepUnicode(...) -> kernel32.IdnToNameprepUnicode`
- `IdnToUnicode(...) -> kernel32.IdnToUnicode`
- `IsNormalizedString(...) -> kernel32.IsNormalizedString`
- `NormalizeString(...) -> kernel32.NormalizeString`

Type tokens shown:
- `long`, `wstr`, `ptr` indicate ABI-level parameter typing in Wine spec syntax.

**Dependencies**
- Hard dependency on `kernel32` providing these APIs.
- ABI correctness depends on spec-declared calling convention and parameter layout.

**Integration role**
- Implements `normaliz.dll` as a pure forwarder for Unicode normalization/IDN APIs.
- Avoids duplicate implementation; relies on shared behavior in `kernel32`.

**Risks**
- Forwarding correctness is binary: wrong signature/calling convention can cause stack/argument corruption.
- Behavioral differences in `kernel32` implementation propagate directly to `normaliz` consumers.

**Study notes**
- Confirm parameter typing in spec matches Windows prototypes exactly.
- Check if any ordinals/aliases are expected by legacy apps but absent here.

