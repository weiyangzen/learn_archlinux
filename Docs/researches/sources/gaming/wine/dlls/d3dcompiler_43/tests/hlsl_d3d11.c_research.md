# Research: sources/gaming/wine/dlls/d3dcompiler_43/tests/hlsl_d3d11.c

Source group: `group-018634-fbd1b80b99c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/d3dcompiler_43/tests/Makefile.in`
- **Purpose:** Defines the Wine test module build for `d3dcompiler_43` tests.
- **Important symbols/configuration:**
  - `TESTDLL = d3dcompiler_43.dll`
  - `IMPORTS = d3d9 user32 d3dcompiler_43`
  - `EXTRADEFS = -DD3D_COMPILER_VERSION=43` (pins behavior checks to compiler v43 API surface)
  - `SOURCES = asm.c blob.c hlsl_d3d11.c hlsl_d3d9.c reflection.c`
- **Dependencies:** Links against D3D9, User32, and the target compiler DLL.
- **Integration role:** Aggregates multiple focused test files into one DLL test target run by Wine’s test framework.
- **Risks:** Version macro hard-pins expectations; tests with version-conditional behavior may drift if reused with other compiler versions.
- **Study notes:** Start here to understand test composition and why many C files branch on `D3D_COMPILER_VERSION`.

---

## FILE: `sources/gaming/wine/dlls/d3dcompiler_43/tests/asm.c`
- **Purpose:** Validates shader assembly/preprocessing/disassembly behavior across legacy shader models (vs/ps 1.x, 2.x, 3.0), including success and failure paths.
- **Important symbols/configuration:**
  - `pD3DAssemble` loaded dynamically from `d3dcompiler_%d`.
  - `struct shader_test { text, expected DWORD tokens }` + `exec_tests()` compares emitted bytecode token-by-token.
  - `D3DXERR_INVALIDDATA` locally defined for expected failure HRESULT checks.
  - Large test groups: `preproc_test`, `ps_1_1_test`, `vs_1_1_test`, … `ps_3_0_test`, plus `failure_test`.
  - Include callback harness: `ID3DIncludeVtbl` (`testD3DInclude_open/close`) validates `include_type` and `parent_data`.
  - API surface checks: `D3DAssemble`, `D3DPreprocess`, `D3DDisassemble`.
- **Dependencies:** `d3d9types.h`, `d3dcommon.h`, `d3dcompiler.h`, Wine `wine/test.h`; COM blob interfaces (`ID3D10Blob` methods).
- **Integration role:** Core assembler regression suite ensuring parser/tokenizer compatibility with native D3DCompiler quirks, not just high-level compile success.
- **Risks:**
  - Highly brittle token-level expectations; legitimate backend formatting/token changes can break tests.
  - `D3DCOMPILE_SKIP_VALIDATION` means syntax/token tests may pass even when runtime validation would fail.
  - Includes many behavior comments implying native/Wine mismatches (`todo_wine` nearby patterns in project).
- **Study notes:** Focus on `exec_tests()` and `failure_test()` first; they encode the contract of accepted/rejected assembly syntax and modifiers.

---

## FILE: `sources/gaming/wine/dlls/d3dcompiler_43/tests/blob.c`
- **Purpose:** Tests blob utilities and DXBC part extraction/stripping APIs (`D3DCreateBlob`, `D3DGetBlobPart`, `D3DStripShader`, and for newer versions file IO blob APIs).
- **Important symbols/configuration:**
  - FourCC/tag helpers: `MAKE_TAG`, `TAG_DXBC`, `TAG_ISGN`, `TAG_OSGN`, `TAG_PCSG`, `TAG_RDEF`, `TAG_SDBG`, etc.
  - Embedded fixture blobs (`test_blob_part`, `test_blob_part2`) generated from real shader outputs.
  - `parts[]` enumerates all queried `D3D_BLOB_PART` variants.
  - Version-dependent expected failures: pre/post v46 differences (`E_FAIL` vs `D3DERR_INVALIDCALL`).
  - `#if D3D_COMPILER_VERSION >= 46`: tests `D3DReadFileToBlob`, `D3DWriteBlobToFile`.
