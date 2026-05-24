# Research: sources/graphics/mesa/src/gallium/frontends/rusticl/mesa/compiler/clc/spirv.rs

Source group: `group-021203-f07fecfa6fdc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/frontends/rusticl/mesa/compiler/clc/spirv.rs`

### Purpose
Rust wrapper/orchestration layer around Mesa CLC + SPIR-V/NIR C APIs for Rusticl OpenCL flow:
- Compile OpenCL C source to SPIR-V (`from_clc`)
- Link SPIR-V objects (`link`)
- Validate/clone binaries (`validate`, `clone_on_validate`)
- Parse/query kernel metadata (kernels, args, attrs, spec constants)
- Convert SPIR-V to NIR (`to_nir`) and load libclc NIR (`get_lib_clc`)
- Serialize kernel arg metadata for caching/transport

### Important symbols and configuration
- `SPIRVBin { spirv: clc_binary, info: Option<clc_parsed_spirv> }`
  - Core owning container with manual FFI lifetime management (`Drop`, `Clone`).
- `SPIRVKernelArg`
  - Rust-friendly kernel argument metadata + blob serialization/deserialization.
- `CLCHeader`
  - Named include header passed to CLC compile args.
- `create_clc_logger`, `spirv_msg_callback`, `spirv_to_nir_msg_callback`
  - Bridges C callbacks into Rust `Vec<String>` diagnostics.
- `get_spirv_options(...)`
  - Central SPIR-V->NIR options builder:
    - OpenCL environment
    - address format selection by `address_bits`
    - float control mode set to FP32 denorm flush-to-zero
    - optional debug callback wiring
- Caching behavior in `from_clc`:
  - Enabled only when no `-I` include args are present (`has_includes` guard).
  - Key includes source, compile args, header contents, and feature struct bytes.

### Dependencies
- Internal crates/modules:
  - `crate::compiler::nir::*`
  - `crate::pipe::screen::*`
  - `crate::util::disk_cache::*`
- FFI/system:
  - `mesa_rust_gen::*` (CLC/NIR/SPIR-V C bindings)
  - `libc_rust_gen::malloc`
  - blob helpers from `mesa_rust_util::serialize::*`
  - string helpers from `mesa_rust_util::string::*`
- Standard library:
  - `CStr`, `CString`, pointer/slice/raw C types

### Integration role
This file is the boundary between Rusticl Rust code and Mesa’s C compiler stack. It normalizes:
- Compiler/linker invocation and log collection
- Binary ownership across cache and runtime boundaries
- Metadata extraction needed by kernel dispatch setup
- SPIR-V->NIR conversion configured to target-specific pointer/address model

### Risks / caveats
- Heavy unsafe/FFI surface:
  - Raw pointers, manual allocation/copy, C callback casting.
- Cache key stability:
  - Uses raw byte view of `clc_optional_features`; comment notes padding/layout uncertainty.
- Include-path cache bypass:
  - Any `-I` disables cache reuse in `from_clc`.
- `Send`/`Sync` manually asserted for `SPIRVBin`; correctness relies on immutability + C-side expectations.
- `from_bin` allocates with `malloc` and relies on `clc_free_spirv` compatibility.
- Logging granularity:
  - SPIR-V->NIR callback only records warning+ levels.

### Study notes
- Follow end-to-end path: `from_clc` -> `link` -> `to_nir` for runtime compilation.
- Compare `kernel_infos`/`args` outputs with OpenCL kernel reflection requirements.
- Verify blob format compatibility of `SPIRVKernelArg::{serialize,deserialize}` with any on-disk cache schema users.
- For performance work, inspect TODO in `link` (“parsing is around 25% of link time”) and caching opportunities around parsed SPIR-V metadata.

