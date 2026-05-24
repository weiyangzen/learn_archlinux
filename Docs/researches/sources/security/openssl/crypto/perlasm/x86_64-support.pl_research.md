# Research: sources/security/openssl/crypto/perlasm/x86_64-support.pl

Source group: `group-026899-f4b04e2f2297`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/perlasm/README.md`
- **Purpose:** High-level usage guide for OpenSSL’s Perl-based assembler generation layer (`perlasm`) for x86-era codegen.
- **Important symbols/config:** `asm_init`, `asm_finish`, function wrappers (`function_begin/end`), address helpers (`BP`, `DWP`), stack/param helpers (`wparam`, `swtmp`), and `cbc(...)` generator API.
- **Dependencies:** Assumes inclusion of `x86asm.pl` and backend packages (`x86ms.pl`, `x86unix.pl`), plus per-backend assembler output conventions.
- **Integration role:** Onboarding/spec file for writing perlasm emitters that target multiple assembler syntaxes from one Perl source.
- **Risks:** Documentation reflects legacy x86 focus and may not cover newer perlasm translators/features; examples are intentionally unoptimized and easy to cargo-cult.
- **Study notes:** Treat this as conceptual API documentation; verify current behavior in backend files (`x86asm.pl`, `x86gas.pl`, etc.) before changing emitters.

## `sources/security/openssl/crypto/perlasm/arm-xlate.pl`
- **Purpose:** ARM/ARM64 assembly post-processor that rewrites generic perlasm-style input into platform-specific assembler dialect output (`linux*`, `ios*`, `win64`).
- **Important symbols/config:** `$flavour`, `%GLOBALS`, directive handlers (`$arch`, `$type`, `$size`, `$comm`, `$globl`, `$hidden`, `$inst`), `expand_line`, `range`, `adrp` rewrite logic.
- **Dependencies:** Perl `strict`; consumes stdin assembly-like text and emits final assembler text to output file.
- **Integration role:** Final translation stage for ARM-family perlasm generators, normalizing symbols, directives, labels, and syntax quirks across toolchains.
- **Risks:** Heavy regex/eval-based opcode dispatch is brittle; subtle flavour regex paths can silently alter output; runtime `die` checks (e.g., `ldr q/d,=imm` length) can break builds on edge inputs.
- **Study notes:** Start from flavour-specific directive closures, then trace `while(<>)` pipeline: strip/normalize -> label/global remap -> mnemonic transform -> safety checks.

## `sources/security/openssl/crypto/perlasm/cbc.pl`
- **Purpose:** Code generator subroutine `cbc(...)` that emits x86 assembly for CBC encrypt/decrypt wrappers around block cipher primitives.
- **Important symbols/config:** Parameters `($name,$enc_func,$dec_func,$swap,$iv_off,$enc_off,$p1,$p2,$p3)`, labels for loops/tail handling (`encrypt_loop`, `decrypt_loop`, `PIC_point`, jump tables), and stack layout via `$data_off`.
- **Dependencies:** Expects perlasm core helpers (`function_begin_B`, `DWP`, `wparam`, emit ops, label helpers) from `x86asm.pl` backend.
- **Integration role:** Reusable meta-generator used by multiple ciphers (DES/BF examples) to avoid hand-maintaining CBC glue in assembly.
- **Risks:** Complex manual stack/register choreography; tail-byte jump-table paths are fragile; correctness depends on caller-provided parameter positions and endian-swap flag.
- **Study notes:** Validate in three paths separately: full-block encrypt, full-block decrypt, and partial-block tail handling (both directions).

## `sources/security/openssl/crypto/perlasm/ppc-xlate.pl`
- **Purpose:** PowerPC perlasm translator that maps generic/extended mnemonics into assembler output across AIX/Linux/OSX variants.
- **Important symbols/config:** Flavour-specific directive mappers (`$type`, `$globl`, `$text`, `$size`, `$quad`), register-number transforms (`vsr2vr*`), and many synthetic opcode encoders for ISA gaps/toolchain limitations.
- **Dependencies:** Perl runtime; reads textual assembly input and emits transformed output; behavior keyed heavily by `$flavour`.
- **Integration role:** Compatibility layer that lets one perlasm source target multiple PPC assemblers/ABIs and newer ISA features via explicit `.long` encodings.
- **Risks:** Manual instruction encoding and fallback pseudo-ops are error-prone; ABI-specific symbol/function descriptor handling is subtle (especially PPC64 ELFv1/v2 and AIX).
- **Study notes:** For any opcode issue, first check whether it is native pass-through or custom encoder path; many “instructions” are intentionally synthesized.

## `sources/security/openssl/crypto/perlasm/riscv.pm`
- **Purpose:** RISC-V instruction encoding helper module for scalar/vector/crypto instructions, emitting `.word` encodings and fallback helper code sequences.
- **Important symbols/config:** Register parsers (`read_reg`, `read_vreg`), vector config parsers (`read_sew`, `read_lmul`, tail/mask policy), mask handling (`read_mask_vreg`), many instruction encoder subs (`aes64*`, `v*`, `vaes*`, `vsha*`, etc.).
- **Dependencies:** Perl `strict/warnings`; optional `Devel::StackTrace` for richer error diagnostics.
- **Integration role:** Central encoding library used by perlasm RISC-V generators to avoid assembler-version dependency on mnemonic support.
- **Risks:** Large surface of hand-encoded templates; immediate/range validation is uneven (some direct shifts without explicit bounds checks); duplicate-like names (e.g., `vrgather_vv` appears in multiple areas) increase maintenance risk.
- **Study notes:** Treat as encoding reference: verify bitfield composition per instruction class before modifying; parser helpers are shared failure points.

## `sources/security/openssl/crypto/perlasm/s390x.pm`
- **Purpose:** Full Perl package (`perlasm::s390x`) for generating s390x assembly, including mnemonic APIs and low-level instruction format encoders.
- **Important symbols/config:** Exported APIs (`PERLASM_BEGIN/END`, `LABEL`, `INCLUDE`), feature-tag exports (`SCF`, `MSA*`, `VX/VXE/VXD`), numerous mnemonic wrappers, and core format encoders (`RRE`, `RRFb`, `VRI*`, `VRR*`, etc.).
- **Dependencies:** `Exporter`, `Carp`, `bigint`; no strict assembler text parsing from stdin, this is programmatic emission.
- **Integration role:** Architecture-specific DSL and encoder backend for OpenSSL s390x optimized assembly generation.
- **Risks:** Very large opcode surface with manual argument/range parsing via `eval` in helpers (`get_I`, `get_DB`, etc.); incorrect format selection can silently misencode instructions.
- **Study notes:** Learn by layers: mnemonic wrapper -> format encoder -> operand parser; `err()` + `confess` patterns are key for debugging malformed calls.

## `sources/security/openssl/crypto/perlasm/sparcv9_modes.pl`
- **Purpose:** Generates SPARC T4-oriented mode implementations (CBC/CTR/XTS) for AES/Camellia with VIS/AES instruction encoding support.
- **Important symbols/config:** ABI setup (`asm_init`, `$::bias`, `$::frame`, `$::size_t_cc`), mode generators (`alg_cbc_*`, `alg_ctr32_implement`, `alg_xts_implement`), and explicit opcode encoders (`unvis*`, `unaes_*`, `uncamellia*`, `undes`, `emit_assembler`).
- **Dependencies:** Relies on global perlasm code buffer (`$::code`) and external cipher round/key-load symbols.
- **Integration role:** High-performance SPARC mode glue with architecture-specific store/prefetch behavior and instruction-encoding portability across assembler capability levels.
- **Risks:** Highly optimized control flow with alignment/partial-store paths is hard to audit; CPU/ASI assumptions are explicitly monocultural; mixed global variable usage (e.g., `$::code` vs `$code` in shown content) is a maintenance hazard.
- **Study notes:** Analyze per mode and per hot path (aligned fast path vs fallback); `emit_assembler` regex rewrite stage is crucial for final emitted opcode correctness.

## `sources/security/openssl/crypto/perlasm/x86_64-support.pl`
- **Purpose:** Tiny support helpers for x86_64 perlasm to abstract pointer width/register naming across `elf32` vs 64-bit flavours.
- **Important symbols/config:** `pointer_size($flavour)` and `pointer_register($flavour,$reg)`.
- **Dependencies:** None beyond Perl; consumed by other perlasm generators.
- **Integration role:** Reduces duplication when same generator supports ILP32-on-x86_64 (`elf32`) and LP64.
- **Risks:** Minimal logic but relies on register-name conventions; unexpected register spellings could produce invalid mappings.
- **Study notes:** Safe utility file; changes here can fan out broadly across multi-flavour generators.

## `sources/security/openssl/crypto/perlasm/x86_64-xlate.pl`
- **Purpose:** Core AT&T-to-{GAS-distilled, MASM, NASM} translator for x86_64 perlasm outputs, including ABI adaptation and assembler-compatibility shims.
- **Important symbols/config:** Flavour detection (`mingw64`, `macosx`, `masm`, `nasm`, `elf*`), token parsers (`opcode`, `ea`, `register`, `directive`, `cfi_directive`), auto Win64 prologue/epilogue logic, manual opcode emitters (`movq`, `pclmulqdq`, `endbranch`, etc.), CET note emission.
- **Dependencies:** Uses environment tools (`CC`, `ml64`, `nasm`) for capability detection; processes stdin assembly and writes translated output.
- **Integration role:** Critical cross-platform bridge enabling single perlasm source to produce working binaries across Unix/Windows assemblers and unwind/CET requirements.
- **Risks:** Very high complexity and regex-driven parsing; silent semantic changes (auto ABI gear) if `.type` metadata is wrong; CFI/SEH transformations are correctness-critical for exception unwinding.
- **Study notes:** Start with parser object flow, then directive/state machines (`%globals`, current function/segment, CFI state); this file is a key change-control hotspot.

## `sources/security/openssl/crypto/perlasm/x86asm.pl`
- **Purpose:** Legacy x86 perlasm frontend API that normalizes pseudo-instructions/helpers and dispatches to backend emitters (`x86gas`, `x86masm`, `x86nasm`).
- **Important symbols/config:** `asm_init/finish`, `AUTOLOAD` opcode dispatch, stack tracking helpers, register-byte helpers (`LB/HB`), label/function lifecycle helpers, compatibility opcode aliases and hand-encoded newer instructions.
- **Dependencies:** Loads one backend by flavour; shared globals (`@out`, `$stack`, labels) are central.
- **Integration role:** Author-facing DSL layer for writing architecture-specific Perl emitters once and targeting multiple assemblers.
- **Risks:** `AUTOLOAD` can mask typos into emitted assembly; global mutable state is easy to misuse; i386 emulation paths increase branching complexity.
- **Study notes:** Understand backend contract (`generic`, `file`, `function_begin_B`, etc.) before modifying helpers.

## `sources/security/openssl/crypto/perlasm/x86gas.pl`
- **Purpose:** GAS backend implementation for `x86asm.pl`, formatting instructions/directives/symbols for ELF/a.out/COFF/macOS GAS-like assemblers.
- **Important symbols/config:** `::generic` (argument reversal, suffixing), memory operand builders (`DWP/BP/WP`), function prologue/metadata emission, PIC helpers (`picmeup`), init section emission, CET property note emission.
- **Dependencies:** Uses global flags from `x86asm.pl` (`$::elf`, `$::pic`, `$::macosx`, etc.) and writes into shared `@::out`.
- **Integration role:** Primary Unix-oriented x86 assembler emitter for perlasm.
- **Risks:** Format conditionals across many object formats can regress obscure targets; implicit operand-size inference may fail on uncommon patterns.
- **Study notes:** Verify output differences by target flag combinations (ELF vs macOS vs COFF) when touching symbol/section logic.

## `sources/security/openssl/crypto/perlasm/x86masm.pl`
- **Purpose:** MASM backend for `x86asm.pl`, translating perlasm operations to Win32/ML syntax and segment model.
- **Important symbols/config:** MASM-specific `::generic`, memory formatter `get_mem`, segment lifecycle (`file`, `dataseg`, `file_end`), function wrappers, `.SAFESEH` helper.
- **Dependencies:** Shared globals from `x86asm.pl`; assumes MASM syntax/segment conventions.
- **Integration role:** Windows MASM output path for legacy x86 perlasm modules.
- **Risks:** Segment switching and symbol decoration are brittle; syntax rewrites (e.g., `lea` -> `mov OFFSET`) can mis-handle edge forms.
- **Study notes:** Pay attention to MASM version assumptions and x86 feature headers injection (`.XMM` block).

## `sources/security/openssl/crypto/perlasm/x86nasm.pl`
- **Purpose:** NASM backend for `x86asm.pl`, emitting NASM/MWERKS-compatible x86 assembly.
- **Important symbols/config:** NASM-specific `::generic`, memory builder `get_mem`, section/segment emission, function/global labels, optional safe SEH emission by NASM version.
- **Dependencies:** Shared perlasm globals and flavour flags (`$::mwerks`, `$::win32`).
- **Integration role:** Alternate Windows-oriented backend (and some non-MS toolchains) for x86 perlasm outputs.
- **Risks:** Dialect branching (`mwerks` vs normal NASM) raises compatibility burden; directive decoration differences can break older assemblers.
- **Study notes:** Compare side-by-side with `x86masm.pl` for Windows behavior parity and with `x86gas.pl` for semantic equivalence.

