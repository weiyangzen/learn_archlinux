## `sources/gaming/wine/dlls/ntdll/tests/generated.c` (CHUNK `00001/00002`)

- **Purpose**
  - Auto-generated ABI conformance test source for Wine `ntdll`: validates Win32/Win64 type/struct layout compatibility (size, alignment, signedness, field offsets).
  - Uses compile-time assertions (`C_ASSERT`) heavily, so many failures surface at build time rather than runtime.

- **Important symbols / configuration**
  - Generation marker: from `tools/winapi/tests.dat`; file explicitly says “do not edit”.
  - `WINE_NOWINSOCK` avoids winsock header interactions while testing core Windows types.
  - Compatibility aliases: `DWORD_PTR`, `LONG_PTR`, `ULONG_PTR` remapped to pointer-sized base types.
  - Alignment abstraction:
    - `_TYPE_ALIGNMENT(type)` via `__alignof`/`__alignof__` (MSVC/GCC/Clang).
    - `TYPE_ALIGNMENT` fallback wiring.
  - Core test macros:
    - `TEST_TYPE_SIZE`, `TEST_TYPE_ALIGN`, `TEST_FIELD_SIZE`, `TEST_FIELD_ALIGN`, `TEST_FIELD_OFFSET`
    - `TEST_TARGET_SIZE/ALIGN` for pointed-to types
    - `TEST_TYPE_SIGNED/UNSIGNED`
  - Dual ABI branches: large mirrored blocks under `#ifdef _WIN64` and `#else` for 64-bit vs 32-bit expectations.

- **Dependencies**
  - Headers: `ntstatus.h`, `windef.h`, `winbase.h`, `winternl.h`, `wine/test.h`, plus `<stdarg.h>`.
  - Relies on Windows SDK/Wine header typedef/struct declarations and `FIELD_OFFSET` semantics.

- **Integration role**
  - Serves as a regression guard for ABI stability in Wine’s `ntdll` interface layer.
  - Protects interoperability for PE/COFF structures, security/token types, pointer typedefs, and common Win32 primitives.
  - Particularly important for cross-arch correctness (`_WIN64` vs 32-bit), where pointer widths alter many layouts.

- **Observed coverage patterns in this chunk**
  - Broad scalar and pointer typedef checks (`DWORD_PTR`, `HANDLE`, `PWSTR`, etc.).
  - Deep PE format coverage (`IMAGE_*` headers, load config, TLS dirs, DOS/OS2/VXD legacy headers).
  - Security/ACL/token object layouts (`SID`, `ACL`, `SECURITY_DESCRIPTOR`, `TOKEN_*`, `LUID*`).
  - Some intentionally minimal/empty stubs (e.g., `IMAGE_IMPORT_DESCRIPTOR`, `IMAGE_SYMBOL`, `LARGE_INTEGER`) indicating generated gaps or unsupported compile-time checks.

- **Risks / caveats**
  - Generated file: manual edits are fragile and likely overwritten.
  - Windows-version-sensitive structs are partially asserted (e.g., commented-out size checks for `IMAGE_LOAD_CONFIG_DIRECTORY*`), so exact size drift may not always fail.
  - Some tests validate only selected fields, not full structure layout.
  - Strong dependence on compiler alignment behavior and macro availability; portability edge cases can appear outside expected toolchains.

- **Study notes**
  - For quick understanding, start with macro definitions at top, then inspect one representative type across both branches (`IMAGE_OPTIONAL_HEADER32/64`, `SECURITY_DESCRIPTOR`, `TOKEN_GROUPS`).
  - Treat this file as a generated ABI manifest: if a packing regression appears, root cause is usually in headers/packing pragmas/toolchain, not test logic.
  - Chunk ends mid-file (still inside the 32-bit branch), so function registration/execution wiring is likely in chunk `00002/00002`.
