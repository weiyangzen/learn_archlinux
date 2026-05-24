# Research: sources/gaming/wine/dlls/d3dcompiler_43/bytecodewriter.c

Source group: `group-018632-5200301046c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/d3dcompiler_43/Makefile.in`
- **Purpose**: Build recipe for Wine’s `d3dcompiler_43.dll` implementation, assembling assembler/parser, bytecode writer, compiler/link/reflection/utils into one module.
- **Important symbols/config**:
  - `MODULE = d3dcompiler_43.dll`, `IMPORTLIB = d3dcompiler_43`
  - `EXTRADEFS = -DD3D_COMPILER_VERSION=43` pins API/version behavior at compile time.
  - `IMPORTS = wined3d` and `EXTRAINCL = $(VKD3D_PE_CFLAGS)` show dependence on Wine D3D stack and vkd3d-related headers/flags.
  - Version metadata (`VER_FILEDESCRIPTION_STR`, `VER_PRODUCTVERSION`) mimics native DLL identity.
  - `SOURCES` includes lexer/parser pair (`asmshader.l/.y`) plus IR/bytecode and API helpers.
- **Dependencies**: Wine build system conventions, `wined3d`, vkd3d compile flags, generated lex/yacc outputs.
- **Integration role**: Top-level wiring point that determines which implementation units are shipped in this DLL.
- **Risks**: Source list/config drift (e.g., adding parser code but not listing it) can silently break exports/features at link/runtime.
- **Study notes**: Good map for subsystem boundaries: assembly frontend (`asmshader*`, `asmparser.c`) vs backend emission (`bytecodewriter.c`) vs COM/data APIs (`blob.c`).

## `sources/gaming/wine/dlls/d3dcompiler_43/asmparser.c`
- **Purpose**: Core semantic assembler parser backend. Converts parsed tokens/grammar events into an internal shader IR (`bwriter_shader`) with version-specific validation and register remapping.
- **Important symbols/config**:
  - Legacy mapping constants (`OT*`, `OPOS_REG`, `T*_VARYING`, etc.) normalize VS/PS 1.x/2.x register models into a common representation.
  - `asmparser_instr()` is central dispatch for opcode handling, including special-cases (`SINCOS`, `TEXCOORD/TEXCRD`, `TEX/TEXLD` variants).
  - `allowed_reg_type` tables (`vs_1_reg_allowed`, `ps_3_reg_allowed`, etc.) enforce per-profile register class/count/relative-addressing constraints.
  - `parser_vs_*` / `parser_ps_*` backend tables bind version to register validators, declaration behavior, predicate/coissue support.
  - `create_*_parser()` functions initialize shader type/version, choose backend, and inject built-in declarations for legacy profiles.
- **Dependencies**: `d3dcompiler_private.h` types/helpers, IR constructors from bytecode writer side (`alloc_instr`, `add_instruction`, `record_declaration`, `record_sampler`, `add_const*`), Wine debug/logging.
- **Integration role**: Semantic bridge between grammar (`asmshader.y`) and bytecode emission (`shader_write_bytecode` in `bytecodewriter.c`).
- **Risks**:
  - High complexity around legacy instruction normalization (`tex*` family) can cause subtle behavioral mismatches.
  - Many error paths set parse status but continue; downstream code must consistently honor `PARSE_ERR`.
  - Manual register remapping tables are fragile if D3D semantics/extensions evolve.
- **Study notes**: Track flow as `create_*_parser` → grammar callbacks → `asmparser_*` validators/transformers → IR arrays. Compare each profile’s backend table to understand feature gates.

## `sources/gaming/wine/dlls/d3dcompiler_43/asmshader.l`
- **Purpose**: Flex lexer for Direct3D assembly text; tokenizes opcodes, registers, modifiers, declarations, shader version markers, immediates, and comments.
- **Important symbols/config**:
  - `%option prefix="asmshader_"` namespaced scanner symbols for coexistence.
  - Regex sets for register families (`REG_TEMP`, `REG_CONSTFLOAT`, `REG_TEXCRDOUT`, etc.) and declaration semantics (`_position`, `_texcoord`, sampler types).
  - Immediate token (`IMMVAL`) captures numeric value and integer-vs-float hint.
  - Version tokens (`vs_1_0`, `ps_3_0`, dotted/underscore forms) drive parser profile selection.
  - Unknown token path emits `asmparser_message` + `PARSE_ERR`.
- **Dependencies**: `asmshader.tab.h` token definitions from Bison output, shared global parser context `asm_ctx`, message/status helpers.
- **Integration role**: Front-end lexical stage feeding `asmshader.y`; entrypoint `SlAssembleShader()` sets scanner buffer and triggers parse.
- **Risks**:
  - Uses `atoi/atof` without range/error checks; malformed large literals may degrade diagnostics.
  - Preprocessor directive line handling is TODO, so error line numbers can drift with `#line`-like inputs.
- **Study notes**: Keep lexer+grammar synchronized; token name/semantic mismatches are a common failure mode when adding instructions/modifiers.

