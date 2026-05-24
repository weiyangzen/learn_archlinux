# Research: sources/base-system/efivar/tests/shim-13-0.2.fedora.x64.nosigs.efi

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/efivar/tests/shim-13-0.2.fedora.x64.nosigs.efi`
Chunk count: 5

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/efivar/tests/shim-13-0.2.fedora.x64.nosigs.efi/chunk-5d4636027c01-00001-of-00005_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/efivar/tests/shim-13-0.2.fedora.x64.nosigs.efi/chunk-5d4636027c01-00002-of-00005_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/efivar/tests/shim-13-0.2.fedora.x64.nosigs.efi/chunk-5d4636027c01-00003-of-00005_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/efivar/tests/shim-13-0.2.fedora.x64.nosigs.efi/chunk-5d4636027c01-00004-of-00005_research.md` |
| 5 | 1048576-1298618 | `Docs/researches/chunks/sources/base-system/efivar/tests/shim-13-0.2.fedora.x64.nosigs.efi/chunk-5d4636027c01-00005-of-00005_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-5d4636027c01-00001-of-00005`

# Chunk Research Report

- Worker slot: 4
- Chunk id: `chunk-5d4636027c01-00001-of-00005`
- Source: `sources/base-system/efivar/tests/shim-13-0.2.fedora.x64.nosigs.efi`
- Byte range analyzed: `0-262144` (inclusive start, exclusive end)
- Analysis scope: only bytes inside this chunk

## 1. File/Container Identification (Visible in this chunk)

The chunk starts with a valid DOS + PE signature:

- DOS magic: `MZ`
- `e_lfanew`: `0x80`
- PE signature at `0x80`: `PE\0\0`

`file(1)` on the artifact reports:

- `PE32+ executable (EFI application) x86-64 (stripped to external PDB), for MS Windows`

This is consistent with an x86_64 UEFI application binary (EFI subsystem).

## 2. PE/COFF Header Data (From chunk-resident header bytes)

Parsed header values:

- Machine: `0x8664` (x86_64)
- Number of sections: `9`
- TimeDateStamp: `0`
- SizeOfOptionalHeader: `240`
- Characteristics: `0x0206`
- Optional header magic: `0x20b` (PE32+)
- Linker version: `2.29`
- AddressOfEntryPoint (RVA): `0x24000`
- ImageBase: `0x0`
- SectionAlignment: `0x1000`
- FileAlignment: `0x200`
- SizeOfImage: `0x122000`
- SizeOfHeaders: `0x400`
- Subsystem: `0x000a` (EFI application)
- DLL characteristics: `0x0`
- Stack reserve/commit: `0x0 / 0x0`
- Heap reserve/commit: `0x0 / 0x0`
- NumberOfRvaAndSizes: `16`

### Data Directories visible in this chunk

Only relocation directory is non-zero:

- Base Relocation Table (index 5): RVA `0xC2000`, size `0xA`

All other standard directories in the table are `0` within this header (including import/export/resource/debug entries in PE data directory terms).

## 3. Section Table (Visible in this chunk)

Section headers are fully present in this chunk.

1. `/4`:
- RVA `0x5000`, virtual size `0x1EAA8`, raw ptr `0x400`, raw size `0x1EC00`, flags `0x40400040`

2. `.text`:
- RVA `0x24000`, virtual size `0x9D7D7`, raw ptr `0x1F000`, raw size `0x9D800`, flags `0x60500020`

3. `.reloc`:
- RVA `0xC2000`, virtual size `0xA`, raw ptr `0xBC800`, raw size `0x200`, flags `0x42100040`

4. `/14`:
- RVA `0xC4000`, virtual size `0xE1`, raw ptr `0xBCA00`, raw size `0x200`, flags `0xC0600040`

5. `.data`:
- RVA `0xC5000`, virtual size `0x2C1B8`, raw ptr `0xBCC00`, raw size `0x2C200`, flags `0xC0600040`

6. `/26`:
- RVA `0xF2000`, virtual size `0x4AC`, raw ptr `0xE8E00`, raw size `0x600`, flags `0x40100040`

7. `.dynamic`:
- RVA `0xF3000`, virtual size `0xF0`, raw ptr `0xE9400`, raw size `0x200`, flags `0xC0400040`

8. `.rela`:
- RVA `0xF4000`, virtual size `0x1C548`, raw ptr `0xE9600`, raw size `0x1C600`, flags `0x40400040`

9. `.dynsym`:
- RVA `0x111000`, virtual size `0x10278`, raw ptr `0x105C00`, raw size `0x10400`, flags `0x40400040`

Notes:

- Names like `/4`, `/14`, `/26` indicate string-table-based long section names (COFF convention).
- COFF pointer to symbol table is `0x116000` with `4538` symbols, but that offset is outside this chunk.

## 4. Chunk Coverage Mapping

Given this chunk ends at file offset `0x40000`:

- PE headers and section headers are fully included.
- `/4` raw data (`0x400..0x1EFFF`) is fully included in this chunk.
- `.text` begins at `0x1F000`; this chunk includes only its initial part (`0x1F000..0x3FFFF`), i.e. first `0x21000` bytes of `.text`.
- `.reloc`, `.data`, `.dynamic`, `.rela`, `.dynsym` raw data all start well beyond this chunk and are not directly visible here.

## 5. Visible APIs / Symbols / Config-like Data

### 5.1 Directly visible string artifacts

Readable ASCII strings are sparse in this chunk. Observed meaningful text:

- DOS stub string: `This program cannot be run in DOS mode.`
- Section-name fragments: `@@.text`, `.reloc`, `.data`, `.dynamic`, `.rela`, `.dynsym`, etc.

No clear high-level API names (for example UEFI protocol function names) are visible as plain ASCII/UTF-16 text in this range.

### 5.2 Binary format indicators suggesting dependencies

From section naming/layout alone, the binary appears to carry GNU-efi/ELF-style metadata translated into PE image form:

- Presence of `.dynamic`, `.rela`, `.dynsym`
- Slash-style long section names (`/4`, `/14`, `/26`)
- Linker version `2.29` in optional header

These point to toolchain/runtime dependency patterns, even though function-level imports are not visible as PE import table entries here.

## 6. Control-Flow Evidence in this Chunk

Entry point RVA `0x24000` maps to file offset `0x1F000`, which is inside this chunk.

First bytes at entrypoint:

- `48 83 ec 08` (`sub rsp, 8`)
- `51 52` (`push rcx; push rdx`)
- `48 8d 3d ...` / `48 8d 35 ...` (RIP-relative address setup)
- `e8 13 d1 09 00` (near call to RVA outside this chunk-resident `.text` window)
- register restores and another near call (`e8 ce 60 00 00`)
- function epilogue (`add rsp, 8; ret`)

This strongly indicates a small bootstrap/dispatcher stub that:

- sets up arguments/state,
- invokes at least one helper routine (likely elsewhere in image),
- then returns.

Additional function-prologue-like patterns appear immediately after (e.g., `55 48 89 e5 ...`), consistent with normal compiled x86_64 code flow.

## 7. Dependencies (What can be stated from this chunk only)

- Runtime environment dependency: UEFI firmware (`Subsystem = EFI application`).
- Architecture dependency: x86_64.
- Relocation support exists (non-zero relocation directory), though relocation block content is not inside this chunk.
- Toolchain-style dependency signals: ELF-like metadata sections (`.dynamic`, `.rela`, `.dynsym`) suggest build/runtime conventions associated with GNU-efi-style pipelines.

## 8. Risks / Security-Relevant Observations

Within this chunk alone:

- No embedded signatures/cert blobs are directly visible in this range.
- TimeDateStamp is `0`, which may be intentional/reproducible-build behavior; it weakens provenance heuristics if used naively.
- Very small relocation directory size (`0xA`) is atypical for large images; interpretation requires later chunks where relocation raw data actually resides.
- External-symbol reliance: section-name indirections (`/4`, `/14`, `/26`) and COFF string/symbol tables are outside this chunk for full decoding.

Because only the first chunk is analyzed, this is not enough to assess trust-chain behavior, verification logic, or policy enforcement paths.

## 9. Unresolved Cross-Chunk References

Items requiring later chunks to resolve:

1. Actual long section names for `/4`, `/14`, `/26`:
- Require COFF string table/symbol data at/after file offset `0x116000`.

2. Full entrypoint call targets and semantic function identification:
- Current chunk only has initial `.text` region; call destinations may lie outside visible window or require broader CFG recovery.

3. Relocation table contents:
- Directory points to raw offset `0xBC800` (outside this chunk).

4. `.data`, `.dynamic`, `.rela`, `.dynsym` payloads:
- All outside chunk; required for richer dependency/API symbol reconstruction.

5. Any embedded certs, SBAT strings, vendor/security policy strings:
- Not present in readable form in this chunk; likely in later offsets if present at all.

## 10. Constraints Compliance

- No web/network research performed.
- Only byte range `0-262144` of the target file was analyzed.
- No files were modified outside the required chunk report output path.
- No per-file merged report was created.

### Chunk 2: `chunk-5d4636027c01-00002-of-00005`

# Chunk Research Report

- Worker slot: 24
- Chunk id: `chunk-5d4636027c01-00002-of-00005`
- Source path: `sources/base-system/efivar/tests/shim-13-0.2.fedora.x64.nosigs.efi`
- Byte range: `262144-524288` (length `262144` bytes)
- Chunk type (observed): compiled machine code and constant data from an x86-64 UEFI binary region

## Scope And Method

This report is strictly limited to byte offsets `262144..524287` of the source file. The chunk was inspected as raw bytes (no whole-file PE/COFF parsing), with string extraction and opcode-pattern sampling.

