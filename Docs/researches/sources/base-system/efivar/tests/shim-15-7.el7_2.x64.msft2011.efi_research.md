# Research: sources/base-system/efivar/tests/shim-15-7.el7_2.x64.msft2011.efi

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/efivar/tests/shim-15-7.el7_2.x64.msft2011.efi`
Chunk count: 5

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/efivar/tests/shim-15-7.el7_2.x64.msft2011.efi/chunk-05a1e67bf543-00001-of-00005_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/efivar/tests/shim-15-7.el7_2.x64.msft2011.efi/chunk-05a1e67bf543-00002-of-00005_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/efivar/tests/shim-15-7.el7_2.x64.msft2011.efi/chunk-05a1e67bf543-00003-of-00005_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/efivar/tests/shim-15-7.el7_2.x64.msft2011.efi/chunk-05a1e67bf543-00004-of-00005_research.md` |
| 5 | 1048576-1252576 | `Docs/researches/chunks/sources/base-system/efivar/tests/shim-15-7.el7_2.x64.msft2011.efi/chunk-05a1e67bf543-00005-of-00005_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-05a1e67bf543-00001-of-00005`

# Chunk Research: `shim-15-7.el7_2.x64.msft2011.efi` (chunk `00001/00005`)

## Scope
- Source file: `sources/base-system/efivar/tests/shim-15-7.el7_2.x64.msft2011.efi`
- Byte range analyzed: `0..262144` (`0x00000000..0x0003FFFF`)
- File total size (for boundary context): `1,252,576` bytes
- SHA-256 of analyzed chunk: `0e814de64eadb9a42a8bcffb3435142082cbd611f3d07ba4f15f3f902bf49783`
- Format detected from this chunk: `PE32+ executable (EFI application) x86-64`

## Visible Binary Structure In This Chunk

### PE/COFF headers (fully visible in this chunk)
- DOS magic: `MZ`
- PE header offset (`e_lfanew`): `0x80`
- PE signature: `PE\0\0`
- Machine: `0x8664` (x86_64)
- Number of sections: `9`
- TimeDateStamp: `0x00000000`
- SizeOfOptionalHeader: `240`
- COFF characteristics: `0x0206` (executable + stripped debug/line info flags)

### Optional header (PE32+)
- Magic: `0x20b` (PE32+)
- Entry point RVA: `0x1f000`
- Image base: `0x0`
- Subsystem: `10` (`EFI application`)
- DllCharacteristics: `0x0`
- SizeOfCode: `640000`
- SizeOfInitializedData: `471040`
- SizeOfImage: `1163264` (`0x11c000`)
- SizeOfHeaders: `1024`
- NumberOfRvaAndSizes: `16`

### Data directories declared in header
Only non-zero directories observed in this chunked header:
- Directory[4] Security: `VA/ptr=0x12fb98`, `size=0x2148`
- Directory[5] Base Reloc: `RVA=0xbc000`, `size=0x000a`

Note: For `IMAGE_DIRECTORY_ENTRY_SECURITY`, the address field is a file pointer, not an RVA. The security blob location is outside this chunk.

### Section table (fully visible; contents mostly outside this chunk)
- `section[0] /4`: `raw=0x400..0x19600`, `vaddr=0x5000`, `rawsz=0x19200`
- `section[1] .text`: `raw=0x19600..0xb5a00`, `vaddr=0x1f000`, `rawsz=0x9c400`
- `section[2] .reloc`: `raw=0xb5a00..0xb5c00`
- `section[3] /14`: `raw=0xb5c00..0xb5e00`
- `section[4] .data`: `raw=0xb5e00..0xe2000`
- `section[5] /26`: `raw=0xe2000..0xe6400`
- `section[6] .dynamic`: `raw=0xe6400..0xe6600`
- `section[7] .rela`: `raw=0xe6600..0x101800`
- `section[8] .dynsym`: `raw=0x101800..0x10f800`

## Chunk Coverage vs Sections
This chunk (`0x0..0x40000`) includes:
- `100%` of section `"/4"`
- `24.7%` of section `.text`
- `0%` of `.reloc`, `/14`, `.data`, `/26`, `.dynamic`, `.rela`, `.dynsym`

Implication: this chunk is header-heavy and early-code-heavy; most metadata/symbol/relocation/data material is deferred to later chunks.

## Visible APIs / Config / Data Markers

### APIs (indirect evidence only)
- No import table entries are visible in this chunk.
- Section naming strongly suggests GNU-EFI-style runtime/link metadata exists in later chunks: `.dynamic`, `.rela`, `.dynsym`.
- Because those sections are not present in this slice, concrete imported symbols/API names cannot be extracted from chunk `00001` alone.

### Config/data markers present
- DOS stub string: `"This program cannot be run in DOS mode."`
- Section-name strings visible in header area: `.text`, `.reloc`, `.data`, `.dynamic`, `.rela`, `.dynsym`, and long-name references (`/4`, `/14`, `/26`).
- No clearly readable SBAT/MOK/certificate subject strings are visible in this byte range.