## `sources/gaming/wine/dlls/d3dcompiler_43/asmshader.y`
- **Purpose**: Bison grammar that parses shader assembly syntax into semantic actions on `asm_ctx` (parser backend interface).
- **Important symbols/config**:
  - Global `struct asm_parser asm_ctx` stores parse state, messages, current backend.
  - `version_marker` rule selects profile via `create_vs*/create_ps*`.
  - `instruction` rule set maps assembly forms to internal opcodes (`BWRITERSIO_*`) and expected source counts.
  - Register/value grammar handles writemasks, swizzles, source modifiers, relative addressing, and predicate/coissue forms.
  - `parse_asm_shader()` initializes context, runs parser, returns shader or frees on fatal parse error.
- **Dependencies**: lexer token stream from `asmshader.l`, backend callbacks in `asmparser.c`, shared debug/diagnostic utilities.
- **Integration role**: Syntactic layer between raw text and IR construction; delegates profile legality to backend callbacks.
- **Risks**:
  - Grammar has many permissive “warn then continue” branches; can produce partially valid IR with warnings.
  - Complex modifier combinations and relative addressing rules are error-prone and spread across grammar + backend checks.
  - Global `asm_ctx` implies non-reentrant parse behavior.
- **Study notes**: Read with `asmparser.c` side-by-side: grammar accepts syntax, backend enforces profile semantics. `sregs` accumulation logic is worth scrutiny for bounds/initialization behavior.

## `sources/gaming/wine/dlls/d3dcompiler_43/blob.c`
- **Purpose**: Implements `ID3DBlob` COM object and blob-related D3DCompiler APIs (create/read/write, extract DXBC parts, strip shader data).
- **Important symbols/config**:
  - `struct d3dcompiler_blob` with COM vtable, refcount, `size`, `data`.
  - COM methods: `QueryInterface/AddRef/Release`, `GetBufferPointer/GetBufferSize`.
  - Public APIs: `D3DCreateBlob`, `D3DGetBlobPart` and wrappers (`D3DGetInputSignatureBlob`, etc.), `D3DStripShader`, file I/O helpers.
  - DXBC part filtering via tags (`TAG_ISGN`, `TAG_OSGN`, `TAG_SDBG`, etc.) using `check_blob_part` / `check_blob_strip`.
- **Dependencies**: vkd3d DXBC parse/serialize APIs (`vkd3d_shader_parse_dxbc`, `vkd3d_shader_serialize_dxbc`), Windows file APIs, Wine debug helpers.
- **Integration role**: Data-container and post-processing utility layer used by higher-level compile/reflection paths and external callers expecting native-like `d3dcompiler_43` behavior.
- **Risks**:
  - Some flags/parts are explicitly unhandled (`FIXME`), so compatibility gaps remain.
  - File-size/read-size conversions (`SIZE_T` vs `DWORD`) require care on large files.
  - Returns `E_FAIL` for several parse/selection failures; callers needing granular diagnostics may get limited detail.
- **Study notes**: Focus on DXBC section selection semantics; this file is primarily API behavior/compat glue, not shader IR logic.

## `sources/gaming/wine/dlls/d3dcompiler_43/bytecodewriter.c`
- **Purpose**: Converts internal shader IR (`bwriter_shader`) into D3D9-era shader bytecode tokens across VS/PS profiles 1.x, 2.0/2.x, 3.0.
- **Important symbols/config**:
  - Core IR mutators: `alloc_instr`, `add_instruction`, `add_const*`, `record_declaration`, `record_sampler`.
  - Conversion helpers: `d3d9_*` mapping functions for register/opcode/modifier/swizzle/writemask/compare/sampler tokens.
  - Backend architecture:
    - `bytecode_backend` function table (header/end/srcreg/dstreg/opcode/instruction handlers).
    - Per-profile handler tables (`vs_1_x_handlers`, `ps_2_x_handlers`, etc.).
    - `shader_backends[]` version dispatch map.
  - `shader_write_bytecode()` orchestrates backend selection, header/constants/declarations emission, per-instruction encoding, termination.
  - `SlDeleteShader()` owns full IR cleanup.
- **Dependencies**: `d3d9types.h` token constants, shared private shader structs/enums, Wine logging.
- **Integration role**: Backend emitter used after parsing/IR build; final step that produces consumable shader bytecode blobs.
- **Risks**:
  - Extensive profile-specific special casing (especially PS1.x tex/path mappings) is brittle and easy to regress.
  - Many unsupported paths set `E_INVALIDARG`; behavior must match native expectations for edge shaders.
  - Recursive relative-address token emission (`vs_2_srcreg`, `sm_3_srcreg`) assumes valid rel-reg trees.
- **Study notes**: Best read in layers: generic token encoding helpers → per-profile register encoding → per-profile opcode handler tables → top-level `shader_write_bytecode` flow. This file is the authoritative compatibility logic for legacy shader model emission.

