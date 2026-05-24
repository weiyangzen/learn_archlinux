# Research: sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/checksum.c

Source group: `group-020264-e14e4258c719`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/checksum.c`

- **Purpose**: Implements MD5 hashing for shader tooling, including a **DXBC-specific MD5 variant** used for DirectX bytecode checksums.
- **Important symbols/config**
  - `DXBC_CHECKSUM_BLOCK_SIZE` = 64 bytes.
  - `struct md5_ctx` tracks bit count, state buffer, block buffer, digest.
  - Core pipeline: `md5_init()` -> `md5_update()` -> `md5_final()`.
  - `md5_final(..., VKD3D_MD5_DXBC)` changes padding/length encoding versus standard MD5.
  - Public entry: `vkd3d_compute_md5(const void *data, size_t size, uint32_t checksum[4], enum vkd3d_md5_variant variant)`.
- **Dependencies**
  - `vkd3d_shader_private.h`, `vkd3d_make_u16/u32`, `STATIC_ASSERT`, libc `memcpy/memset/memmove`.
- **Integration role**
  - Used by DXBC serializer/parser paths to generate/validate checksum fields; correctness is format-critical.
- **Risks**
  - Endianness and strict-aliasing sensitivity (`*(unsigned int *)buf` casts).
  - DXBC variant logic is subtle; small padding changes break interoperability.
  - `len` path uses `unsigned int`; huge inputs beyond 32-bit chunk assumptions are edge-sensitive.
- **Study notes**
  - Compare `md5_final()` branches (`DXBC` vs normal) first; that is the nonstandard behavior.
  - Cross-check against DXBC checksum skip rules in `dxbc.c`.

---

## `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/d3d_asm.c`

- **Purpose**: Converts internal VSIR program representation to human-readable D3D assembly text (disassembly/debug output), with optional coloring and metadata dumps.
- **Important symbols/config**
  - `struct vkd3d_d3d_asm_compiler`: output buffer, shader version, color theme, asm flags, current instruction.
  - Main entry: `d3d_asm_compile(...)`.
  - Debug trace entry: `vsir_program_trace(...)`.
  - Feature flags control output richness: signatures, descriptors, types, indices, denorm modes, temp allocation.
  - Large formatter surface: operand printers (`shader_print_*`), declaration printers, instruction flag printers, signature/descriptor dumps.
- **Dependencies**
  - VSIR helpers (`vsir_opcode_get_name`, `vsir_register_type_get_name`, iterators, swizzle/write-mask helpers).
  - String infra (`vkd3d_string_buffer_*`), shader version checks, compile options.
- **Integration role**
  - Primary textual representation layer for diagnostics, testing, and reverse-engineering generated/intermediate shaders.
  - Also used in trace workflows to inspect normalized programs.
- **Risks**
  - Many enum-to-string switches can drift when new opcodes/flags/types are added (falls back to `<unhandled ...>`).
  - Formatting paths encode version-specific semantics (SM 5.1 descriptor ranges, pre-SM3 pixel semantics); regressions likely if version guards change.
  - Noisy but non-fatal handling (`FIXME`) may hide partial coverage in new instruction families.
- **Study notes**
  - Start at `shader_dump_instruction()` for control flow of all textual emission.
  - Track how `compiler.flags` changes behavior; this file is largely a formatting policy engine.

---

## `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/d3dbc.c`

- **Purpose**: Bidirectional support for **D3D shader model 1–3 bytecode (D3DBC)**:
  - Parse binary -> VSIR (`d3dbc_parse`).
  - Compile VSIR -> binary (`d3dbc_compile`).
- **Important symbols/config**
  - Token bitfield macros (`VKD3D_SM1_*`) define on-wire encoding.
  - Opcode tables: `vs_opcode_table`, `ps_opcode_table` map SM1 opcodes <-> VSIR opcode + operand counts + version gates.
  - Parser state: `struct vkd3d_shader_sm1_parser` with token pointers, descriptor tracking, constant masks, signatures.
  - Core parser routines:
    - `shader_sm1_init`, `shader_sm1_read_instruction`, `shader_sm1_read_semantic`, operand readers.
    - Signature inference/update: `add_signature_element*`, `add_signature_mask`.
  - Compiler side:
    - `struct d3dbc_compiler`, `d3dbc_write_*` functions for token emission.
    - Semantic declaration emission and opcode validation.
- **Dependencies**
  - VSIR program API (append, iterate, allocate operands, optimize/lower/allocate temps).
  - Descriptor utilities (`vsir_program_add_descriptor`), parser diagnostics, bitmap helpers.
- **Integration role**
  - Legacy shader compatibility path; normalizes old SM1-3 semantics into modern internal form and can re-emit D3DBC.
  - Bridges semantic/signature gaps between old bytecode conventions and VSIR/DXBC-style metadata.
- **Risks**
  - Complex version-conditional decoding (SM1 vs SM2+ length/address tokens) is brittle.
  - Semantic inference for undeclared/legacy inputs can be heuristic and may mismatch unusual shaders.
  - Relative addressing and special cases (`TEXKILL`, DEF/DEFI/DEFB handling) are easy regression points.
  - Hard limits (constant arrays, temp register limits) require careful bounds handling.
- **Study notes**
  - Understand `shader_sm1_skip_opcode()` and `shader_sm1_read_param()` first; token stream correctness depends on them.
  - Signature reconstruction logic is central for downstream compatibility and deserves focused tests.

---

## `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/dxbc.c`

- **Purpose**: DXBC container utilities:
  - Serialize sections into DXBC blob with checksum.
  - Parse DXBC header/sections.
  - Extract shader chunks/signatures/features.
  - Parse/serialize/convert root signatures (v1.0/v1.1).
- **Important symbols/config**
  - `DXBC_CHECKSUM_SKIP_BYTE_COUNT` (20-byte skip before hashing payload area).
  - DXBC writer APIs: `dxbc_writer_init`, `dxbc_writer_add_section`, `dxbc_writer_write`, `vkd3d_shader_serialize_dxbc`.
  - Parser core: `parse_dxbc`, guarded by `require_space()` bounds checks.
  - Signature parsing: `shader_parse_signature`, handlers for `ISGN/OSGN/PSG1/...`.
  - Shader extraction: `shader_extract_from_dxbc` with `shdr_handler`.
  - Root signature machinery:
    - Parse: `vkd3d_shader_parse_root_signature`, `shader_parse_root_signature`.
    - Serialize: `vkd3d_shader_serialize_root_signature`, writer helpers.
    - Version conversion: `vkd3d_shader_convert_root_signature` and v1.0<->v1.1 converters.
- **Dependencies**
  - `vkd3d_compute_md5` (DXBC variant), bytecode buffer helpers, shader message/reporting system, memory allocators.
- **Integration role**
  - Container-level interoperability layer for all DXBC-based shader and root-signature workflows.
  - Supplies validated chunk views and metadata used by higher-level shader parsers/compilers.
- **Risks**
  - Malformed input handling is security-sensitive; relies on consistent offset/size checks.
  - Signature parsing assumes specific chunk layouts per tag; extension tags may need explicit updates.
  - Root signature conversion injects default flags when moving 1.0 -> 1.1; semantic equivalence depends on those defaults.
- **Study notes**
  - Treat `parse_dxbc()` as the trust boundary.
  - Root signature code has parallel parse/write/convert paths; compare field-for-field to ensure round-trip stability.