## Control Flow Observations From Visible Code

### Entry point placement
- Entry point RVA `0x1f000` maps to raw file offset `0x19600`, which is inside this chunk.

### First instructions at entry (raw bytes decoded manually)
- Prologue-like setup appears immediately at entry:
  - `sub rsp, 0x8`
  - register save/restore around pointer setup
  - two `call` instructions to internal targets
  - epilogue `add rsp, 0x8; ret`
- Early `.text` content appears to perform dispatcher/initializer-style setup before transferring control to deeper routines.

### Limitations
- Full disassembly with local `objdump` fails on truncated file input (`unexpected EOF`), so only byte-level/manual control-flow inference is possible in this chunk.

## Dependencies Inferred
- Runtime format dependency: UEFI PE/COFF loader (x86_64 EFI application subsystem).
- Build/runtime metadata dependency (inferred by section layout): dynamic symbol/relocation handling artifacts (`.dynamic`, `.rela`, `.dynsym`) likely consumed by shim’s internal loader/runtime glue.
- Authenticode/security directory presence indicates external trust/signature verification context, but actual certificate blob lies outside this chunk.

## Risks / Security-Relevant Notes
- Signature/certificate content is not inspectable in this slice despite security directory pointer being visible; trust-chain conclusions cannot be made yet.
- Relocation and dynamic symbol records are absent from this range; incorrect assumptions about API surface or relocation safety would be premature.
- `TimeDateStamp=0` and stripped characteristics reduce provenance detail available from header-only analysis.

## Unresolved Cross-Chunk References
To resolve in later chunks (`00002`-`00005`):
- Security directory blob at file offset `0x12fb98` size `0x2148` (certificate/signature data).
- `.reloc` at `0xb5a00` (relocation entries).
- `/14` and `/26` long-name sections (true names require COFF string table/related metadata).
- `.data` for static config/constants and possible policy strings.
- `.dynamic`, `.rela`, `.dynsym` for callable symbol names, relocation graph, and dependency mapping.
- Remaining `.text` (~75.3%) for main control flow and code paths.

## Analyst Notes
- This report intentionally covers only byte range `0..262144` and avoids whole-file behavioral conclusions.
- No merged per-file report is produced, per worker contract.

### Chunk 2: `chunk-05a1e67bf543-00002-of-00005`

# Chunk Research Report

- Source: `sources/base-system/efivar/tests/shim-15-7.el7_2.x64.msft2011.efi`
- Chunk id: `chunk-05a1e67bf543-00002-of-00005`
- Byte range: `262144-524288` (`0x00040000-0x0007FFFF`)
- Chunk length: `262144` bytes (`256 KiB`)
- Analysis scope: this report only covers evidence visible in this byte range.

## Overview

This chunk is a **code-dominant executable region** with very low human-readable metadata. Evidence indicates densely packed x86_64 machine instructions (likely interior `.text` area of the EFI image), including many function prologues/epilogues, branches, and calls.

Key slice-level characteristics:
- Shannon entropy: `~5.531` bits/byte.
- NUL-byte ratio: `~14.08%`.
- Printable-byte ratio: `~32.08%` (mostly incidental opcode bytes, not meaningful text).
- No UTF-16LE strings of meaningful length detected.
- No PE/ELF/magic signatures (`MZ`, `PE\0\0`, `ELF`) visible inside this interior slice.

## Visible APIs / Interfaces / Data

No explicit exported symbol names or protocol strings are visible in this range. This chunk exposes behavior primarily through instruction patterns rather than textual interfaces.

Observed instruction-structure indicators (chunk-relative):
- `push rbp; mov rbp, rsp` (`55 48 89 e5`) prologue count: `1471`.
- Callee-save prologue (`41 57 41 56 41 55 41 54 53`) count: `2` at offsets:
  - `0x23FFA`
  - `0x26901`
- Alternate callee-save variant (`41 56 41 55 41 54 53`) visible at:
  - `0x292A4`
- Return opcodes:
  - `ret` (`C3`) count: `1546`
  - `ret imm16` (`C2`) count: `724`

Branch/call density by opcode byte occurrence:
- `call rel32` (`E8`): `8247`
- `jmp rel32` (`E9`): `1422`
- `jmp rel8` (`EB`): `1989`
- short conditional branches (`0x70-0x7F`): `10747`

Interpretation: this is a highly branched logic section with many small-to-medium routines and frequent helper invocation.

## Notable In-Chunk Data Patterns

## 1) Immediate constants embedded in code
A clear constant write pattern appears near `0x23FCA-0x23FEA`, including values:
- `0x01234567`
- `0x89ABCDEF`
- `0xFEDCBA98`
- `0x76543210`