## Visible APIs / Config / Data

Within this chunk, no high-level symbol names are visible (stripped binary). No readable configuration keys, GUID text literals, EFI variable names, SBAT strings, certificate labels, or policy text were found in this range.

Observed low-level data characteristics:

- Entropy is moderate (`~5.53` bits/byte), consistent with executable `.text`-heavy content rather than compressed/encrypted payload.
- No long all-zero padding regions detected in this range.
- No UTF-16LE readable strings extracted (len >= 4 chars).
- ASCII extraction yields mostly accidental short fragments from instruction bytes (e.g., `"ATSH"`, `"AVAUATSH"`, `"[A\\]"`, `"VUUU"`) rather than semantic text.
- No GUID-like textual patterns (`xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx`) were found.
- No direct textual hits for `EFI`, `shim`, `grub`, `fedora`, `Mok`, `SBAT`, `db`, `dbx`, `PK`, `KEK`, etc., in this byte window.

## Control-Flow And Code Structure (Observed)

This chunk appears to be dense function body code for x86-64:

- Frequent classic function prologue pattern `55 48 89 e5` (`1696` occurrences in raw scan).
- Frequent stack frame setup via `48 83 ec xx` and some `48 81 ec imm32`.
- Frequent returns (`ret`-like byte count `2606`; `leave; ret` pattern `1552`).
- High relative-call byte frequency (`0xE8` count `7717`) and branch frequency (`0xE9` count `1308`), indicating many internal calls and jump-heavy logic.
- Significant RIP-relative LEA usage:
  - `48 8d 35`: `633`
  - `48 8d 05`: `315`
  - `48 8d 15`: `222`
  - `48 8d 0d`: `143`
  - `48 8d 3d`: `66`
- Indirect control-flow hints:
  - `jmp [rip+disp32]`-like pattern count: `21`
  - `call rax`-like pattern count: `132`
  - `jmp rax`-like pattern count: `23`

Interpretation (chunk-local only): this region likely contains many helper routines plus dispatch/callback-style call sites and relocation-friendly data address calculations (RIP-relative), as expected in PE/COFF x86-64 firmware executables.

## Dependencies (Inferred From Byte Patterns)

Direct dependency identities are not recoverable from this isolated chunk because symbol and import metadata are outside this byte window. However, pattern evidence suggests:

- Heavy intra-module function dependency (high call density).
- Possible indirect call/jump dependency on function pointers or jump tables.
- RIP-relative addressing dependency on nearby rodata/tables (inside this or adjacent chunks).

No explicit external DLL/protocol names can be asserted from this chunk alone.

## Risks / Security-Relevant Notes

Given this is security-sensitive bootloader code, chunk-local risks include:

- High branch and helper density increases audit complexity; subtle state/validation bugs may hide in short routines.
- Indirect call/jump usage suggests control-flow indirection that is harder to reason about statically in isolation.
- Absence of readable policy strings/signature metadata in this window means trust-policy behavior likely lives elsewhere; mis-attribution risk is high if analyzed without neighboring chunks.

No direct vulnerable pattern can be concluded from bytes alone in this segment.

## Unresolved Cross-Chunk References

This chunk has multiple unresolved dependencies that require adjacent chunks / whole-file context:

- Function entry ownership and exact boundaries are ambiguous when disassembling raw mid-file bytes.
- Call targets (`E8 rel32`) cannot be meaningfully named without base address + symbol/import context.
- Potential jump tables / dispatch tables referenced by RIP-relative LEA are unresolved without surrounding data regions.
- EFI protocol interactions, variable operations, signature verification logic, and error reporting strings were not visible here; likely located in other chunks.
- Any PE section header mapping for this offset range (e.g., whether pure `.text` vs mixed `.text/.rdata`) remains unresolved in this chunk-only pass.

## Practical Chunk Summary

Byte range `262144-524288` is a code-dense, mostly non-textual x86-64 region of the shim EFI binary. It provides strong evidence of many small functions, heavy internal call graph activity, and RIP-relative data access, but exposes almost no high-level semantic identifiers by itself. Definitive API names, protocol usage, and signature-policy semantics require correlation with other chunks.

### Chunk 3: `chunk-5d4636027c01-00003-of-00005`

# Chunk Research Report

- Worker slot: 36
- Chunk id: `chunk-5d4636027c01-00003-of-00005`
- Source: `sources/base-system/efivar/tests/shim-13-0.2.fedora.x64.nosigs.efi`
- Byte range analyzed: `524288-786432` (length `262144` bytes)
- Method: byte-sliced inspection only (ASCII and UTF-16LE string extraction with in-range offsets)

## 1) High-level characterization of this chunk

This range contains:

- A large x86_64 machine-code region (many function prologue/epilogue signatures like `AWAVAUATI`, `[]A\\A]A^A_`, stack-slot patterns `D$`, `T$`, etc.).
- A dense UTF-16LE read-only string table toward the end of the chunk (most semantically useful findings).
- Build metadata and identity strings for shim 13.

Observed density metrics for this chunk:

- `zero_bytes`: 41,124
- `nonzero_bytes`: 221,020

This is consistent with executable text + rodata and not with plain text/config sources.

## 2) Visible APIs, protocols, and interfaces

The following externally meaningful interfaces are visible in this chunk (string evidence with chunk-relative offsets):

### UEFI / Secure Boot / MOK interfaces

- `MokList` (`253974`, `253982`)
- `MokListX` (`253982`)
- `MokSBState` (`254014`)
- `MokListRT` (`254112`)
- `MokListXRT` (`254194`)
- `MokSBStateRT` (`254264`)
- `MokNew`, `MokSB`, `MokPW`, `MokAuth`, `MokDel`, `MokDB`, `MokXNew`, `MokXDel`, `MokXAuth` (`254350` onward)
- OID-like identifier: `1.3.6.1.4.1.2312.16.1.2` (`249208`)

Interpretation: this chunk contains runtime paths that read/write MOK variables and enforce policy transitions (including compromised-state remediation strings).

### Boot target and path handling interfaces

- `\\EFI\\BOOT\\BOOT` / variants (`252586` onward)
- `\\EFI\\BOOT\\fbx64.efi` (`252872`)
- `\\fbx64.efi` (`253876`)
- `\\mmx64.efi` (`253898`)
- `\\grubx64.efi` (`254974`, `255952`, `258066`)
- `.EFI` (`252706`)

Interpretation: fallback boot path resolution and chained loader execution are present in this chunk.

### Netboot / HTTP / TFTP interfaces

- URL prefixes: `tftp://` (`255965`), `http://` (`256976`), `https://` (`256984`)
- HTTP headers/tokens: `Host` (`257000`), `Accept` (`257005`), `User-Agent` (`257016`), `UefiHttpBoot/1.0` (`257027`), `Content-Length` (`257564`)
- Error messages around HTTP event/request/response orchestration and buffer management (`257048` onward)

Interpretation: this chunk includes network boot fetch logic and error handling for both TFTP and HTTP boot.

### Cryptographic / certificate verification surface

- `RSA-SHA1`, `RSA-SHA1-2` (`258286`, `258295`)
- `Not a DER encoding x.509 Certificate` (`249230`)
- Certificate-table diagnostics and image-verification diagnostics (`250552` onward)
- Structured error formatter: `error:%08lX:%s:%s:%s` (`258383`)

Interpretation: parsing and verification of signatures/certificates and secure-boot trust decisions are exercised in this chunk.

## 3) Visible configuration/data constants

### Build and provenance metadata

- `UEFI SHIM` (`248320`)
- `$Version: 13 $` (`248330`)
- `$BuildMachine: Linux buildvm-27.phx2.fedoraproject.org ... Fri Aug 25 13:09:43 UTC 2017 ... $` (`248345`)
- `$Commit: 45982935f902bf92b94f7e17e5c01b1c747c2ef8 $` (`248492`)

### PE/COFF-related constant

- `.reloc` (`251948`)

### Debug/diagnostic controls

- `SHIM_DEBUG` (`255208`)
- GDB helper string for `add-symbol-file ... shimx64.efi.debug ...` (`255232`)
- `Pausing for debugger attachment.` (`255464`)
- EFI variable hint: `SHIM_DEBUG-%g` (`255536`)

Interpretation: debug-gating and symbol assist logic is present in this byte range.

## 4) Inferred control flow within this range

Direct disassembly was not performed (chunk-only byte-slice analysis), but the UTF-16LE diagnostics strongly indicate the following control-flow branches are implemented in this chunk:

1. PE image parsing and bounds checking
- Messages: malformed headers/sections, alignment errors, relocation problems, entry-point validity checks.
- Suggests an early validation pipeline with many fail-fast exits.

2. Secure-boot trust evaluation
- Messages: `Verification failed`, `Verification succeeded`, `Binary is blacklisted`, `Invalid signature`, and certificate consistency checks.
- Suggests branch paths for trusted/untrusted/blacklisted outcomes.

3. MOK state enforcement and remediation
- Messages: `MokList is compromised!`, `Erase all keys in MokList!`, clear/set failures for `MokSBState`/`MokDBState`.
- Suggests stateful policy repair/cleanup paths in compromised scenarios.

4. Loader fallback and chainloading
- Messages around opening filesystem, generating/opening paths, loading image `%s`, `start_image()` return checks.
- Suggests iterative candidate path resolution and fallback (`BOOT*.EFI`, `fbx64.efi`, `mmx64.efi`, `grubx64.efi`).