- **Dependencies:** `d3dcompiler.h`, Wine test macros, Win32 file APIs for temp files.
- **Integration role:** Guards low-level compiler blob ABI behavior used by reflection/signature tooling and asset pipelines.
- **Risks:**
  - Huge static binary fixtures are hard to audit and easy to desync from intended source shader provenance.
  - Tag-offset assertions are layout-sensitive; upstream native compiler output format shifts can cascade failures.
  - Heavy version-conditional expectations increase maintenance complexity.
- **Study notes:** Understand expected blob shapes by reading the tag assertions after each API call; they reveal exact intended chunk composition after strip/extract operations.

---

## FILE: `sources/gaming/wine/dlls/d3dcompiler_43/tests/hlsl_d3d11.c`
- **Purpose:** End-to-end HLSL tests targeting D3D11-era compiler behavior: codegen correctness via rendering plus deep reflection metadata validation.
- **Important symbols/configuration:**
  - Runtime harness: `test_context`, `create_device()` (HW→WARP→REF fallback), swapchain/RT setup, quad draw path.
  - Numeric tolerance helpers: `compare_float()` via ULP distance; `compare_vec4()`.
  - Functional render tests: `test_swizzle`, `test_math`, `test_conditionals`, `test_trig`, `test_sampling`.
  - Reflection-heavy checks:
    - `test_reflection()` validates constant buffers, variable/type descriptors, resource bindings.
    - `test_semantic_reflection()` validates input/output semantic normalization and sysvalue mapping.
  - `#if D3D_COMPILER_VERSION >= 47`: `D3DCreateLinker`, `D3DCreateFunctionLinkingGraph` basic API checks.
- **Dependencies:** `d3dcompiler.h`, `d3d11.h`, DXGI interfaces, `d3d11.dll` dynamic loading for device creation.
- **Integration role:** Verifies compiler output is both executable and introspectable by D3D11 reflection consumers.
- **Risks:**
  - GPU/driver variability can affect precision; tests mitigate with ULP tolerances but still can be flaky on edge hardware.
  - Reflection expectations are strict and include known TODO/broken cases, indicating potential cross-implementation divergences.
- **Study notes:** Split reading into two layers: (1) render-path correctness tests, (2) reflection metadata contract tests. They validate different compiler responsibilities.

---

## FILE: `sources/gaming/wine/dlls/d3dcompiler_43/tests/hlsl_d3d9.c`
- **Purpose:** Exercises HLSL compilation behavior in D3D9-style pipelines, including runtime rendering checks, constant table introspection, include handling, and failure diagnostics.
- **Important symbols/configuration:**
  - Dynamic function pointers: `pD3DAssemble`, `pD3DXGetShaderConstantTable`.
  - D3D9 render harness with `A32B32G32R32F` RT + readback helpers for pixel verification.
  - Functional tests mirror D3D11 themes for legacy targets (`ps_2_0` etc.): swizzles, math, conditionals, trig, struct behavior, samplers.
  - Constant-table contract test: `test_constant_table()` validates `D3DXCONSTANT_DESC` details, register allocation, sampler bindings.
  - Include resolution test matrix (`test_include`) across `D3DAssemble`, `D3DCompile`, `D3DPreprocess`, and `D3DCompile2`/`D3DCompileFromFile` when available.
  - Negative compile corpus: `test_fail()` ensures invalid HLSL returns `E_FAIL` with error blobs.
- **Dependencies:** `d3dx9.h`, `d3dcompiler.h`, D3D9 runtime (`d3dx9_36.dll`), Win32 file/directory APIs for include-path scenarios.
- **Integration role:** Bridges modern compiler front-end behavior with legacy D3D9 runtime semantics and D3DX constant table expectations.
- **Risks:**
  - Strong dependence on legacy DLL availability (`d3dx9_36.dll`) and D3D9 capability level.
  - Include path behavior has documented Windows quirks; tests encode those quirks and may fail on differing path-resolution implementations.
  - Version-conditional expectation differences (notably around double support and compile APIs) can be subtle.
- **Study notes:** `test_include()` and `test_constant_table()` are key for compatibility debugging because they cover real-world toolchain integration pain points (file include resolution and parameter binding layout).