This sequence is likely test-vector/state initialization code or deterministic sentinel setup used by a local routine. It is not enough alone to attribute a specific algorithm in this slice.

## 2) Function-like regions with stack frame setup
Hex contexts around `0x23FFA`, `0x26901`, and `0x292A4` show:
- Large stack allocations (`sub rsp, 0x68`, `sub rsp, 0x58`, `sub rsp, 0x20`).
- Multi-argument register preservation and stack-local manipulation.
- Heavy use of compare-and-branch patterns and helper calls.

This is consistent with nontrivial parsing/verification/control routines rather than trivial stubs.

## 3) Sparse accidental ASCII fragments only
Only a few short printable fragments were found (e.g., `AWAVAUATSH`, `X[A\A]A^A_]`), which map directly to prologue/epilogue opcode bytes and are not semantic strings.

## Control Flow (Inferred From This Chunk Only)

Given opcode statistics and sampled disassembly windows, the control profile appears to include:
- Many short basic blocks connected by conditional branches.
- Frequent internal helper calls (`E8` density).
- High routine count (numerous prologues/returns).
- Mixed leaf and non-leaf functions, including larger dispatcher-style routines (notably around `0x23FFA`, `0x26901`, `0x292A4`).

Because no symbol/debug strings are present in this range, routine purpose can only be inferred structurally, not named directly.

## Dependencies (Visible/Inferable)

Direct library names are not visible in this chunk. Dependence indicators are therefore structural only:
- x86_64 UEFI binary code generation conventions (System V-like register usage with compiler-generated prologues).
- Internal call graph likely targets routines defined in adjacent text chunks.
- Possible reliance on external UEFI/runtime/crypto helpers cannot be confirmed in this slice alone due absent strings/symbols/import context.

## Risks / Security-Relevant Notes

- This slice contains dense decision-heavy executable logic; vulnerabilities here would be in control-flow correctness, bounds handling, and state transitions.
- High branch and call density increases audit complexity and makes subtle logic bugs plausible.
- Absence of local diagnostics/log strings means runtime failure visibility may be limited unless logging is implemented in other chunks.
- The constant-initialization block near `0x23FCA` suggests algorithmic routines that may merit focused review in neighboring chunks where surrounding context is clearer.

## Unresolved Cross-Chunk References

This chunk cannot independently resolve:
- Top-level function identities and call graph roots.
- Section ownership (`.text`/`.pdata` boundaries) and unwind metadata association.
- Whether the large routines at `0x23FFA`, `0x26901`, `0x292A4` are security-critical verifiers, parsers, or utility paths.
- Target resolution for the numerous `call rel32` sites (callee bodies may lie outside this range).
- How this slice connects to string-rich secure-boot/MOK/netboot logic observed in later chunks.

## Evidence Summary

- Chunk-relative prologue samples: `0x23FFA`, `0x26901`, `0x292A4`.
- Opcode-frequency evidence supports branch-intensive code: `E8`, `E9`, `EB`, `0x70-0x7F`, `C3`, `C2` counts listed above.
- No meaningful plaintext API/configuration strings surfaced in this range.

## Analyst Notes

This byte range is best treated as a **core executable interior** requiring cross-chunk correlation for semantic naming. The report intentionally separates confirmed byte-level facts from inferred behavior and defers naming/ownership claims to adjacent chunks with symbols/diagnostics.

### Chunk 3: `chunk-05a1e67bf543-00003-of-00005`

# Chunk Research: `shim-15-7.el7_2.x64.msft2011.efi` (chunk-05a1e67bf543-00003-of-00005)

## Scope
- File: `sources/base-system/efivar/tests/shim-15-7.el7_2.x64.msft2011.efi`
- Byte range analyzed: `524288-786432` (`0x80000-0xBFFFF`)
- Chunk size: `262144` bytes
- Non-zero byte ratio in this chunk: `~83.70%` (`219419/262144`)
- Method: direct byte-slice extraction + ASCII/UTF-16LE string carving + offset mapping within the chunk.

## High-confidence characterization
This chunk is primarily executable code + read-only string/symbol data for **UEFI shim verification and boot handoff logic**, including:
- PE/COFF relocation and header validation.
- Authenticode/X.509 signature/hash verification.
- Secure Boot blacklist/whitelist checks (system/vendor/MOK databases).
- MOK state import/mirroring and EFI variable operations.
- Boot fallback path handling and second-stage loading.
- Netboot support (TFTP/HTTP, IPv4/IPv6, HTTP request/response).
- TPM measurement/logging hooks.
- Embedded OpenSSL 1.0.2k crypto/object tables.