5. Netboot fetch path
- TFTP URL syntax enforcement, IPv6 validation, HTTP request/response event lifecycle, response status and length parsing.
- Suggests asynchronous/event-driven fetch path with retries or next-URI progression (`Next URI: %a, %r`).

## 5) Dependencies inferred from this chunk

Probable dependency surfaces (inferred from string tokens only):

- UEFI Boot Services / Runtime Services APIs for variable access and event handling.
- EFI protocol interactions for file I/O and device paths.
- HTTP Boot / network stack protocols.
- PE/COFF parser/loader logic and relocation handler.
- Cryptographic/hash/X.509 parsing routines.
- Optional TPM measurement hooks (`unable to measure state into TPM`, `tcg2 final events table`).

## 6) Risks visible in this chunk

1. Legacy crypto indicator
- Presence of `RSA-SHA1` suggests compatibility with weaker historical algorithms may still exist; policy handling across stronger hash/cert options must be validated in other chunks.

2. High-complexity parser attack surface
- Extensive malformed-image/certificate diagnostics imply complex parser code paths; historically a common bug class for OOB/overflow logic.

3. Network boot input handling risk
- Numerous URL/HTTP parsing branches and dynamic buffer operations (`Content-Length`, RX buffer allocation) indicate memory-safety and parser-hardening criticality.

4. State-repair fragility in compromised mode
- Multiple “failed to erase/set MOK variable” messages imply security posture can depend on robust NVRAM variable operations; partial failures may produce ambiguous trust states.

5. Operational denial behavior
- Strings such as `shim cannot continue, sorry.` and `System is compromised.  halting.` show explicit hard-stop branches; availability impact depends on false-positive rates in preceding validation.

## 7) Unresolved cross-chunk references

Because this is chunk `00003-of-00005`, several items require neighboring chunk context:

- Exact function boundaries and call graph for verification, MOK synchronization, and netboot routines (code starts/ends likely cross chunk edges).
- Full data structures for PE section parsing and certificate table traversal.
- Policy defaults determining when insecure mode is entered vs halt behavior.
- Actual cryptographic backend implementation and algorithm-selection logic.
- Complete debug mode gate conditions around `SHIM_DEBUG` behavior.

## 8) Notable absolute offsets (for cross-worker correlation)

(Absolute = source-file offset)

- `UEFI SHIM` at `772608`
- `$Version: 13 $` at `772618`
- `$Commit: 45982935f902bf92b94f7e17e5c01b1c747c2ef8 $` at `772780`
- OID `1.3.6.1.4.1.2312.16.1.2` at `773496`
- `.reloc` at `776236`
- `MokList` at `778262`
- `MokSBState` at `778302`
- `\\grubx64.efi` at `780240`
- `tftp://` at `780253`
- `http://` at `781264`
- `https://` at `781272`
- `UefiHttpBoot/1.0` at `781315`
- `Content-Length` at `781852`
- `RSA-SHA1` at `782574`
- `error:%08lX:%s:%s:%s` at `782671`

### Chunk 4: `chunk-5d4636027c01-00004-of-00005`

# Chunk Research: `sources/base-system/efivar/tests/shim-13-0.2.fedora.x64.nosigs.efi` (`chunk-5d4636027c01-00004-of-00005`)

## Scope
- Analyzed byte range: `786432-1048576` only.
- Chunk size: `262144` bytes.
- Full file size observed locally: `1298618` bytes.
- Chunk SHA-256: `635da66ef64e2bb9d8fa39c751616645c767579abfe3fb7a1bfb2395aad4291a`.
- Full file SHA-256 (context only): `9f42e515a2deec14f1ebc8c7619335859785a3510082997afb261fdbacf5348d`.
- This report is intentionally constrained to what is visible in this chunk.

## High-level role of this chunk
- This region is predominantly read-only data (string tables, ASN.1/X.509/PKCS/OCSP labels, formatting templates, and certificate-related payload), not obvious high-level shim control code.
- The content strongly indicates embedded OpenSSL-derived metadata and diagnostic strings used by crypto/certificate parsing, formatting, and protocol helpers.
- The end of the chunk includes dense binary blobs and pointer-like tables, likely part of serialized cert objects, lookup tables, or relocation-linked data structures.

## Visible APIs / config / data

### 1. Crypto and PKI algorithm vocabulary (string-exposed API surface)
Visible symbolic names include many algorithm and OID labels, for example:
- Symmetric ciphers: `DES-*`, `IDEA-*`, `RC2-*`, `RC4-*`, `RC5-*`, `BF-*`, `CAST5-*`, `AES-128/192/256-*`.
- Hash/signature identifiers: `SHA1`, `sha-256`, `sha-384`, `sha-512`, `RSA-SHA1`, `dsaWithSHA1`, `ripemd160WithRSA`.
- PKCS/X.509 categories: `pkcs7-*`, `pkcs8`, `X509v3 ...`, `subjectAltName`, `authorityInfoAccess`, `basicConstraints`.
- S/MIME identifiers and MIME templates: `smime.p7m`, `application/pkcs7-mime`, `multipart/signed`, boundary/content-type templates.

