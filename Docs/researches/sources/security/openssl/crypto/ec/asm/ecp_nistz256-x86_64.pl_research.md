# Research: sources/security/openssl/crypto/ec/asm/ecp_nistz256-x86_64.pl

Source group: `group-026863-2eba2f416342`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/ec/asm/ecp_nistz256-x86.pl`

- **Purpose**: PerlAsm generator for 32-bit x86 NIST P-256 field/point arithmetic (`ecp_nistz256_*`), including Montgomery ops and Jacobian point add/double, with optional SSE2 path.
- **Important symbols/config**:
  - Build-time switch: `-DOPENSSL_IA32_SSE2` enables SSE2-aware codegen and references `OPENSSL_ia32cap_P`.
  - Embedded constants: `RR`, `ONE_mont`, `ONE`, and generated `ecp_nistz256_precomputed`.
  - Core routines: `_ecp_nistz256_add/sub/div_by_2/mul_mont`, `ecp_nistz256_point_double`, `ecp_nistz256_point_add`, `ecp_nistz256_point_add_affine`, `scatter/gather_w5/w7`.
- **Dependencies**:
  - `x86asm.pl` PerlAsm backend.
  - `ecp_nistz256_table.c` parsed at generation time; hard size check `64*16*37`.
  - Runtime CPU capability word `OPENSSL_ia32cap_P`.
- **Integration role**: Backend implementation used by OpenSSL EC NISTZ256 codepaths; exposes C ABI functions matching higher-level EC code expectations.
- **Risks**:
  - Very high complexity and register/carry choreography; easy to break correctness with small edits.
  - Constant-time behavior depends on preserving mask/cmov/branch structure.
  - Tight coupling to table layout; table format changes will break generator.
- **Study notes**:
  - Start with `_ecp_nistz256_add/sub/mul_mont` invariants and reduction strategy (special prime form).
  - Then map point formulas in `point_double`/`point_add` comments to function call sequence.
  - Treat SSE2 and IALU mul paths as separate implementations to validate independently.

---

## `sources/security/openssl/crypto/ec/asm/ecp_nistz256-x86_64.pl`

- **Purpose**: PerlAsm generator for x86_64 NIST P-256, including field arithmetic, order arithmetic, Montgomery ops, table gather/scatter, and high-level point ops; includes ADX/BMI2 (`mulx/adcx/adox`) optimized variants.
- **Important symbols/config**:
  - Toolchain feature probing sets `$avx`/`$addx`; runtime dispatch also checks `OPENSSL_ia32cap_P`.
  - Constants: `.Lpoly`, `.LRR`, `.LONE_mont`, `.Lord`, `.LordK`, `.LOne/.LTwo/.LThree`.
  - Dual implementations: baseline `...q` and accelerated `...x` variants for mul/sqr and point ops.
  - Windows-specific SEH metadata and unwind handlers (`short_handler`, `full_handler`) generated when `$win64`.
- **Dependencies**:
  - `x86_64-xlate.pl` translator.
  - `ecp_nistz256_table.c` table ingestion and emission (`ecp_nistz256_precomputed`).
  - External symbol `OPENSSL_ia32cap_P`.
- **Integration role**: Primary high-performance backend for P-256 on x86_64, including both prime-field and scalar-order Montgomery math used by ECDH/ECDSA internals.
- **Risks**:
  - Dispatch correctness risk (assembler capability probe vs runtime CPU flags).
  - Platform-specific unwind/SEH paths can fail on ABI changes.
  - Extensive hand-scheduled arithmetic makes maintenance and auditing difficult.
- **Study notes**:
  - Read by layers: constants/reduction model -> `mul_mont/sqr_mont` -> `ord_*` -> point ops.
  - Compare `q` vs `x` helpers (`__ecp_nistz256_add_to*`, `sub_from*`, etc.) to understand ADX carry-flag dual-lane usage.
  - Validate that gather/scatter remain constant-time under both SSE and AVX2 paths.

---

## `sources/security/openssl/crypto/ec/asm/ecp_sm2p256-armv8.pl`

- **Purpose**: ARMv8/AArch64 PerlAsm generator for SM2 P-256 modular primitives (add/sub/div2/mul-by-3), plus full field multiply/square with custom reduction macro.
- **Important symbols/config**:
  - Constants: `.Lpoly`, `.Lord`, `.Lpoly_div_2`, `.Lord_div_2`.
  - Reusable generators: `bn_mod_add`, `bn_mod_sub`, `bn_mod_div_by_2`.
  - Core macro: `RDC` performs 512→256 reduction specialized for SM2 prime shape.
  - Exported routines include `ecp_sm2p256_mul`, `ecp_sm2p256_sqr`, and modular helpers.
- **Dependencies**:
  - `arm-xlate.pl` translator.
  - ARM assembler support for macros/instructions used (`umulh`, `extr`, etc.).
- **Integration role**: Low-level SM2 finite-field backend for AArch64 OpenSSL EC implementation.
- **Risks**:
  - `RDC` is dense and nontrivial; arithmetic proof burden is high.
  - Conditional selects (`csel`) are relied on for branchless modular correction.
  - ABI/register-save correctness is critical due to manual prologue/epilogue.
- **Study notes**:
  - First verify helper generators (`bn_mod_*`) independently.
  - Then trace `RDC` with symbolic limb notation shown in comments.
  - Confirm carry chains and final conditional subtraction against `.Lpoly`.

---

## `sources/security/openssl/crypto/ec/asm/ecp_sm2p256-riscv64.pl`

- **Purpose**: RISC-V64 Perl generator for SM2 P-256 modular arithmetic and mul/sqr with specialized reduction.
- **Important symbols/config**:
  - Uses strict Perl with local `riscv` helper module.
  - Register-management utilities (`use_reg`, `save_regs`, `load_regs`) auto-track callee-saved usage.
  - Constants: `.Lpoly`, `.Lord`, `.Lpoly_div_2`, `.Lord_div_2`.
  - Shared helpers: `bn_mod_add/sub/div_by_2`; macro `RDC` for Solinas-style reduction.
- **Dependencies**:
  - `riscv` PerlAsm support module from `../../perlasm`.
  - RISC-V toolchain supporting `mulhu`, etc.
- **Integration role**: Architecture backend for SM2 field ops on RV64 targets in OpenSSL.
- **Risks**:
  - Manual borrow/carry emulation via `sltu` chains is error-prone.
  - Constant-time relies on mask-based selection; any branch insertion is sensitive.
  - Register save/restore correctness depends on generator bookkeeping.
- **Study notes**:
  - Audit helper arithmetic first (especially borrow propagation).
  - Cross-check `RDC` comment algebra against emitted instruction blocks.
  - Verify stack alignment and saved-register set for each exported function.

---

## `sources/security/openssl/crypto/ec/asm/x25519-ppc64.pl`

- **Purpose**: PPC64 PerlAsm generator for X25519 low-level field primitives; includes radix-2^51 path and a disabled radix-2^64 path (`if (0)`).
- **Important symbols/config**:
  - Active implementation: `x25519_fe51_mul/sqr/mul121666`.
  - Inactive code block contains `fe64_*` routines and additional add/sub/tobytes logic.
  - Shared reduction label `.Lfe51_reduce` handles carry folding for 51-bit limbs.
  - Uses `ppc-xlate.pl`.
- **Dependencies**:
  - `ppc-xlate.pl` translator.
  - PPC64 integer multiply/high instructions and ABI conventions.
- **Integration role**: X25519 finite-field backend for PPC64, with performance tuned around historical core behavior (commented rationale for radix choice).
- **Risks**:
  - Dormant `if (0)` code can diverge from active path and mislead maintainers.
  - Reduction and carry code is tight and fragile.
  - Architecture-specific performance assumptions may age poorly.
- **Study notes**:
  - Focus on active radix-2^51 code; treat radix-2^64 as reference/legacy.
  - Validate limb bounds before/after `.Lfe51_reduce`.
  - Compare with x86_64 fe51 flow to understand shared algorithmic structure.

---

## `sources/security/openssl/crypto/ec/asm/x25519-x86_64.pl`

- **Purpose**: x86_64 PerlAsm generator for X25519 primitives. Always provides radix-2^51 routines; optionally provides radix-2^64 routines when ADX/BMI2 is available.
- **Important symbols/config**:
  - Build probing sets `$addx`; runtime eligibility via `x25519_fe64_eligible` reading `OPENSSL_ia32cap_P`.
  - Exported fe51: `x25519_fe51_mul/sqr/mul121666`.
  - Exported fe64 (when enabled): `x25519_fe64_mul/sqr/mul121666/add/sub/tobytes`; otherwise stubs `ud2`.
  - Win64 includes SEH/unwind metadata for each function.
- **Dependencies**:
  - `x86_64-xlate.pl` translator.
  - External `OPENSSL_ia32cap_P`.
- **Integration role**: Core X25519 field arithmetic backend; dynamic path selection allows fast 2^64 path on modern CPUs while preserving broad compatibility with 2^51 path.
- **Risks**:
  - Dual-radix maintenance burden and potential behavioral drift.
  - Capability detection must align with actual instruction use to avoid illegal opcodes.
  - Constant-time guarantees depend on preserving branchless reductions and mask handling.
- **Study notes**:
  - Read fe51 and fe64 as separate modules with distinct invariants.
  - For fe64, understand ADX carry-lane logic (`adcx` vs `adox`) and final reduction.
  - Confirm that fallback stub behavior is acceptable in unsupported configurations.