## Visible APIs / callable surfaces (from symbol-like strings)
Observed function-name strings (chunk-relative offsets shown):
- `0x03853c` `relocate_coff`
- `0x03854a` `verify_x509`
- `0x038560` `check_db_cert_in_ram`
- `0x038580` `check_blacklist`
- `0x038590` `check_whitelist`
- `0x0385a0` `generate_hash`
- `0x0385b0` `verify_one_signature`
- `0x0385c5` `verify_buffer`
- `0x0385d3` `read_header`
- `0x0385df` `handle_image`
- `0x0385f0` `should_use_fallback`
- `0x038610` `generate_path_from_image_path`
- `0x03862e` `load_image`
- `0x038639` `start_image`
- `0x038645` `is_our_path`
- `0x038660` `set_second_stage`
- `0x039980` `check_mok_request`
- `0x039992` `get_max_var_sz`
- `0x0399a1` `mirror_one_esl`
- `0x0399b0` `mirror_mok_db`
- `0x0399c0` `mirror_one_mok_variable`
- `0x0399e0` `maybe_mirror_one_mok_variable`
- `0x039a00` `import_one_mok_state`
- `0x039a20` `import_mok_state`
- `0x039d80` `tpm_log_event_raw`
- `0x039d92` `tpm_log_pe`
- `0x03a5d6` `find_httpboot`
- `0x03a5e4` `get_nic_handle`
- `0x03a5fb` `print_ip6_addr`
- `0x03a612` `print_ip4_addr`
- `0x03a630` `send_http_request`
- `0x03a650` `receive_http_response`
- `0x03a666` `http_fetch`
- `0x03a680` `httpboot_fetch_buffer`

Interpretation: this is a major logic-bearing region, not just passive data.

## Visible configuration/data/constants
### Build/provenance markers
- `0x035c0a` `$Version: 15 $`
- `0x035c19` `$BuildMachine: Linux x86_64 x86_64 x86_64 GNU/Linux $`
- `0x035c4f` `$Commit: 51413d1deb0df0debdf1d208723131ff0e36d3a3 $`

### Secure Boot / MOK variable names
- `MokListX`, `MokList`, `MokNew`, `MokSB`, `MokPW`, `MokAuth`, `MokDel`, `MokDB`, `MokXNew`, `MokXDel`, `MokXAuth`
- `MokListXRT`, `MokSBState`, `MokSBStateRT`, `MokDBState`, `MokIgnoreDB`, `tMokListRT`, `TMokListX`, `cMokList`

### Boot target/path constants
- `\EFI\BOOT\BOOT...` path fragments
- `\EFI\BOOT\fbx64.efi`
- `\grubx64.efi`
- `.EFI`

### Netboot strings / HTTP headers
- `URLS MUST START WITH tftp://`
- `TFTP SERVER MUST BE ENCLOSED IN [..]`
- `TFTP URL includes malformed IPv6 address`
- `User-Agent`
- `UefiHttpBoot/1.0`
- `Content-Length` (plus typo in one diagnostic: `Content-Lenght`)

### Crypto/object metadata
- `modsign-eku`
- OID `1.3.6.1.4.1.2312.16.1.2`
- `SHA1 part of OpenSSL 1.0.2k  26 Jan 2017`
- `SHA-256 part of OpenSSL 1.0.2k  26 Jan 2017`
- Large tables of ASN.1/OID/cipher labels (RSA, SHA variants, AES/Camellia, X509v3 attributes, S/MIME identifiers, etc.).

## Inferred control flow (from diagnostics and symbol strings)
Likely flow represented in this chunk:
1. Image input/read path (`read_header`, `handle_image`) validates PE/COFF structure and section boundaries.
2. Relocation checks (`relocate_coff`) enforce relocation table consistency.
3. Hash generation + Authenticode verification (`generate_hash`, `verify_x509`, `verify_one_signature`, `verify_buffer`).
4. Policy decisions against blacklist/whitelist (`check_blacklist`, `check_whitelist`) across vendor/system/MOK DB/DBX.
5. On success, construct/fallback path and load next-stage image (`generate_path_from_image_path`, `should_use_fallback`, `load_image`, `start_image`, `set_second_stage`).
6. Optional network fetch path for TFTP/HTTP boot (`http_fetch`, `httpboot_fetch_buffer`, request/response helpers).
7. MOK request/state processing and EFI variable mirroring/import (`check_mok_request`, `import_mok_state`, `mirror_mok_db`).
8. TPM event logging (`tpm_log_pe`, `tpm_log_event_raw`) for measured boot.

Evidence from diagnostics includes explicit failure/success strings for each phase (header parsing, signature checks, relocation validity, variable operations, and netboot fetch).

## Dependencies visible in-chunk
- **UEFI runtime/boot services APIs** (inferred from status formatting `%r`, `SetVariable`, device path and file I/O diagnostics).
- **Secure Boot databases**: system DB/DBX, vendor DB/DBX, MOK lists.
- **OpenSSL 1.0.2k components**: SHA1/SHA256, BIO/memory, error/object tables.
- **TPM logging path** for measured boot artifacts.
- **Network stack/protocols**: TFTP, HTTP boot, IPv4/IPv6 configuration and events.