Implication: this chunk exposes a broad object identifier and algorithm lexicon used by certificate and signed-message processing layers.

### 2. ASN.1 and X.509 structure labels
Numerous schema-like names are present, indicating internal object model/type printers or encoders/decoders:
- `ASN1_TIME`, `ASN1_OCTET_STRING`, `ASN1_INTEGER`, `ASN1_SEQUENCE`, `DISPLAYTEXT`, `DIRECTORYSTRING`.
- OCSP structures: `OCSP_REQUEST`, `OCSP_RESPONSE`, `OCSP_CERTID`, `OCSP_BASICRESP`, `OCSP_SINGLERESP`.
- PKCS12 structures: `PKCS12`, `PKCS12_BAGS`, `PKCS12_SAFEBAG`, `PKCS12_AUTHSAFES`.
- RSA parameter labels: `RSA_PSS_PARAMS`, `RSA_OAEP_PARAMS`, plus printable fields (`Hash Algorithm`, `Salt Length`, `Trailer Field`).

### 3. Embedded runtime/config/environment strings
Visible operational/config strings include:
- `OPENSSL_CONF`, `openssl.cnf`, `OPENSSL_init`, `OPENSSL_finish`.
- `SSL_CERT_DIR`, `SSL_CERT_FILE`, plus `/private`, `/certs`, `/cert.pem` path fragments.
- HTTP/OCSP text templates: `POST`, `Content-Type: application/ocsp-request`, `Content-Length: %d`, `%s %s HTTP/1.0`.

Implication: the binary includes logic/data for certificate lookup/config and OCSP request/response handling text formatting.

### 4. Assertion and diagnostic strings
Many `assertion failed:` templates are embedded (dozens in this range), including constraints around buffer lengths, IV/key lengths, and cipher block-size assumptions.
Examples include checks like:
- `ctx->buf_len >= ctx->buf_off`
- `EVP_CIPHER_iv_length(cipher) <= 16`
- `ctx->digest->md_size <= EVP_MAX_MD_SIZE`
- `ctx->cipher->block_size == 1 || ... == 8 || ... == 16`

Implication: this region includes compiled-in debug/error text from cryptographic support code; whether assertions are active at runtime depends on build flags elsewhere (outside this chunk).

### 5. Embedded Fedora trust/certificate markers
Notable Fedora-specific plaintext appears near the end of this chunk:
- `Fedora Secure Boot CA0` (twice in visible slice).
- UTC-like validity strings: `121207162554Z`, `221205162554Z`.
- URL: `https://fedoraproject.org/wiki/Features/SecureBoot`.

Implication: certificate/trust-anchor related data is embedded in or adjacent to this chunk region.

## Control flow observations (chunk-limited)
- No complete high-level function bodies can be reliably reconstructed from this raw slice alone.
- The visible content is mostly static data and format strings consumed by code located in other chunks/sections.
- Inferred behavior from templates/labels:
  - ASN.1 object parsing/serialization and pretty-printing.
  - X.509 extension decoding and textual reporting.
  - OCSP request creation/response parsing and optional HTTP transport formatting.
  - PKCS7/PKCS12/S/MIME container handling.

Because only raw bytes are inspected, these are data-driven inferences rather than direct CFG reconstruction.

## Dependencies inferred from this chunk
- Strong dependency on OpenSSL-style object model and EVP/ASN.1/X.509/OCSP/PKCS naming and semantics.
- Dependency on embedded trust/cert material for Secure Boot validation context (Fedora CA marker and metadata visible here).
- Dependency on external firmware/UEFI execution context is implied by file type, but no new UEFI protocol symbol names are clearly surfaced in this range.

## Byte-level characteristics
- Zero bytes: `154007` of `262144` (~58.7%), indicating substantial sparse/padded/static regions.
- Non-zero bytes: `108137`.
- Estimated entropy: `3.8930` bits/byte (consistent with mixed text tables + structured binary, not high-entropy compressed/encrypted payload).

## Risks and security-relevant notes
1. Legacy crypto surface visible
- Presence of numerous legacy algorithms (MD2/MD4/MD5, DES, RC2/RC4, etc.) increases attack-surface risk if enabled in runtime policy.
- Actual enablement cannot be confirmed from this chunk alone.

2. Assertion-heavy internals
- Extensive assertion strings indicate strict internal invariants; malformed input could trigger failures depending on compile/runtime assert behavior.

3. Embedded trust material rigidity
- Embedded CA/certificate metadata suggests trust anchors may be statically compiled.
- Staleness/rotation risk depends on upstream update cadence, which cannot be assessed from this chunk alone.

4. Parsing complexity
- Broad ASN.1/PKI protocol handling (X.509/PKCS7/PKCS12/OCSP/S/MIME) implies high parser complexity, historically a common vulnerability domain.

