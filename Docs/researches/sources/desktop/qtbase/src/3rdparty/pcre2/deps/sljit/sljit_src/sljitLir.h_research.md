# Research: sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitLir.h

Source group: `group-014019-c84ccf1379d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitLir.h`

- **Purpose**
  - Primary public API/header for SLJIT’s low-level IR (LIR): defines register model, operand encoding, opcode constants, compiler state structs, and all JIT emission/serialization/runtime-patching entry points.
  - Acts as the contract between architecture-neutral code generation logic and architecture-specific backends selected by config macros.

- **Important symbols and configuration**
  - Versioning and status: `SLJIT_MAJOR_VERSION`, `SLJIT_MINOR_VERSION`, `SLJIT_SUCCESS`, `SLJIT_ERR_*`.
  - Register namespace and ABI abstraction:
    - GPR: `SLJIT_R*`, `SLJIT_S*`, `SLJIT_SP`, `SLJIT_RETURN_REG`.
    - FP: `SLJIT_FR*`, `SLJIT_FS*`, `SLJIT_RETURN_FREG`.
    - Vector: `SLJIT_VR*`, `SLJIT_VS*`.
    - Overlap model between scratch/saved regs is core to portability and calling convention behavior.
  - Argument signature encoding: `SLJIT_ARG_TYPE_*`, `SLJIT_ARG_RETURN`, `SLJIT_ARG_VALUE`, shorthand `SLJIT_ARGS0..4`/`...V`.
  - Compiler context struct: `struct sljit_compiler` tracks labels/jumps/consts, register budget, local stack, allocator/user data, executable mapping offset, and many architecture/debug conditional fields.
  - Core lifecycle APIs: `sljit_create_compiler`, `sljit_emit_enter`/`sljit_set_context`, emit ops, `sljit_generate_code`, `sljit_free_code`, `sljit_free_compiler`.
  - Feature probing and portability controls: `sljit_has_cpu_feature`, `sljit_cmp_info`, `SLJIT_HAS_*`, `SLJIT_MEM_SUPP`, SIMD capability/test flags.
  - Runtime patching/self-modifying support: `SLJIT_REWRITABLE_JUMP`, `sljit_set_jump_addr`, `sljit_set_const`, read-only buffer write window APIs.
  - Serialization/AOT helpers: `sljit_serialize_compiler`, `sljit_deserialize_compiler`, label/jump/const iterators.
  - Heavy compile-time configurability via included config headers:
    - `sljitConfigCPU.h`, `sljitConfig.h`, `sljitConfigInternal.h`
    - optional hooks `sljitConfigPre.h`, `sljitConfigPost.h`.

- **Dependencies**
  - Hard dependency on SLJIT config/type/macros from the above headers (`sljit_sw`, `sljit_uw`, `SLJIT_API_FUNC_ATTRIBUTE`, CPU feature macros, allocator macros).
  - Uses `FILE*` when `SLJIT_VERBOSE` is enabled.
  - Behavior and available fields/APIs vary significantly with compile-time defines (`SLJIT_CONFIG_X86_*`, `SLJIT_CONFIG_ARM_*`, `SLJIT_SEPARATE_VECTOR_REGISTERS`, `SLJIT_ARGUMENT_CHECKS`, `SLJIT_INDIRECT_CALL`, etc.).

- **Integration role in this repo**
  - This is vendored infrastructure under PCRE2’s dependency tree in QtBase; it provides the JIT interface layer PCRE2 relies on for generating machine code across CPUs.
  - Serves as a stable boundary for higher-level regex/JIT code while hiding backend-specific emission details behind uniform `sljit_emit_*` APIs.

- **Risks / sharp edges**
  - Mis-specified calling context (`sljit_emit_enter` args, arg type encoding, register counts) can produce invalid code or ABI breakage.
  - Many operations are architecture-conditional or partially emulated; unsupported forms return `SLJIT_ERR_UNSUPPORTED` and must be handled.
  - Alignment/addressing constraints are strict; unaligned behavior depends on `SLJIT_UNALIGNED` and specialized mem APIs.
  - Certain ops have explicit undefined behavior on bad operands (e.g., divide by zero; signed min/-1 divide edge).
  - x86-32 “virtual registers” (`R3..R6`/`S3..S6`) cannot be used in addressing; easy portability footgun.
  - Runtime patching requires correct executable mapping offset handling (`sljit_get_executable_offset`) to avoid writing wrong mapping.

- **Study notes**
  - Read in this order for onboarding: register model and arg macros -> `sljit_emit_enter` context rules -> operand macros (`SLJIT_MEM*`, `SLJIT_IMM`) -> op families (`op0/op1/op2`, fp, simd, atomic) -> jump/label/patching -> serialization.
  - Treat this header as specification: comments encode many semantic guarantees and undefined cases not obvious from function signatures alone.
  - For architecture bring-up/debugging, focus on `sljit_has_cpu_feature`, `SLJIT_MEM_SUPP`, and conditional fields in `struct sljit_compiler` to understand backend capability surface.