## Risks and security-relevant observations
- This range contains core trust-decision logic. Any parser/validation bug here directly affects Secure Boot chain integrity.
- Numerous defensive checks are present (overflow, malformed sections, invalid relocation/file alignment, signature/cert size bounds), which is good; residual risk is implementation correctness outside string evidence.
- Netboot path expands attack surface (URI parsing, HTTP/TFTP fetch, IP config); failures are handled by explicit error returns, but protocol robustness must be verified in code-level analysis.
- Presence of OpenSSL 1.0.2k-era identifiers indicates dependency lineage that may carry legacy cryptographic/parser behavior constraints.
- MOK variable mirroring/import logic manipulates EFI NVRAM state; incorrect attribute enforcement or bounds handling could persist unsafe trust state.

## Unresolved cross-chunk references
This chunk provides strong function/diagnostic evidence but not full call graph or full code bodies. Cross-chunk follow-up needed for:
- Exact implementations of the named functions (may begin/end outside this byte range).
- Entry-point dispatch and top-level boot path selection.
- Full structures for EFI variable auth/attribute checks.
- Actual cryptographic verification primitives and trust anchor loading.
- Confirmation of TPM measurement payload formats.
- Relationship between fallback loader (`fbx64.efi`) and normal second-stage path (`grubx64.efi`).

## Notes
- No PE/ELF header signatures (`MZ`, `PE\0\0`, `ELF`) appear within this slice itself, consistent with this being an interior region of the full EFI binary.
- Offsets in this report are **chunk-relative**; absolute file offsets are `0x80000 + offset`.

### Chunk 4: `chunk-05a1e67bf543-00004-of-00005`

# Chunk Research Report

- Source: `sources/base-system/efivar/tests/shim-15-7.el7_2.x64.msft2011.efi`
- Chunk id: `chunk-05a1e67bf543-00004-of-00005`
- Byte range: `786432-1048576` (`0x000C0000-0x000FFFFF`)
- Chunk length: `262144` bytes (`256 KiB`)
- Analysis scope: this report only covers evidence visible in this byte range.

## Overview

This chunk is a **data-heavy region** of a signed EFI binary, dominated by:
- OpenSSL object/algorithm name tables (OID short names, long names, and related labels).
- Embedded source file path strings and assertion/error strings that indicate linked OpenSSL components.
- Large relocation/pointer-like numeric tables near the latter half of the chunk.

No direct high-level application logic for shim entry sequencing is plainly visible in this slice, but this range materially documents cryptographic capability metadata and memory/object plumbing used by linked crypto/ASN.1/X.509 routines.

## Visible APIs / Interfaces / Data

## 1) Algorithm and OID naming tables

Early bytes contain dense null-terminated identifiers and display names commonly associated with OpenSSL object databases. Examples in-range:
- `camellia-192-ofb`, `CAMELLIA-256-OFB`, `camellia-256-ofb`
- `SEED-ECB`, `seed-cbc`, `seed-ofb`, `seed-cfb`
- `HMAC-MD5`, `HMAC-SHA1`, `hmacWithSHA256`, `hmacWithSHA512`
- `ecdsa-with-SHA224`, `ecdsa-with-SHA256`, `ecdsa-with-SHA384`, `ecdsa-with-SHA512`
- `AES-128-CTR`, `AES-192-CTR`, `AES-256-CTR`
- `AES-128-XTS`, `AES-256-XTS`
- `AES-128-CBC-HMAC-SHA1`, `AES-256-CBC-HMAC-SHA256`
- `RSASSA-PSS`, `RSAES-OAEP`, `MGF1`, `PSPECIFIED`
- Brainpool curve names (`brainpoolP160r1` ... `brainpoolP512t1`)
- Numerous GOST/CryptoPro/Cryptocom identifiers and parameter sets

X.509/PKIX extension labels are also present:
- `X509v3 Subject Directory Attributes`
- `X509v3 Issuing Distrubution Point` (sic in binary string)
- `X509v3 Certificate Issuer`
- `Any Extended Key Usage`
- `CT Precertificate SCTs`, `CT Precertificate Poison`, `CT Certificate SCTs`
- `jurisdictionLocalityName`, `jurisdictionCountryName`

Interpretation: this chunk includes static object metadata used by ASN.1/OID lookup and textual formatting, likely from OpenSSL object tables (`obj_dat`-style content).

## 2) MIME/content-type and cert-validation strings

In-range strings include:
- `application/x-pkcs7-signature`
- `application/pkcs7-signature`
- `application/x-pkcs7-mime`
- `application/pkcs7-mime`
- `application/ocsp-request`
- `unsupported certificate purpose`
- `application verification failure`
- `Unsupported extension feature`
- `name constraints minimum and maximum not supported`
- `unsupported name constraint type`
- `unsupported or invalid name constraint syntax`
- `unsupported or invalid name syntax`

These indicate support code paths for PKCS7/S/MIME content typing and X.509 verification diagnostics.

