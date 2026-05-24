# Research: sources/graphics/mesa/src/mesa/glapi/entry_ppc64le_tls.h

Source group: `group-021594-e9d08bb25c0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/mesa/glapi/entry_ppc64le_tls.h`

- **Purpose**: Defines PPC64LE TLS-based GL dispatch stub assembly macros used to generate per-entrypoint trampolines.
- **Important symbols/config**:
  - `HIDDEN` visibility macro.
  - `PPC64LE_ENTRY_SIZE` (`64`) and `PPC64LE_PAGE_ALIGN` (`65536`) with compile-time power-of-two checks.
  - `STUB_ASM_ENTRY(func)`: emits global function symbol, TOC setup, and `.localentry`.
  - `STUB_ASM_CODE(slot)`: loads `_mesa_glapi_tls_Dispatch` via TLS relocations and branches to slot target.
  - `ppc64le_entry_start` anchor label for emitted block start.
- **Dependencies**:
  - Build defines like `HAVE_FUNC_ATTRIBUTE_VISIBILITY`.
  - TLS symbol `_mesa_glapi_tls_Dispatch` and expected table layout (function pointers at `slot * 8`).
  - PPC64 ELFv2 conventions (`r2` TOC, `mtctr/bctr` call path).
- **Integration role**: Included by generated GLAPI code (via arch selection) so generated stubs can dispatch directly through thread-local dispatch tables.
- **Risks**:
  - ABI/calling-convention fragility if register/TOC assumptions change.
  - Hardcoded pointer-size math (`*8`) ties to 64-bit layout.
  - TLS relocation model assumptions may fail on unsupported toolchains/linkers.
- **Study notes**: Compare with x86/x86-64 variants to see common pattern: load TLS dispatch table pointer, index by slot, tail-jump.

## `sources/graphics/mesa/src/mesa/glapi/entry_x86-64_tls.h`

- **Purpose**: x86-64 TLS dispatch stub macro definitions for generated GL entrypoints.
- **Important symbols/config**:
  - `ENDBR` expands to `endbr64` when `__CET__` is enabled (Control-flow Enforcement Technology).
  - `STUB_ASM_ENTRY(func)` defines 32-byte-aligned function symbols.
  - `STUB_ASM_CODE(slot)` has LP64 and ILP32 branches:
    - LP64: load `_mesa_glapi_tls_Dispatch@GOTTPOFF`, read `%fs:(%rax)`, jump via `8 * slot`.
    - ILP32: same TLS base load but 32-bit register/offset handling with `4 * slot`.
  - `x86_64_entry_start` section anchor.
- **Dependencies**:
  - TLS symbol `_mesa_glapi_tls_Dispatch`.
  - x86-64 TLS via `%fs`.
  - Build/compiler defines `__CET__`, `__ILP32__`, visibility support.
- **Integration role**: Backend for generated stub assembly in GLAPI/shared-GLAPI outputs on x86-64 DRM-enabled builds.
- **Risks**:
  - CET correctness depends on all indirect branch targets having proper ENDBR where required.
  - ILP32 branch is niche; less runtime exposure can hide regressions.
  - Assumes dispatch table packing and pointer width are consistent with selected ABI.
- **Study notes**: This is the most minimal fast-path form: direct TLS read plus indirect jump, no C wrapper overhead.

## `sources/graphics/mesa/src/mesa/glapi/entry_x86_tls.h`

- **Purpose**: x86 (32-bit) TLS dispatch stub assembly helpers, including writable-text fallback handling.
- **Important symbols/config**:
  - Includes `<string.h>` (likely required by downstream generated unit inclusion context).
  - `ENDBR` emits `endbr32` under CET.
  - `X86_ENTRY_SIZE` defined as `32` (not directly used in this header body).
  - `x86_current_tls` helper label computes GOT base via `call/pop`, then returns `GOTNTPOFF` for `_mesa_glapi_tls_Dispatch`.
  - `STUB_ASM_CODE(slot)` uses PIC-style GOT recovery, `%gs` TLS access, and `jmp *(4 * slot)(%eax)`.
  - Section switches to `wtext` unless `GLX_X86_READONLY_TEXT` is set.
- **Dependencies**:
  - ELF PIC/GOT conventions for 32-bit x86.
  - `%gs`-based TLS model and `_mesa_glapi_tls_Dispatch` symbol.
  - Build-time `GLX_X86_READONLY_TEXT` policy.