## Unresolved cross-chunk references
1. Code linkage for these strings
- Actual functions referencing these labels/assertions are likely in earlier/later chunks (`00001`/`00002`/`00003`/`00005`) and are not reconstructible from this slice alone.

2. Certificate object boundaries
- `Fedora Secure Boot CA0` and related validity/URL strings appear embedded mid-blob; full certificate structure boundaries and signature blocks likely cross chunk boundaries (especially into `00005`).

3. Runtime policy decisions
- Whether weak algorithms are accepted/rejected requires nearby code paths and policy tables outside this chunk.

4. OCSP/network execution path
- HTTP/OCSP format strings are visible, but the decision logic for network use/fallback behavior is outside this range.

5. Pointer/table interpretation
- Several 64-bit little-endian-looking value arrays in this chunk appear to be offsets/pointers or structured table entries; semantic decoding requires adjacent code/data context from other chunks.

## Evidence anchors (relative and absolute offsets)
- `OpenSSL` at rel `0x00d73f` (abs `0x0cd73f`), plus multiple additional hits.
- `OCSP_REQUEST` at rel `0x00edf2` (abs `0x0cedf2`).
- `OCSP_RESPONSE` at rel `0x00ee41` (abs `0x0cee41`).
- `RSA_PSS_PARAMS` at rel `0x00dfbc` (abs `0x0cdfbc`).
- `PKCS12` cluster around rel `0x00efdc-0x00f0a4` (abs `0x0cefdc-0x0cf0a4`).
- `X509v3 extensions` at rel `0x00f3ac` (abs `0x0cf3ac`).
- `Fedora Secure Boot CA0` at rel `0x028e40` and `0x028e82` (abs `0x0e8e40`, `0x0e8e82`).
- Fedora Secure Boot URL at rel `0x028fe1` (abs `0x0e8fe1`).

### Chunk 5: `chunk-5d4636027c01-00005-of-00005`

# Chunk Research: `sources/base-system/efivar/tests/shim-13-0.2.fedora.x64.nosigs.efi` (chunk-5d4636027c01-00005-of-00005)

## Scope
- Source file: `sources/base-system/efivar/tests/shim-13-0.2.fedora.x64.nosigs.efi`
- Byte range analyzed: `1048576-1298618` (length `250,042` bytes)
- Analysis strictly limited to this range.

## Byte-Level Observations
- Slice length: `250042` bytes.
- Null bytes: `113076` (~45.2%), indicating sparse or table-heavy binary regions.
- Longest contiguous zero run: `399` bytes.
- ASCII strings detected (`len >= 4`): `4531`.
- UTF-16LE readable strings in this slice: none detected with a simple printable heuristic.
- Distribution of ASCII strings by relative offset:
  - `0x000000-0x00ffff`: `0`
  - `0x010000-0x01ffff`: `237`
  - `0x020000-0x02ffff`: `1488`
  - `0x030000-0x03d0b9`: `2806`

## Structural Interpretation (from local evidence)
- The first ~64 KiB of this chunk appears to be dense binary records (8-byte aligned values, frequent small constants, recurring in-image offsets), not plain text.
- From approximately relative `0x016000` onward, symbol/name-like strings appear; by ~`0x029f00+`, there is very dense identifier text consistent with symbol/string tables.
- Section-like identifiers visible in-chunk include:
  - `.eh_frame` (`abs 0x00129f18`)
  - `.data.ident` (`abs 0x00129f22`)
  - `.vendor_cert` (`abs 0x00129f2e`)
  - `_DYNAMIC`, `_start`, `_text`, `_data`, `_edata`, `_etext`

## Visible APIs / Interfaces / Data Names

### 1) Shim / Secure Boot specific symbols
Visible identifiers strongly suggest secure boot validation paths and policy state:
- `verify_x509`, `verify_eku`, `check_db_cert`, `check_db_hash`, `verify_mok`, `verify_buffer`, `shim_verify`
- `secure_mode`, `user_insecure_mode`, `ignore_db`, `mok_ignore_db`, `verification_method`, `variable_is_secureboot`
- `SetSecureVariable`, `mirror_mok_list`, `mirror_mok_sb_state`
- `vendor_cert`, `vendor_cert_size`, `vendor_dbx`, `vendor_dbx_size`, `cert_table`, `SIG_DB`, `MOK_OWNER`

### 2) TPM measurement / logging related symbols
- `tpm_present`, `tpm_locate_protocol`, `tpm_log_event_raw`, `tpm_record_data_measurement`, `tpm_measure_variable`, `tpm_log_pe`, `measure_mok`
- Data-like names: `measureddata`, `measuredcount`