## 3) Embedded source path / assert literals (strong provenance clues)

This chunk contains plain strings naming OpenSSL source files and runtime assertions, e.g.:
- `crypto/objects/obj_dat.c`
- `crypto/objects/obj_lib.c`
- `crypto/evp/evp_pbe.c`
- `crypto/evp/p5_crpt.c`
- `crypto/evp/p5_crpt2.c`
- `crypto/asn1/a_object.c`
- `crypto/asn1/a_int.c`
- `crypto/asn1/x_x509.c`
- `crypto/asn1/tasn_new.c`
- `crypto/asn1/tasn_enc.c`

Representative in-range assertion strings:
- `EVP_CIPHER_key_length(cipher) <= (int)sizeof(md_tmp)`
- `EVP_CIPHER_iv_length(cipher) <= 16`
- `keylen <= sizeof key`
- `pp == NULL || *pp != NULL`
- `ctx->digest->md_size <= EVP_MAX_MD_SIZE`
- `ctx->cipher->block_size == 1 || ctx->cipher->block_size == 8 || ctx->cipher->block_size == 16`
- `EVP_CIPHER_CTX_iv_length(ctx) <= (int)sizeof(ctx->iv)`
- `ctx->buf_off + i < (int)sizeof(ctx->buf)`
- `ctx->length <= (int)sizeof(ctx->enc_data)`

Interpretation: binary was compiled with enough symbols/strings retained to expose defensive bounds checks and OpenSSL file provenance; this helps attribute dependencies and potential behavior classes even without disassembly.

## 4) Structured numeric tables and address-like arrays

A substantial later portion of the chunk contains repeating 8-byte stride patterns and low-entropy tabular data consistent with:
- relocation/indirection tables,
- function/data pointer arrays,
- index/dispatch metadata.

Entropy scan (4 KiB windows) inside this chunk:
- max around `7.53` bits/byte (compressed/opaque-like regions)
- min reaches `0.0` in at least one window (padding/zero regions)
- long tail of windows around `~2.3-2.5` bits/byte (highly structured tables)

This supports the conclusion that the back section is machine-structured metadata rather than high-level text logic.

## Control Flow (Inferred From This Chunk Only)

Direct control-flow instructions are not decoded here, but visible strings imply these functional flows are present in linked code reachable elsewhere in the binary:
- ASN.1 object parsing/serialization (`a_object`, `a_int`, `tasn_new`, `tasn_enc`).
- X.509 certificate object composition (`x_x509`) and extension handling.
- EVP password-based encryption/decryption helpers (`evp_pbe`, `p5_crpt`, `p5_crpt2`).
- Verification/error paths that reject unsupported certificate features and malformed name constraints.

Important: these are dependency-informed flow hints, not a claim that this byte range alone contains executable basic blocks for each routine.

## Dependencies

Observed dependency signals in this chunk:
- **OpenSSL crypto core** (objects/OIDs, ASN.1, EVP, X.509 verification surfaces).
- PKCS7/S/MIME content handling labels.
- Support for multiple cipher/hash families (AES, Camellia, SEED, RC4-HMAC-MD5, GOST variants, Whirlpool, etc.).

Given this is a shim test artifact (`*.msft2011.efi`), these dependencies likely underpin signature/certificate parsing and policy checks needed for secure boot trust decisions, with actual policy orchestration outside this chunk.

## Risks / Security-Relevant Notes

From in-range evidence:
- Large cryptographic surface area is present (many algorithms/OIDs), increasing parser/compatibility complexity.
- Strings explicitly noting unsupported certificate/constraint features suggest intentional fail-closed checks, but also indicate potential edge-case rejection behavior that can affect interoperability.
- Presence of many legacy algorithm identifiers (e.g., MD5/HMAC-MD5, RC4-HMAC-MD5, older GOST sets) does not prove active acceptance in trust policy; could be dormant or generic library capability.
- Structured pointer/relocation-like tables in this chunk are sensitive to memory corruption classes if upstream bounds checks fail elsewhere.

## Unresolved Cross-Chunk References

Items requiring neighboring chunk context to resolve confidently:
- Actual use sites of the visible OpenSSL routines (call graph and entrypoints not reconstructable from this chunk alone).
- Whether legacy algorithms are enabled for verification decisions vs merely present in global tables.
- Exact section mapping (`.rdata`/`.pdata`/reloc/etc.) needs PE/COFF header context likely in other chunks.
- Relationship of these tables to shim-specific secure boot logic (MOK/DB/DBX handling) is not visible here.

## Evidence Highlights (Offsets in full file)

- OID/algorithm name table starts visible near `0x000C0002`.
- Assertion and crypto path strings cluster around `0x000C40A0` onward.
- Certificate verification diagnostic strings visible around `0x000C8AB8` to `0x000C8E50`.
- FAQ/support URL string observed near `0x000CA187`.
- Extensive pointer-like/tabular region dominates later chunk (roughly upper half of this byte range).

