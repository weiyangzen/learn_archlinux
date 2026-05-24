## FILE: `sources/security/openssl/crypto/rc5/asm/rc5-586.pl`

### Purpose
Perl-based OpenSSL perlasm generator for 32-bit x86 RC5 routines. It emits assembly implementations of:
- `RC5_32_encrypt` (block encrypt)
- `RC5_32_decrypt` (block decrypt via same generator subroutine with `enc=0`)
- `RC5_32_cbc_encrypt` (CBC wrapper via shared `cbc.pl` helper)

### Important symbols / configuration
- `$RC5_MAX_ROUNDS=16`: hard upper bound used for loop generation.
- `$RC5_32_OFF=($RC5_MAX_ROUNDS+2)*4`: computed schedule-related offset (defined here but not used in this snippet).
- Register assignments:
  - `$A="edi"`, `$B="esi"`: RC5 block words.
  - `$S="ebp"`: key schedule pointer.
  - `$r="ebx"`: runtime round count loaded from `S[0]`.
  - Temps: `$tmp1="eax"`, `$tmpc="ecx"` (rotation count), `$tmp4="edx"` (input block ptr).
- Entry generation flow:
  - `asm_init(...)`
  - emit encrypt/decrypt functions
  - emit CBC adapter: `cbc("RC5_32_cbc_encrypt", ...)`
  - `asm_finish()`

### Dependencies
- `x86asm.pl`: perlasm instruction macros (`mov`, `add`, `rotl`, labels, function prolog/epilog).
- `cbc.pl`: generic CBC-mode code generator using provided block funcs.
- OpenSSL build pipeline that runs `.pl` perlasm scripts to produce target `.s/.asm`.

### Integration role
This file is the architecture-specific fast path for RC5 on IA-32. Higher-level OpenSSL RC5 code can dispatch into these generated symbols, while CBC mode is composed here by binding RC5 block ops into a common CBC template.

### Behavioral details
- Encrypt path pre-adds `S[1]`/`S[2]` to A/B, then iterates up to 16 rounds.
- Runtime early-exit checks after rounds 8 and 12 (`cmp $r, i+1; je rc5_exit`) support shorter configured round counts without separate full functions.
- Decrypt path branches to labels for 12- or 8-round starts, otherwise runs full 16-round reverse loop, then post-subtracts initial subkeys.

### Risks / caveats
- Legacy cipher/assembly: RC5 is generally disabled or considered obsolete in many modern builds/policies.
- Architecture-limited: 32-bit x86 only; portability relies on alternative implementations elsewhere.
- Constant-time concerns are not explicit here; data-dependent rotate counts are algorithmic, but side-channel posture depends on platform/microarchitecture and broader OpenSSL mitigations.
- Correctness relies on key schedule layout assumptions (`S[0]=rounds`, subkeys at fixed offsets).

### Study notes
- To understand generated machine code, inspect perlasm macro expansions in `x86asm.pl` and built artifacts.
- Compare this with non-asm RC5 implementations to validate round-index/offset mapping.
- Verify where RC5 is enabled/disabled in the current OpenSSL config to assess runtime relevance.
