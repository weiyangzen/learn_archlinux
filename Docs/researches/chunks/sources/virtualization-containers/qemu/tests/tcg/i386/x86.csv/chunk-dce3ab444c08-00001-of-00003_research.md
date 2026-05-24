## `sources/virtualization-containers/qemu/tests/tcg/i386/x86.csv` (chunk `00001/00003`)

- **Purpose:** Canonical x86 instruction metadata table (Intel mnemonic, Go asm mnemonic, GNU mnemonic, encoding, mode validity, CPUID gates, tags, operand access semantics, size metadata). This chunk includes the file header/spec plus a large body from `PUSH`/`AAA` through AVX/AVX512 `VCVT*` entries (truncated mid-row).
- **Important symbols/configuration:**  
  `Valid32`/`Valid64` use Intel-style status codes (`V`, `N.S.`, `N.E.`, etc.); CPUID feature column includes flags (`SSE4_1`, `AVX512F`, `BMI2`, etc.) and legacy baselines (`486`, `P6`); tags include behavior/encoding hints like `operand16|32|64`, `default64`, `address16|32|64`, `modrm_memonly`, `modrm_regonly`, `pseudo`, `pseudo64`, `amd`, plus AVX512 displacement hints (`scaleX`, `bscaleX`).
- **Instruction-modeling details captured:**  
  Operand grammar (e.g., `r/m*`, `xmmV`, `ymmV`, `k` masks, `imm8u:4`), explicit read/write signatures (e.g., `rw,r`), and encodings with prefixes (`REX.W`, `VEX.*`, `EVEX.*`) are central for assembler/disassembler/test generation.
- **Dependencies noted in-file:**  
  Declared upstream source is Go x/arch (`golang.org/x/arch/x86`, historical `golang.org/s/x86.csv`); related tooling listed: `x86csv`, `x86spec`, `x86map`, `x86avxgen`.
- **Integration role (inference from path + content):**  
  Likely a reference dataset for x86 decode/encode expectations in QEMU TCG i386 tests, especially feature-gated instruction coverage and operand/form validation.
- **Risks / caveats:**  
  File version is old (`2018-05-08`), so newer ISA forms may be missing or differ from current manuals; many alias/pseudo rows can cause duplicate-form confusion if not filtered; mixed mnemonic ecosystems (Intel/Go/GNU) can cause mapping mistakes; mode-validity and `default64` semantics are easy to mis-handle; this chunk ends mid-record (`VCVTTPS2UDQ...`), so any parser/research must merge with later chunks.
- **Study notes:**  
  Parse as CSV after skipping top `#` block; treat tag field as a secondary comma-list inside a CSV field; rely on `read/write` and `modrm_*` tags to distinguish otherwise similar opcodes; when building analyses, normalize pseudo aliases and gate rows by CPUID + mode validity first.
