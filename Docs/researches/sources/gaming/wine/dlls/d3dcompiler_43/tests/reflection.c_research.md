# Research: sources/gaming/wine/dlls/d3dcompiler_43/tests/reflection.c

Source group: `group-018635-7f79a0ccd156`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/d3dcompiler_43/tests/reflection.c`

**Purpose**
- Conformance test suite for shader reflection behavior in Wine’s `d3dcompiler_43` area, validating parity with native D3D compiler behavior across shader models and interface generations.
- Focuses on reflection metadata correctness (shader descs, signatures, resources, constant buffers/types) and on error/edge-case semantics.

**Important symbols and configuration**
- `call_reflect(...)`: version-adapter wrapper using `D3DReflect` when `D3D_COMPILER_VERSION` is defined, else `D3D10ReflectShader`.
- `D3D_COMPILER_VERSION` gates most expectations and code paths (notably API availability and HRESULT differences).
- Hardcoded shader blobs (`DWORD[]`) generated from `fxc.exe` for VS/PS/CS and SM4.0/4.1/5.0/5.1 scenarios.
- Expected reference tables:
  - signature expectations: `test_reflection_desc_*_resultin/resultout`
  - resource binding expectations: `test_reflection_bound_resources_result`, `_sm51_result`
  - constant buffer/type expectations: `test_reflection_constant_buffer_*_result`
- `shader_creator[]` is used to verify reflected creator string.
- `START_TEST(reflection)` orchestrates all subtests.

**Dependencies**
- Headers: `d3dcompiler.h`, `d3d11_1.h`, `initguid.h`, `wine/test.h`.
- COM reflection interfaces: `ID3D10ShaderReflection`, `ID3D10ShaderReflection1`, `ID3D11ShaderReflection`, `ID3D12ShaderReflection`, plus related buffer/variable/type interfaces.
- Wine test framework macros: `ok`, `todo_wine`, `broken`, `ARRAY_SIZE`.

**Integration role**
- Serves as regression guard for Wine’s shader reflection compatibility layer.
- Encodes expected behavior across compiler vintages and Windows quirks (`broken(...)` allowances), helping preserve ABI/API-compatible reflection semantics.
- Validates cross-interface consistency (D3D11 vs D3D12 descriptors and QI relationships) and fallback behavior for unsupported combinations.

**Risks / fragile areas**
- Heavy reliance on large embedded binary blobs: hard to audit and easy to break unintentionally.
- Version- and platform-sensitive checks (e.g., `Stream` padding, `Space` field overlap) are subtle and architecture-dependent.
- Many HRESULT expectations vary by compiler version (`>=43`, `>=46`, `<47`, etc.), so maintenance risk is high when toolchain behavior shifts.
- `todo_wine` and `broken(...)` indicate known divergence zones that can mask regressions if not revisited.

**Study notes**
- Key blob convention used repeatedly: shader size is read from `blob[6]`.
- Error-path testing is extensive: null pointers, bad indices, invalid interface IID, truncated blob sizes, invalid names.
- Interface identity semantics are explicitly tested (`QueryInterface` pointer identity and refcount behavior).
- Constant-buffer reflection section is especially valuable for understanding dummy-object behavior (`Get*ByIndex(0xffffffff)`) versus valid-object behavior.
- SM5.1 resource-space handling (`register(..., spaceN)`) and D3D11/D3D12 descriptor interop are central advanced cases in this file.