### 3) Crypto / certificate stack (OpenSSL-like)
Large set of identifiers suggests embedded crypto/X.509/PKCS logic:
- X.509 verify path: `X509_verify`, `X509_verify_cert`, `X509_verify_cert_error_string`
- PKCS7 path: `Pkcs7Verify`, `PKCS7_verify`, `PKCS7_signatureVerify`, `Pkcs7GetCertificatesList`
- RSA/EVP/Digest path: `RSA_verify`, `RSA_verify_PKCS1_PSS`, `EVP_DigestVerifyInit`, `EVP_DigestVerifyFinal`
- ASN.1 and template symbols: many `*_it` / `*_item_tt` identifiers (e.g., `OCSP_CERTSTATUS_it`, `CERTIFICATEPOLICIES_item_tt`)
- BIGNUM / DH / RAND / secure allocator symbols: `BN_*`, `DH_*`, `RAND_*`, `CRYPTO_secure_malloc*`, `CRYPTO_THREAD_*`

### 4) UEFI protocol/GUID-facing names
This slice includes many UEFI protocol symbol names and GUID variables, e.g.:
- `gEfiLoadedImageProtocolGuid`, `gEfiSimpleFileSystemProtocolGuid`, `gEfiSimpleNetworkProtocolGuid`
- `gEfiDevicePathProtocolGuid`, `gEfiDevicePathToTextProtocolGuid`, `gEfiDevicePathFromTextProtocolGuid`
- `gEfiGraphicsOutputProtocolGuid`, `gEfiHashProtocolGuid`, `gEfiGlobalVariableGuid`
- `SHIM_LOCK_GUID`, `SECURITY2_PROTOCOL_GUID`, `IMAGE_PROTOCOL`, `SIMPLE_FS_PROTOCOL`
- Helper names: `LibLocateProtocol`, `LibCreateProtocolNotifyEvent`, `LibUninstallProtocolInterfaces`

### 5) C/runtime and utility surfaces
Symbols include runtime-like APIs (`malloc`, `free`, `fopen`, `fread`, `fwrite`, `str*`, `mem*`, `printf`, etc.) and EFI utility names (`CopyMem`, `SetMem`, `Print`, `StrCmp`, etc.), indicating broad in-binary support code.

## Visible Control Flow Signals (symbol-level only)
Direct instruction flow is not safely reconstructable from this slice alone, but symbol names indicate probable high-level path:
1. Entry symbols present: `_start`, `efi_main`.
2. Image loading path names: `load_image`, `start_image`, `system_load_image`, `system_start_image`, `handle_image`.
3. Verification path names: `verify_buffer`, `verify_mok`, `verify_x509`, `check_db_*`, `shim_verify`, PKCS7/X509 verification functions.
4. Policy/state management names: `secure_mode`, `ignore_db`, `verification_method`, `mirror_mok_*`, `SetSecureVariable`.
5. Measurement path names: `tpm_*`, `measure_mok`, `tpm_measure_variable`.

This ordering is an inference from naming only, not disassembly proof.

## Dependencies Inferred from This Chunk
- Crypto/cert dependency surface is consistent with OpenSSL-style internals and wrappers (`X509_*`, `ASN1_*`, `EVP_*`, `PKCS7_*`, `BN_*`, `DH_*`, `RAND_*`).
- Firmware/platform dependency surface is consistent with UEFI/EDK2 protocol usage (`gEfi*Guid`, `Lib*Protocol*`, device-path helpers).
- Shim-specific trust/policy material appears present (`vendor_cert`, `vendor_dbx`, `MOK_OWNER`, `SHIM_LOCK_GUID`, secure-mode variables).

## Risks / Security-Relevant Notes from This Slice
- This chunk exposes symbols for trust-policy toggles and exception paths (`ignore_db`, `user_insecure_mode`, `mok_ignore_db`), which are high-impact if misused upstream.
- The presence of both trust anchors (`vendor_cert`) and revocation-related material (`vendor_dbx`) in the same artifact implies update/consistency handling is critical.
- TPM measurement and secure variable manipulation symbols coexist; incorrect sequencing could weaken measured-boot assertions.
- The heavy reliance on complex crypto and ASN.1 parsing surfaces implies parser/validation hardening is a likely risk area (cannot be validated in this chunk alone).

## Unresolved Cross-Chunk References
Because this chunk is mostly tables/symbol text and not complete code context, these remain unresolved here and require earlier chunks or full-binary reconstruction:
- Actual implementations and callsites for: `verify_buffer`, `shim_verify`, `check_db_*`, `verify_mok`, `install_shim_protocols`, `SetSecureVariable`, `tpm_*`.
- Concrete storage layout/content of `.vendor_cert` and related `vendor_*` blobs.
- Real control-flow ordering and branch conditions for secure/insecure mode transitions.
- Binding between symbol names and executable section offsets.

## Worker Contract Compliance
- No web browsing used.
- Research limited to requested byte range.
- Only chunk report output file was created/modified under `Docs/researches/chunks/...` for this chunk.
- No per-file merged/final report was created.
