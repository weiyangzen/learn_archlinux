# Research: sources/graphics/vulkan-loader/tests/framework/data/binaries/libdummy_library_elf_32.so

Source group: `group-021940-dbf10333fbe8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/vulkan-loader/tests/framework/data/binaries/dummy_library_elf_32.dll`
- **Purpose**: ELF32 shared object intentionally misnamed as `.dll`; likely a negative/edge test input for Vulkan loader library discovery and format handling.
- **Important symbols/config**: Contains `_Z5dummyv` (`dummy`), standard init/fini scaffolding, GNU build-id, debug sections, and GCC 11.2.1 metadata. Built with `-m32 -std=c++11 -fPIC -fvisibility=hidden -fno-rtti`.
- **Dependencies**: `libstdc++.so.6`, `libm.so.6`, `libgcc_s.so.1`, `libc.so.6`; versioned GLIBC symbol seen (`GLIBC_2.1.3`).
- **Integration role**: Test fixture for “content vs extension” checks (ELF payload behind Windows-like filename).
- **Risks**: Absolute debug paths embedded (`/home/marky/...`), compiler/version fingerprinting, and architecture specificity (i686 only).
- **Study notes**: Structurally matches the `libdummy_library_elf_32.so` payload (appears to be same binary bytes with different filename).

### `sources/graphics/vulkan-loader/tests/framework/data/binaries/dummy_library_elf_64.dll`
- **Purpose**: ELF64 shared object misnamed as `.dll`; another loader robustness fixture.
- **Important symbols/config**: `_Z5dummyv`, standard ELF dynamic sections (`.dynsym`, `.rela.*`, `.init_array`, `.fini_array`), GNU metadata, GCC 11.2.1, built with `-m64 -fPIC -fvisibility=hidden -g`.
- **Dependencies**: `libstdc++.so.6`, `libm.so.6`, `libgcc_s.so.1`, `libc.so.6`; GLIBC version tag (`GLIBC_2.2.5`).
- **Integration role**: Cross-checks platform/extension heuristics against real binary format.
- **Risks**: Host-path leakage in debug info; architecture-locked fixture (x86-64).
- **Study notes**: Appears byte-equivalent to `libdummy_library_elf_64.so` under alternate name.

### `sources/graphics/vulkan-loader/tests/framework/data/binaries/dummy_library_pe_32.dll`
- **Purpose**: Real PE32 DLL fixture for Windows-path loader behavior.
- **Important symbols/config**: PE sections include `.text/.rdata/.data/.idata/.rsrc/.reloc` and `.00cfg`; rich debug/runtime-check strings indicate debug MSVC build with runtime checks.
- **Dependencies**: Imports include `VCRUNTIME140D.dll`, `ucrtbased.dll`, `KERNEL32.dll`, registry APIs (`RegOpenKeyExW`, etc. via advapi/api-set).
- **Integration role**: Positive PE case plus debug-runtime-heavy dependency surface.
- **Risks**: Depends on debug CRTs (not present on clean systems), embeds PDB path (`C:\Users\cdgiessen\...dummy_library_pe_32.pdb`), Windows-specific behavior.
- **Study notes**: Contains XML manifest (`asInvoker`) and many RTC error strings useful for identifying debug instrumentation.

### `sources/graphics/vulkan-loader/tests/framework/data/binaries/dummy_library_pe_32.so`
- **Purpose**: PE32 DLL content mislabeled as `.so`; extension-mismatch test artifact.
- **Important symbols/config**: Same PE layout/signatures and debug strings as `dummy_library_pe_32.dll`.
- **Dependencies**: Same Windows debug CRT and kernel imports as the `.dll` counterpart.
- **Integration role**: Validates loader behavior when filename implies ELF but file is PE.
- **Risks**: Same debug CRT dependency + path leakage; potential confusion in tests if naming assumptions are implicit.
- **Study notes**: Content appears identical to `dummy_library_pe_32.dll` (renamed duplicate fixture).

### `sources/graphics/vulkan-loader/tests/framework/data/binaries/dummy_library_pe_64.dll`
- **Purpose**: Real PE32+ (x64) DLL fixture for Windows 64-bit loading paths.
- **Important symbols/config**: PE64 headers (`Machine 0x8664`), `.pdata` unwind data, `.00cfg`, debug runtime-check text, and embedded PDB reference.
- **Dependencies**: `VCRUNTIME140D.dll`, `ucrtbased.dll`, `KERNEL32.dll`, plus Windows exception/unwind related imports (`RtlCaptureContext`, `RtlLookupFunctionEntry`, `RtlVirtualUnwind`).
- **Integration role**: 64-bit Windows positive case and ABI-specific loader checks.
- **Risks**: Debug CRT dependency; environment-dependent execution; embedded local build paths.
- **Study notes**: Manifest and debug metadata are present; suitable for testing loader introspection without needing functional API exports.

### `sources/graphics/vulkan-loader/tests/framework/data/binaries/dummy_library_pe_64.so`
- **Purpose**: PE64 DLL payload mislabeled as `.so`; intentional mismatch fixture.
- **Important symbols/config**: Mirrors `dummy_library_pe_64.dll` structure/signatures and imports.
- **Dependencies**: Same debug Windows runtime/API imports as PE64 `.dll`.
- **Integration role**: Validates that loader logic inspects binary format, not only extension.
- **Risks**: Same as PE64 `.dll`, plus possible accidental treatment as ELF by naive tooling.
- **Study notes**: Appears to be renamed duplicate of `dummy_library_pe_64.dll`.

### `sources/graphics/vulkan-loader/tests/framework/data/binaries/libdummy_library_elf_32.so`
- **Purpose**: Canonical ELF32 shared object fixture (proper `.so` naming).
- **Important symbols/config**: `_Z5dummyv`, dynamic linker metadata, debug sections; GCC 11.2.1 build with `-m32`, `-fPIC`, hidden visibility, C++11.
- **Dependencies**: `libstdc++.so.6`, `libm.so.6`, `libgcc_s.so.1`, `libc.so.6`; GLIBC versioned symbols.
- **Integration role**: Baseline Linux 32-bit test library against which mislabeled variants can be compared.
- **Risks**: 32-bit runtime requirement; debug path/compiler fingerprint leakage.
- **Study notes**: Binary appears identical to `dummy_library_elf_32.dll` (name-only variation).

### `sources/graphics/vulkan-loader/tests/framework/data/binaries/libdummy_library_elf_64.so`
- **Purpose**: Canonical ELF64 shared object fixture.
- **Important symbols/config**: `_Z5dummyv`, `.rela.*`, standard ELF DSO lifecycle sections, GCC 11.2.1 metadata with `-m64 -fPIC`.
- **Dependencies**: `libstdc++.so.6`, `libm.so.6`, `libgcc_s.so.1`, `libc.so.6`; GLIBC version tags.
- **Integration role**: Baseline Linux x86-64 fixture for positive loader behavior.
- **Risks**: Architecture-locked; embedded debug source paths.
- **Study notes**: Appears byte-equivalent to `dummy_library_elf_64.dll` except filename context.

