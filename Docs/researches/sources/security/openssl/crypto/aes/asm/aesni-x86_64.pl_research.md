# Research: sources/security/openssl/crypto/aes/asm/aesni-x86_64.pl

Source group: `group-026813-0417875dd5be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/aes/asm/aesni-x86.pl`

- **Purpose:** Perl/perlasm generator for 32-bit x86 AES-NI assembly, covering single-block AES and mode-specific fast paths (ECB, CBC, CTR32, CCM64, XTS, OCB), plus key schedule setup.
- **Important symbols/configuration:**  
  - `$PREFIX="aesni"` (or `"AES"` for drop-in replacement behavior).  
  - `$inline=1` controls whether single-block core is inlined (`aesni_inline_generate1`) vs separate `_aesni_{en|de}crypt1`.  
  - Capability hook: `OPENSSL_ia32cap_P` for CPU feature-sensitive key expansion paths.  
  - AES round count read from `AES_KEY` at offset `240`, repeatedly used by all mode kernels.  
  - Core private kernels: `_aesni_{en|de}crypt{1,2,3,4,6}` with interleave factors tuned for 32-bit register pressure.
- **Dependencies:**  
  - Requires `x86asm.pl` (perlasm backend) and OpenSSL perlasm macros (`function_begin`, `movups`, label helpers, etc.).  
  - Assumes OpenSSL AES key schedule memory layout and mode call conventions.  
  - Uses raw opcode emission helpers (`aesenc`, `aesdec`, `aeskeygenassist`, etc.) for AES-NI instructions.
- **Integration role:**  
  - Build-time source that emits architecture-specific assembly for libcrypto.  
  - Acts as the low-level acceleration backend used by OpenSSL AES mode glue; comments explicitly reference engine usage and compatibility replacement mode.
- **Risks / maintenance concerns:**  
  - Very high complexity and tight coupling to ABI/register allocation; small edits can break correctness silently.  
  - Heavy manual stack/register hygiene; bugs here can become crash/corruption issues.  
  - Tail/partial-block handling (CBC padding-like tail copy, XTS ciphertext stealing, OCB/CCM counters) is correctness-critical and hard to audit.  
  - CPU-dependent “alt” key expansion paths increase test matrix burden.
- **Study notes:**  
  - Start with `aesni_generate{2,3,4,6}` to understand interleaving model, then see how mode wrappers dispatch by block count.  
  - Trace `_aesni_set_encrypt_key` and `${PREFIX}_set_decrypt_key` for key schedule derivation/inversion workflow.  
  - For mode semantics, read `aesni_ctr32_encrypt_blocks`, `aesni_xts_{en,de}crypt`, and `aesni_ocb_{en,de}crypt` in that order (counter/tweak math patterns recur).

## `sources/security/openssl/crypto/aes/asm/aesni-x86_64.pl`

- **Purpose:** Perl generator producing x86_64 AES-NI assembly (via translator), with broader interleave and platform-specific ABI handling (Unix/Win64), for the same AES primitives/modes as x86 plus 8-way kernels.
- **Important symbols/configuration:**  
  - `$PREFIX="aesni"` switch for naming/compat mode.  
  - `$flavour`, `$output`, `$win64` drive assembler syntax and ABI path.  
  - Register maps (`$inp/$out/$len/$key` + XMM allocations) centralize calling convention adaptation.  
  - Private cores: `_aesni_{en|de}crypt{2,3,4,6,8}`; 8-way exists here (not in 32-bit) due to larger register file.  
  - Dynamic opcode rewriting helpers (`aesni`, `movbe`) post-process generated text to encode AES instructions/opcodes precisely.
- **Dependencies:**  
  - Requires `x86_64-xlate.pl` translator and perlasm toolchain.  
  - Uses external `OPENSSL_ia32cap_P` for feature-aware decisions (including special CTR handling for Silvermont traits).  
  - Relies on AES key schedule layout (`rounds` at offset `240`) and OpenSSL mode APIs.
- **Integration role:**  
  - Main 64-bit AES-NI backend for OpenSSL’s low-level AES paths; generates callable symbols like `aesni_ecb_encrypt`, `aesni_ctr32_encrypt_blocks`, `aesni_xts_*`, `aesni_ocb_*`, `${PREFIX}_cbc_encrypt`, and key setup routines.  
  - Includes Win64 SEH metadata/handlers (`.pdata/.xdata`) so assembly integrates with Windows unwinding.
- **Risks / maintenance concerns:**  
  - Cross-platform ABI complexity is significant; Win64 save/restore + SEH blocks are easy to regress.  
  - Extensive manual unrolling and interleave scheduling makes logic fragile under modification.  
  - Feature-conditional paths (e.g., MOVBE/XSAVE heuristics) can be difficult to validate across CPUs.  
  - Security-sensitive code path depends on exact stack/register clearing discipline.
- **Study notes:**  
  - Read generation flow top-down: helper emitters -> `_aesni_*cryptN` kernels -> mode wrappers -> key schedule routines -> rodata/SEH epilogue.  
  - Compare x86 vs x86_64 interleave strategy: 6-way ceiling on x86 vs 8-way kernels here.  
  - For audits, isolate one mode at a time and verify three layers: pre/post XOR math, kernel call contract (`$key/$rounds` clobbering), and tail/partial handling.