- **Integration role**: Supplies 32-bit x86 generated entry stubs for GLAPI dispatch.
- **Risks**:
  - Writable executable section (`awx`) is security-sensitive if enabled.
  - PIC/TLS sequence is toolchain- and ABI-sensitive.
  - CET + legacy x86 path combinations are easy to misconfigure.
- **Study notes**: Distinct from x86-64 because it must recover GOT explicitly in each stub path.

## `sources/graphics/mesa/src/mesa/glapi/glapi_priv.h`

- **Purpose**: Chooses architecture-specific TLS stub header for GLAPI entry generation based on build/target macros.
- **Important symbols/config**:
  - `_GLAPI_ENTRY_ARCH_TLS_H` is conditionally defined only when `REALLY_INITIAL_EXEC` is set.
  - Selection matrix:
    - x86 + (`MESA_SYSTEM_HAS_KMS_DRM` or `DETECT_OS_HURD`) -> `entry_x86_tls.h`
    - x86_64 + `MESA_SYSTEM_HAS_KMS_DRM` -> `entry_x86-64_tls.h`
    - ppc64 little-endian + `MESA_SYSTEM_HAS_KMS_DRM` -> `entry_ppc64le_tls.h`
- **Dependencies**:
  - `glapi/glapi/glapi.h`, `util/detect_arch.h`.
  - Build system defining platform/arch macros and `REALLY_INITIAL_EXEC`.
- **Integration role**: Central dispatch point connecting portability macros to concrete asm stub implementations.
- **Risks**:
  - Unsupported arches/configs silently get no `_GLAPI_ENTRY_ARCH_TLS_H`.
  - Macro-condition drift can disable fast TLS stubs unexpectedly.
- **Study notes**: Small but critical policy header; impacts whether generated code uses arch asm stubs or fallback paths.

## `sources/graphics/mesa/src/mesa/glapi/mapi_abi.py`

- **Purpose**: Generates GLAPI/shared-GLAPI C and asm glue from XML API specs plus exported symbol lists.
- **Important symbols/config**:
  - `ABIEntry`: parses function signatures, tracks `slot`, `hidden`, `alias`, `handcode`, and provides C formatting helpers.
  - `abi_parse_xml(...)`: builds sorted ABI entries from XML offsets and libGL symbol visibility.
  - `abi_sanity_check(...)`: validates slot ordering, alias correctness, and handcode consistency.
  - `ABIPrinter` + subclasses:
    - `GLAPIPrinter` (`prefix='gl'`, non-shared).
    - `SharedGLAPIPrinter` (`prefix=''`, all hidden, shared mode).
  - Major emitters: declarations, dispatch wrappers, noop tables, stub string pools, asm stubs (`c_asm_gcc`).
  - CLI: `-p/--printer` (`glapi`, `shared-glapi`), `-s/--gl_symbols`, XML filename.
- **Dependencies**:
  - Python modules in `glapi/gen`: `gl_XML`, `glX_XML`, `static_data`.
  - XML registry inputs and `libgl-symbols.txt`.
  - Assumes Python environment where legacy `optparse` is available.
- **Integration role**: Core codegen step feeding generated source consumed in Mesa GL dispatch/linkage.
- **Risks**:
  - Generation failures from malformed/changed XML or symbol lists.
  - Alias/handcode invariants are strict; extension changes can break generation.
  - Emits inline asm text; architecture macro mismatch can produce compile/runtime failures.
- **Study notes**:
  - `need_entry_point` optimization avoids duplicate hidden alias stubs when possible.
  - `handcode` entries are wrapped in `#if 0` in generated C dispatch/asm paths, indicating special handling elsewhere.

## `sources/graphics/mesa/src/mesa/glapi/meson.build`

- **Purpose**: Declares GLAPI codegen dependency set and subdirectory build wiring.
- **Important symbols/config**:
  - `glapi_xml_py_deps = files(...)` contains a comprehensive list of XML registry/spec files, Python generator scripts, and `../../glx/libgl-symbols.txt`.
  - Explicit comment explains intent: force rebuilds when any indirect generator input changes.
  - `subdir('glapi')` and `subdir('shared-glapi')` include downstream build logic.
- **Dependencies**:
  - Meson build system.
  - Large generated-data ecosystem under `glapi/gen/` plus GL registry file and symbols list.
- **Integration role**: Build graph correctness layer for reproducible GLAPI/generated artifact refresh.
- **Risks**:
  - Manual list maintenance: missing a new input can cause stale generated outputs.
  - Very broad dependency list may increase incremental rebuild frequency.
- **Study notes**: This file is primarily dependency hygiene; correctness outweighs brevity in the explicit file list.

