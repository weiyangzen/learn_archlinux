# Research: sources/gaming/wine/dlls/mshtml.tlb/mshtml_tlb.idl

Source group: `group-019090-7bcde58b46c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/mshtml.tlb/Makefile.in`

**Purpose**
- Defines build rules for the `mshtml.tlb` Wine module (type library artifact packaging).

**Important symbols / configuration**
- `MODULE = mshtml.tlb`: names the output module.
- `EXTRADLLFLAGS = -Wb,--data-only`: marks this as a data-only DLL-style artifact (no executable code expected).
- `SOURCES = mshtml_tlb.idl`: single source input is the IDL wrapper file.

**Dependencies**
- Build depends directly on `mshtml_tlb.idl`, and transitively on whatever that IDL includes.

**Integration role**
- Connects Wine’s build system to generate/install the `mshtml` type library resource used by COM/automation consumers.

**Risks**
- If `--data-only` is removed/changed, artifact layout/loader expectations may break.
- Any mismatch between this module definition and IDL-generated typelib expectations can cause registration/runtime COM metadata issues.

**Study notes**
- Follow how Wine’s IDL toolchain turns `.idl` into `.tlb` for this module.
- Compare with other `*.tlb` directories to confirm consistent flags and packaging patterns.

---

### FILE: `sources/gaming/wine/dlls/mshtml.tlb/mshtml_tlb.idl`

**Purpose**
- Minimal IDL entrypoint for generating the `mshtml` type library, delegating actual interface/type content to `mshtml.idl`.

**Important symbols / configuration**
- `#pragma makedep regtypelib`: declares build dependency behavior and typelib registration-related generation path.
- `#include "mshtml.idl"`: imports the real type/interface definitions from the main mshtml IDL.

**Dependencies**
- Hard dependency on `mshtml.idl` content and structure.
- Depends on Wine’s IDL processing behavior for `makedep regtypelib`.

**Integration role**
- Acts as a thin bridge so the `mshtml.tlb` module can be built from canonical `mshtml.idl` definitions without duplicating declarations.

**Risks**
- Changes in `mshtml.idl` can silently alter typelib output and COM compatibility surface.
- If pragma semantics/tooling behavior changes, dependency tracking or typelib registration generation could drift.

**Study notes**
- Inspect `mshtml.idl` for actual exported COM types/interfaces and versioning.
- Validate generated typelib GUID/version consistency against expected MSHTML automation contracts.