## Analyst Notes

- This chunk is primarily **supporting crypto metadata and structural tables**, not human-readable business logic.
- Findings are intentionally bounded to the provided byte range and should be merged with adjacent chunk reports for full-file behavioral conclusions.

### Chunk 5: `chunk-05a1e67bf543-00005-of-00005`

# Chunk Research: `sources/base-system/efivar/tests/shim-15-7.el7_2.x64.msft2011.efi` (chunk-05a1e67bf543-00005-of-00005)

## Scope
- File: `sources/base-system/efivar/tests/shim-15-7.el7_2.x64.msft2011.efi`
- Byte range analyzed: `1048576-1252576`
- Chunk size: `204000` bytes
- Analysis method: byte-slice extraction, ASCII string scanning with offsets, localized hex inspection, coarse entropy stats.

## High-level characterization of this chunk
- This final chunk contains mostly data sections, not obvious linear executable instructions.
- The beginning of the chunk (`rel 0x00000` onward) looks like a table of fixed-width little-endian values and pointers/offsets.
- The middle and late portion includes dense symbol/name strings consistent with:
  - OpenSSL/X509/ASN.1/PKCS7/PKCS12 exported or referenced symbol names.
  - UEFI protocol/GUID symbol names.
  - Shim/MOK/secure-boot related identifiers.
- The tail includes certificate and timestamp-chain textual artifacts associated with Microsoft UEFI trust material.

## Visible APIs / identifiers / data

### 1) Table-like structure at chunk start
- First bytes contain repeated 8-byte aligned values, e.g. sequences resembling:
  - `08 00 00 00 00 00 00 00`
  - followed by values like `b9 05 0d 00 00 00 00 00`, `10 5e 0e 00 ...`
- This pattern suggests a relocation-like table, dispatch table, or structured metadata entries (size + pointer/offset pairs).
- No direct symbolic labels are present in this subregion, so semantic meaning is unresolved inside this chunk alone.

### 2) Crypto / ASN.1 / X509 / PKCS symbol families
Representative strings found in this byte range include:
- Hash/RSA families:
  - `SHA1`, `SHA224`, `SHA256`, `SHA384`, `SHA512`, `SHA1_version`, `SHA256_version`, `SHA512_version`
  - `RSA_new`, `RSA_free`, `RSA_sign`, `RSA_size`, `RSA_set_method`, `RSA_get_method`, `RSA_version`
- X509 families:
  - `X509_new`, `X509_dup`, `X509_free`, `i2d_X509`, `d2i_X509...`
  - `X509_STORE_CTX_*`, `X509_VERIFY_PARAM_*`, `X509_policy_*`, `X509V3_*`
- ASN.1 families:
  - `ASN1_*` extensive coverage (`ASN1_OBJECT_it`, `ASN1_INTEGER_it`, `ASN1_TIME_it`, `ASN1_item_dup`, etc.)
- PKCS families:
  - `PKCS7_*` (`PKCS7_SIGNER_INFO_it`, `PKCS7_ENCRYPT_it`, `PKCS7_GUID`, etc.)
  - `PKCS12_*` (`PKCS12_it`, `PKCS12_AUTHSAFES_it`, `d2i_PKCS12`, etc.)

Interpretation:
- This chunk carries significant crypto/parsing capability metadata and likely static symbol/string tables tied to embedded OpenSSL-style code usage in shim.
- Presence of both encode/decode (`i2d_`, `d2i_`) and policy/verification symbols points to certificate parsing and chain evaluation support.

### 3) UEFI protocol and secure-boot related identifiers
Representative UEFI/security strings observed:
- Protocol/GUID symbols:
  - `SECURITY_PROTOCOL_GUID`
  - `SECURITY2_PROTOCOL_GUID`
  - `SHIM_LOCK_GUID`
  - `EFI_SECURE_BOOT_DB_GUID`
  - `EFI_CERT_TYPE_X509_GUID`
  - `EFI_CERT_TYPE_PKCS7_GUID`
  - `EFI_CERT_TYPE_RSA2048_SHA256_GUID`
  - `EFI_CERT_SHA1_GUID`, `EFI_CERT_SHA224_GUID`, `EFI_CERT_SHA256_GUID`, `EFI_CERT_SHA384_GUID`, `EFI_CERT_SHA512_GUID`, `EFI_CERT_RSA2048_GUID`
  - `EFI_HTTP_PROTOCOL_GUID`, `EFI_HTTP_BINDING_GUID`
  - `EFI_SIMPLE_FILE_SYSTEM_GUID`, `EFI_FILE_INFO_GUID`, `EFI_FILE_SYSTEM_INFO_GUID`
  - `EFI_IP6_CONFIG_GUID`, `EFI_IP4_CONFIG2_GUID`
- Shim/MOK specific:
  - `MOK_VARIABLE_STORE`
  - `mok_state_variables`
  - `ignore_db`

Interpretation:
- This section likely contributes to shim’s secure boot verification path and MokManager interaction by naming GUID-backed services/variables and supported certificate formats.

### 4) Certificate chain and timestamp artifacts (textual)
Found near the end of chunk, with date-like and CA strings:
- Subject/issuer location/org tokens:
  - `Washington`, `Redmond`, `Microsoft Corporation`
- UEFI CA and publisher references:
  - `Microsoft Corporation UEFI CA 2011`
  - `Microsoft Windows UEFI Driver Publisher`
  - `Microsoft Corporation Third Party Marketplace Root`
- Timestamp chain references:
  - `Microsoft Time-Stamp Service`
  - `Microsoft Time-Stamp PCA 2010`
  - `Microsoft Root Certificate Authority 2010`
  - `Thales TSS ESN:4D2F-E3DD-BEEF`
- Embedded CRL/cert/CPS URLs:
  - `http://www.microsoft.com/pkiops/crl/MicCorUEFCA2011_2011-06-27.crl`
  - `http://www.microsoft.com/pkiops/certs/MicCorUEFCA2011_2011-06-27.crt`
  - `http://crl.microsoft.com/pki/crl/products/MicCorThiParMarRoo_2010-10-05.crl`
  - `http://www.microsoft.com/pki/certs/MicCorThiParMarRoo_2010-10-05.crt`
  - `http://crl.microsoft.com/pki/crl/products/MicTimStaPCA_2010-07-01.crl`
  - `http://www.microsoft.com/pki/certs/MicTimStaPCA_2010-07-01.crt`
  - `http://crl.microsoft.com/pki/crl/products/MicRooCerAut_2010-06-23.crl`
  - `http://www.microsoft.com/pki/certs/MicRooCerAut_2010-06-23.crt`
  - `http://www.microsoft.com/PKI/docs/CPS/default.htm`

Interpretation:
- This chunk includes embedded cert/signature-related blobs and/or signed Authenticode-style metadata strings used for trust validation in Microsoft-signed UEFI binaries.

## Inferred control flow (chunk-local)
- No direct disassemblable control-flow graph was reconstructed in this chunk-only pass.
- Based on symbol corpus, likely runtime control paths that *reference data in this chunk* include:
  - Secure boot verification path selecting certificate format handlers (X509/PKCS7).
  - Parsing DER/ASN.1 structures for signer and cert chain checks.
  - Access to MOK state variables and possible policy gating (`ignore_db`, `MOK_VARIABLE_STORE`).
  - Possibly protocol dispatch via GUID lookups for security and filesystem/network-related operations.
- Exact call ordering or branching conditions remain unresolved without adjacent code chunks and/or full binary disassembly.

## Dependencies visible from this chunk
- Crypto stack dependency signatures strongly match OpenSSL-like internals and wrappers.
- UEFI firmware service model dependency via protocol GUID symbols.
- Microsoft PKI trust anchors / CRL endpoints are embedded as data dependencies for certificate chain semantics (even if no live network use at runtime in UEFI context).

## Risk notes (from this chunk only)
- Trust-anchor rigidity risk:
  - Embedded certificate chain material can age and require updates; stale trust paths can break boot flows when revocation/policy evolves.
- Attack surface concentration:
  - Large ASN.1/X509/PKCS parsing surface implies memory-safety and parsing-hardening importance.
- Policy bypass sensitivity:
  - Presence of `ignore_db`/MOK-related state identifiers indicates security-critical policy toggles; misuse or weak validation elsewhere could impact secure boot guarantees.
- Diagnostics/forensics risk:
  - Because this chunk is data-heavy and symbol-dense, reverse mapping to actual code paths needs cross-chunk correlation; isolated interpretation can over-approximate capabilities.

## Unresolved cross-chunk references
These require earlier chunks or full-binary analysis to resolve:
- The exact owner/structure type of the pointer-like table at the start of this chunk.
- Which concrete shim functions consume `MOK_VARIABLE_STORE`, `mok_state_variables`, and `ignore_db` in execution.
- Binding from listed GUID symbols to actual protocol open/use sequences.
- Whether the certificate/timestamp blobs here are in:
  - PE certificate table,
  - embedded resource-like sections,
  - or static data compiled for verification logic.
- Final verification logic path (success/failure decision) and how these data artifacts influence it.

## Byte-range evidence summary
- Entropy estimate over this range: `4.838` bits/byte.
- Zero-byte count: `86785` / `204000` (~42.5%), supporting presence of structured/bss-like or padded data regions alongside ASCII-rich blocks.
- Last bytes of the chunk look high-entropy compared with the start, consistent with encoded/signature blobs.

## Worker constraints compliance
- Only the required source file and required byte range were analyzed.
- No web/network research was performed.
- Only chunk report output file under `Docs/researches/chunks/...` was created/modified.
- No merged per-file report was produced.
