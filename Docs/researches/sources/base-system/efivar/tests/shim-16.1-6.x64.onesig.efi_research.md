# Research: sources/base-system/efivar/tests/shim-16.1-6.x64.onesig.efi

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/efivar/tests/shim-16.1-6.x64.onesig.efi`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/efivar/tests/shim-16.1-6.x64.onesig.efi/chunk-b7c6acaec4c7-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/efivar/tests/shim-16.1-6.x64.onesig.efi/chunk-b7c6acaec4c7-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/efivar/tests/shim-16.1-6.x64.onesig.efi/chunk-b7c6acaec4c7-00003-of-00004_research.md` |
| 4 | 786432-1026520 | `Docs/researches/chunks/sources/base-system/efivar/tests/shim-16.1-6.x64.onesig.efi/chunk-b7c6acaec4c7-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-b7c6acaec4c7-00001-of-00004`

# Chunk Research Report

- Worker slot: 44
- Chunk id: `chunk-b7c6acaec4c7-00001-of-00004`
- Source: `sources/base-system/efivar/tests/shim-16.1-6.x64.onesig.efi`
- Byte range analyzed: `0..262143` (`0x00000000..0x0003ffff`)
- Chunk size: `262144` bytes
- File size (context only): `1026520` bytes
- File type (from local `file`): `PE32+ executable (EFI application) x86-64 (stripped to external PDB), for MS Windows`

## Scope Boundaries

- This report is strictly limited to bytes `0..262143`.
- No claims are made about behavior/data located outside this range unless explicitly marked as unresolved cross-chunk references.

## Visible Format and Structural Data

## DOS + PE signature

- DOS magic present: `MZ` at file offset `0x0`.
- PE header pointer (`e_lfanew`) at `0x3c` points to `0x80`.
- PE signature present: `PE\0\0` at `0x80`.

## COFF header (visible in this chunk)

- `Machine`: `0x8664` (x86-64)
- `NumberOfSections`: `10`
- `TimeDateStamp`: `0` (nonstandard for production artifacts, likely reproducible-build related)
- `PointerToSymbolTable`: `888832` (`0x0d9000`)
- `NumberOfSymbols`: `3740`
- `SizeOfOptionalHeader`: `240` (`0x00f0`)
- `Characteristics`: `0x0206`
- Decoded flags from `0x0206`:
- `EXECUTABLE_IMAGE`
- `LINE_NUMS_STRIPPED`
- `DEBUG_STRIPPED`

## Optional header (PE32+) visible fields

- `Magic`: `0x20b` (PE32+)
- `LinkerVersion`: `2.43`
- `AddressOfEntryPoint` (RVA): `0x25000`
- `BaseOfCode`: `0x25000`
- `ImageBase`: `0x0`
- `SectionAlignment`: `0x1000`
- `FileAlignment`: `0x1000`
- `SizeOfCode`: `0x64000`
- `SizeOfInitializedData`: `0x74000`
- `SizeOfImage`: `0x0de000`
- `SizeOfHeaders`: `0x1000`
- `Subsystem`: `10` (`EFI_APPLICATION`)
- `DLLCharacteristics`: `0x0000`
- `CheckSum`: `0x00104598`
- `NumberOfRvaAndSizes`: `16`

## Data directories (RVA/size from header)

- `dir04` (certificate table entry in PE spec position): `VA=0x0f8408`, `Size=0x25d0`
- `dir05` (base relocation table): `VA=0x089000`, `Size=0x000a`
- All other directory entries are zero in this header view.

Notes:
- `dir04` uses a file-pointer style location in PE semantics for cert table; this location is outside the analyzed chunk.
- `dir05` points to `.reloc` section content, also outside this chunk’s covered bytes.

## Section table and chunk overlap

Section table is fully present in this chunk (headers are within first 4KiB), but section payload coverage is partial.

- Section `00` name raw: `/4`
- Raw data range: `0x001000..0x020fff`
- Chunk overlap: full (`131072/131072` bytes)
- Section `01` name: `.text`
- Raw data range: `0x021000..0x084fff`
- Chunk overlap: partial first `0x1f000` bytes (`126976/409600`)
- Section `02` name: `.reloc`
- Raw data starts at `0x085000`
- Chunk overlap: none
- Sections `03..09` (`/14`, `/26`, `.data`, `/37`, `.dynamic`, `.rela`, `.sbat`) have raw data starting beyond chunk end.

Important unresolved naming detail:
- Names like `/4`, `/14`, `/26`, `/37` are COFF long-name references into the string table.
- The COFF string table is after symbol table data near file end (`~0x0e9708` start), outside this chunk.
- Therefore the true section names for these slash-prefixed entries are not resolvable from this chunk alone.

## Visible Control Flow (Chunk-Local)

Entry point RVA is `0x25000`, mapping to file offset `0x21000` (within this chunk).

Observed bytes at `0x21000` show standard x86-64 function prologue/call pattern:

- Starts with `sub rsp, 0x8`, register saves, RIP-relative `lea`, and near `call` instructions.
- Immediate return sequence `add rsp, 0x8; ret` appears for a short wrapper/stub.
- Following function uses frame setup (`push rbp; mov rbp, rsp; sub rsp, 0x40`) and multiple conditional branches/calls.

Conservative control-flow conclusion for this chunk:

- Startup/entry code is present and executable within analyzed range.
- Calls target RVAs likely elsewhere in `.text`; some callees may be in this chunk, others may extend into later chunks.
- Higher-level routine semantics (verification policy, fallback behavior, boot decisions) cannot be reliably inferred from this chunk due to lack of symbolic/string context in covered bytes.

## Visible APIs / Config / Data

Given this chunk only:

- Explicit API names, protocol GUID names, and human-readable boot-policy strings are not visible as plain ASCII/UTF-16 in this window.
- Only one short matched string artifact was found: `@.sbat` near header/metadata area.
- No full SBAT CSV payload is present in this chunk (the `.sbat` section raw data begins later at file offset `0x0d8000`).
- No certificate blob content is present in this chunk (cert table location is outside range).

Data characterization by region (entropy/shape, chunk-local):

- Headers (`0x0000..0x0fff`): very sparse, mostly zeroed structure bytes.
- Section `/4` payload (`0x1000..0x20fff`): mixed binary metadata-like content, no extracted printable strings of length >=4.
- Early `.text` (`0x21000..0x3ffff`): executable-looking high-entropy machine code.

## Dependencies (Inferred from chunk evidence)

Hard evidence:

- PE32+ EFI image layout indicates dependency on UEFI firmware execution environment.
- Subsystem `EFI_APPLICATION` confirms it is intended to run under UEFI boot services.

Likely but unresolved in this chunk:

- UEFI Boot Services / Runtime Services usage is probable (typical for shim), but concrete imported symbol names are not available from this chunk.
- Auth/signature verification assets likely exist (cert directory header entry), but certificate content and signer chain are outside this range.
- Relocation processing data exists by header declaration, but `.reloc` payload is outside this chunk.

## Risks and Quality Signals (Chunk-Scoped)

- Truncated-analysis risk: this chunk contains only early code and headers, so security/verification logic cannot be audited here end-to-end.
- Symbol/name opacity risk: long section names require out-of-range COFF string table; interpretation of `/4` and similar sections remains uncertain.
- Certificate visibility gap: security-signature table is declared but physically outside this chunk; authenticity assertions cannot be validated from this slice.
- Sparse string diagnostics: absence of readable strings in this chunk limits confidence in mapping routines to functional intent.

## Unresolved Cross-Chunk References

These items require later chunks (or full-file pass after all chunk reports exist):

- Full `.text` beyond `0x3ffff`, including most callable routines referenced from entry.
- `.reloc` content at `0x85000` and relocation semantics.
- Sections `/14`, `/26`, `.data`, `/37`, `.dynamic`, `.rela`, `.sbat` payloads.
- COFF symbol table and string table (for long section name resolution and potential symbol hints).
- Certificate table blob at file offset around `0x0f8408` with size `0x25d0`.
- Any embedded policy/config strings (vendor, MOK handling, fallback policy, SBAT rows) expected in later offsets.

## Notes for Merger Stage (Do Not Execute Here)

- This is chunk `1/4`; no per-file merged report is produced in this step.
- Final semantic conclusions (boot policy, signature-validation flow, SBAT enforcement details) must wait for cross-chunk synthesis.

### Chunk 2: `chunk-b7c6acaec4c7-00002-of-00004`

# Chunk Research Report

- File: `sources/base-system/efivar/tests/shim-16.1-6.x64.onesig.efi`
- Chunk id: `chunk-b7c6acaec4c7-00002-of-00004`
- Byte range analyzed: `262144-524288` (`0x40000-0x7FFFF`)
- Method: local byte-slice inspection only (no execution, no cross-range decoding)

## 1) High-level characterization

This slice is predominantly native machine code (`x86_64`) with very little stable human-readable semantic text.

Observed metrics for this chunk:
- Slice length: `262144` bytes
- Shannon entropy: `6.3878`
- Null-byte ratio: `9.74%` (`25529` bytes)
- `0xFF` ratio: `5.72%` (`14984` bytes)
- Printable ASCII bytes: `35.41%` (mostly accidental instruction-byte renderings, not reliable strings)
- UTF-16LE printable runs (`>=4` chars): none detected

Interpretation:
- Entropy/byte profile and opcode-pattern density are consistent with a large `.text`-like executable region.
- The many printable fragments (e.g., `AWAVAUATUSH`, `[]A\A]A^A_`) are instruction/prologue/epilogue byte artifacts, not intentional configuration strings.

## 2) Visible APIs / config / data in this chunk

## 2.1 API/function evidence (binary pattern level)

No clear C symbol names or protocol names are visible as trustworthy strings in this slice. However, repeated function-shape byte patterns indicate many compiled routines:

- Prologue-like pattern `41 57 41 56 41 55 41 54 55 53` (`AWAVAUATUSH` when mis-rendered as ASCII): `45` hits
- Prologue-like pattern `41 56 41 55 41 54 55 53` (`AVAUATUSH`): `74` hits
- Epilogue-like pattern `5b 5d 41 5c 41 5d 41 5e 41 5f c3`: `229` hits
- `ret` opcode byte `c3`: `2494` occurrences
- `call rel32` opcode byte `e8`: `6956` occurrences
- `jmp rel32` opcode byte `e9`: `2114` occurrences

These counts support that this chunk contains substantial internal control logic, but without symbolic names.

## 2.2 Embedded signatures / structured data clues

- One `MZ` byte sequence appears at chunk-relative offset `0x3380e` (absolute file offset `0x7380e`).
- Parsing from that offset as a PE image fails (`e_lfanew` points outside plausible bounds), so this appears to be incidental instruction bytes, not a valid nested PE payload/header.
- No reliable hits in this slice for common semantic markers searched locally (`UEFI`, `sbat`, `Mok`, `.text`, `.data`, `.reloc`, `.rsrc`, `PKCS`, etc.).

Conclusion: this chunk exposes almost no direct config/user-facing data; it is mostly compiled control-path bytes.

## 3) Inferred control flow in this range

From opcode/prologue density and frequent branch/call markers, this region likely contains many medium/small helper functions participating in the shim runtime path. Within this chunk alone, control flow can only be inferred at a structural level:

1. Repeated function entry/exit signatures indicate numerous callable subroutines.
2. High `call` density suggests heavy intra-module delegation.
3. Many `jmp`/conditional sequences indicate branch-rich decision paths.
4. No stable textual diagnostics are available in this slice to label those paths semantically.

Because only a byte subrange is permitted, no full-function boundaries or call graph can be resolved reliably.

## 4) Dependencies inferred from this chunk

Direct string-level dependency names are not visible here. Inferred dependencies are therefore format/architecture based:

- PE/COFF x86_64 executable code model (UEFI binary context).
- Compiler-generated function frame conventions and non-leaf routine orchestration.
- Likely reliance on symbols/data that live in other chunks (import tables, rodata strings, relocation metadata), not present in identifiable form here.

## 5) Risks and security-relevant observations

## 5.1 Reverse-engineering ambiguity risk

- This region lacks semantic strings, so behavioral interpretation from this chunk alone is low-confidence and prone to false attribution.
- Example: apparent ASCII runs are mostly opcode artifacts; treating them as real strings would be incorrect.

## 5.2 Boundary-misalignment risk

- The chunk starts/ends mid-instruction/function in many places, which can distort local disassembly or signature interpretation.
- Any function-level security conclusions require adjacent chunks.

## 5.3 False-positive signature risk

- The incidental `MZ` occurrence demonstrates that magic-byte hits can be accidental in code sections.
- Header parsing validation is necessary before asserting embedded objects.

## 6) Unresolved cross-chunk references

Items that cannot be resolved within `0x40000-0x7FFFF` alone:

- Mapping of this code region to exact PE section metadata (section table likely elsewhere).
- Names and semantics of routines called from this region.
- Presence/location of diagnostic strings, GUID tables, variable names, cert/SBAT data likely in other chunks.
- Import/export-like linkage and any relocation directory details.
- Higher-level boot verification policy flow (must be reconstructed across all 4 chunks).

## 7) Chunk conclusion

`chunk-b7c6acaec4c7-00002-of-00004` is a code-heavy middle region of `shim-16.1-6.x64.onesig.efi`, characterized by dense x86_64 control logic and minimal trustworthy readable metadata. It contributes strongly to implementation behavior but weakly to direct interface/config extraction when analyzed in isolation. Cross-chunk correlation is required for semantic mapping.

### Chunk 3: `chunk-b7c6acaec4c7-00003-of-00004`

# Chunk Research Report

- Worker slot: 20
- Chunk id: `chunk-b7c6acaec4c7-00003-of-00004`
- Source: `sources/base-system/efivar/tests/shim-16.1-6.x64.onesig.efi`
- Byte range analyzed: `524288-786432` (`0x80000-0xBFFFF`)
- Chunk size: `262144` bytes
- Method: local byte-slice inspection only (no web, no execution)

## Scope Boundaries

- This report is strictly limited to bytes `0x80000..0xBFFFF`.
- Findings are based on direct bytes, extracted ASCII/UTF-16LE strings, and PE section mapping from local headers.
- No full-file merge is produced here.

## Section Overlap In This Chunk

Using the PE section table, this chunk intersects the following raw section ranges:

1. `.text` tail: `0x80000..0x84FFF` (20,480 bytes in this chunk)
2. `.reloc`: `0x85000..0x85FFF` (full 4 KiB section content)
3. `/14`: `0x86000..0x86FFF` (full 4 KiB section content; long-name indirection unresolved in this chunk)
4. `/26`: `0x87000..0x87FFF` (full 4 KiB section content; long-name indirection unresolved in this chunk)
5. `.data` prefix: `0x88000..0xBFFFF` (229,376 bytes of this section)

Practical consequence:
- The chunk starts with executable machine code, then transitions into metadata/data-heavy regions containing strings, diagnostics, identifiers, and tables.

## High-Level Characterization

- Entropy: `4.276782` bits/byte
- Null-byte ratio: `53.27%` (`139,657/262,144`)
- Printable-byte ratio: `29.85%`

Interpretation:
- Mixed-content slice: code + many zero-padded/data-table regions + dense string pools.
- This is not a pure code chunk (unlike `00002-of-00004`).

## Visible APIs / Config / Data

## 1) Boot-flow and shim lifecycle diagnostics (UTF-16LE)

Visible strings show key execution states and failures:

- `shim_init() failed`
- `start_image() returned %r`
- `start_image() returned %r, falling back to default loader`
- `Failed to load image %s: %r`
- `Could not install security protocol`
- `Booting in insecure mode`
- `Continuing boot since secure mode is disabled`
- `Secure boot not enabled`
- `Platform is in setup mode`

These strongly indicate this chunk includes message/config data tied to shim’s primary boot and fallback logic.

## 2) SBAT policy and revocation controls

Observed SBAT-related material includes both CSV-like payload fragments and runtime diagnostics:

- `sbat,1,2024040900`
- `sbat,1,2025051000`
- `sbat,1,2021030218`
- `Verifying shim SBAT data failed: %r`
- `SBAT self-check succeeded`
- `SBAT self-check failed`
- `SbatLevel`
- `SbatLevelRT`
- `SbatPolicy`
- `Default sbat policy: automatic`
- `Custom sbat policy: latest`
- `Cannot reset SBAT policy: Secure Boot is enabled.`
- `New SbatLevel would self-revoke current shim. Not applied`
- `No .sbat section data`
- `SBAT section has relocations`

Implication:
- SBAT validation and policy-updating paths are explicitly present, including self-revocation protection behavior.

## 3) MOK and Secure Boot variable surface

A large UEFI variable-name cluster is visible:

- `MokList`, `MokListRT`, `MokListX`, `MokListXRT`
- `MokSBState`, `MokSBStateRT`, `MokDBState`, `MokIgnoreDB`
- `MokListTrusted`, `MokListTrustedRT`, `MokPolicy`, `MokPolicyRT`
- `SecureBoot`, `SetupMode`
- `BootOrder`, `BootCurrent`, `BootNext`, `Boot0000`..`Boot0006`

Related runtime messages include:

- `import_mok_state() failed`
- `Importing MOK states has failed: %s: %r`
- `importing full mok state variables`
- `importing minimal mok state variables`
- `mirror_mok_db`
- `Could not mirror mok variable "%s": %r`

Implication:
- This chunk contains direct evidence of MOK/UEFI variable import/mirroring and boot variable interaction.

## 4) Signature and certificate verification data

Visible verification and trust-database messages include:

- `AuthenticodeVerify() succeeded: %d`
- `AuthenticodeVerify(): %d`
- `trying to verify cert %d (%s)`
- `check_db_hash(db, sha256hash) != DATA_FOUND`
- `check_db_cert(db, sha256hash) != DATA_FOUND`
- `binary sha256hash found in vendor dbx`
- `binary sha256hash found in system dbx`
- `cert sha256hash found in Mok dbx`

Plus X.509 failure text corpus:

- `unable to get issuer certificate`
- `certificate has expired`
- `certificate revoked`
- `unable to verify the first certificate`
- `invalid CA certificate`

Implication:
- Authenticode + X.509 + db/dbx/MOK decision components are represented in this slice’s data.

## 5) OpenSSL/Cryptlib dependency evidence

Numerous source-path-like strings are present, e.g.:

- `Cryptlib/OpenSSL/crypto/...`
- modules under `asn1`, `x509`, `x509v3`, `evp`, `pkcs7`, `pkcs12`, `rsa`, `bn`, `hmac`, `conf`, `ocsp`

Version-identifying markers:

- `SHA1 part of OpenSSL 1.0.2k  26 Jan 2017`
- `SHA-256 part of OpenSSL 1.0.2k  26 Jan 2017`
- `X.509 part of OpenSSL 1.0.2k  26 Jan 2017`
- `RSA part of OpenSSL 1.0.2k  26 Jan 2017`

Implication:
- This binary includes substantial OpenSSL-derived cryptographic and ASN.1/X.509 machinery.

## 6) Network/HTTP boot and TPM evidence

Visible messages show network boot and TPM event/log paths:

- `UefiHttpBoot/1.0`
- `Failed to send HTTP request: %r`
- `Failed to receive HTTP response: %r`
- `HTTP Status Code: %d`
- `Fetching Netboot Image %a`
- `TPM logging failed: %r`
- `Could not write TPM event: %r. Considering the TPM as defective.`

Implication:
- HTTP boot and TPM measurement/logging behavior is present and instrumented.

## 7) Build/debug metadata

Observed debug hooks and metadata include:

- `SHIM_DEBUG`
- `SHIM_VERBOSE`
- `add-symbol-file /usr/lib/debug/usr/share/shim/x64-16.1-1/shimx64.efi.debug ...`
- `shim-err.txt`
- `shim-dbg.txt`

This indicates explicit debug/diagnostic support paths in the artifact.

## Control-Flow Evidence (Chunk-Local)

## 1) Executable region at chunk start

Bytes near `0x80000` show valid x86-64 instruction sequences and function framing (`sub rsp`, register saves, `call`/`ret` patterns), consistent with this being the tail end of `.text`.

Opcode counts in this slice (whole chunk):
- `ret (0xC3)`: `308`
- `call rel32 (0xE8)`: `455`
- `jmp rel32 (0xE9)`: `210`

Because much of the chunk is data, these counts should not be interpreted as a complete call graph, but they confirm active code presence at least in early subrange.

## 2) Data-driven control implications

The majority of visible semantic evidence is in strings/tables used by code elsewhere. This chunk likely contributes control decisions via:

- SBAT parsing/validation outcomes
- MOK/db/dbx lookup results
- SecureBoot/SetupMode state checks
- HTTP boot fetch success/failure
- TPM log-write status

Exact branch edges and function invocation order require disassembly/correlation with neighboring code chunks.

## Dependencies (Visible / Strongly Implied)

1. UEFI runtime + boot services ecosystem
- Variable services (`SecureBoot`, `SetupMode`, `Boot*`, `Mok*`, `Sbat*`)
- Image/security protocol installation and boot device/file interactions

2. Secure Boot trust stores and revocation model
- References to `db`, `dbx`, vendor/system/MOK revocation checks

3. OpenSSL-based cryptography/X.509/PKCS handling
- Extensive OpenSSL module and object identifier text
- Authenticode and certificate-chain verification messages

4. Optional network and measurement infrastructure
- HTTP boot client behavior
- TPM measurement/event log integration

## Risks and Security Notes (Chunk-Scoped)

1. Large parser/verification attack surface
- Dense ASN.1/X.509/PKCS/OpenSSL presence in pre-OS context implies complex parsing paths.

2. Policy-state complexity
- Many mutable UEFI and MOK/SBAT variables increase risk of edge-case trust-state interactions.

3. Legacy crypto identifier presence
- Strings include older algorithm families (e.g., SHA-1/MD5/DES labels). Presence alone does not prove active acceptance paths, but warrants cross-chunk policy verification.

4. Fallback-to-insecure behavior visibility
- Diagnostics explicitly mention insecure boot continuation and fallback behavior; actual guarding conditions must be validated against code in other chunks.

5. Information disclosure through verbose diagnostics
- Rich failure messages and debug-file names may expose internal decision context on affected systems.

## Unresolved Cross-Chunk References

1. Symbolized behavior vs actual control path
- Named routines/data strings are visible here, but executable implementations and call sites are mostly in earlier chunks (`00001`, `00002`) and partially this chunk’s `.text` tail.

2. `/14` and `/26` true section names
- These are COFF long-name references; resolving exact names needs string-table correlation outside this chunk.

3. Certificate blob and full Authenticode container
- Full signature/certificate region is in later file area (covered by `00004-of-00004`), so end-to-end verification flow cannot be fully proven from this chunk alone.

4. `.reloc` and relocation semantics
- `.reloc` bytes are present in this chunk, but full relocation interpretation requires broader structural synthesis.

5. Runtime enforcement conditions
- Messages like `Booting in insecure mode`, `Policy requires NX...`, and SBAT policy changes need code-path confirmation from adjacent code chunks.

## Notable Offsets (Absolute)

- `0x80000`: start of this chunk, executable `.text` tail bytes
- `0x85000`: `.reloc` section starts
- `0x8700c`: SBAT CSV marker (`sbat,1,2024040900`)
- `0x88000`: start of large UTF-16LE diagnostic/data region (`.data` overlap)
- `0x97390`: `No .sbat section data`
- `0x97ec2`: `Policy requires NX, but image does not support NX`
- `0x98cb4`: `AuthenticodeVerify() succeeded: %d`

## Completion Notes

- This is a chunk-only report for `chunk-b7c6acaec4c7-00003-of-00004`.
- No per-file merged report was generated.

### Chunk 4: `chunk-b7c6acaec4c7-00004-of-00004`

# Chunk Research Report

- Worker slot: 8
- Chunk id: `chunk-b7c6acaec4c7-00004-of-00004`
- Source: `sources/base-system/efivar/tests/shim-16.1-6.x64.onesig.efi`
- Byte range: `786432-1026520` (length `240,088` bytes)
- File size: `1,026,520` bytes (this chunk reaches EOF)

## Scope And Method
This report covers only the specified byte slice. Findings are based on direct byte inspection, string extraction, and local structural inference (no web lookups).

## High-Level Layout Within This Chunk

1. `rel 0 .. 98,303` (`abs 786,432 .. 884,735`): dense fixed-size records, strongly consistent with relocation-style entries.
2. `rel 98,304 .. ~98,720` (`abs 884,736 .. ~885,152`): SBAT plaintext metadata block.
3. `rel ~98,721 .. 102,399` (`abs ~885,153 .. 888,831`): mostly zero padding/alignment.
4. `rel 102,400 .. ~230,359` (`abs 888,832 .. ~1,016,791`): large symbol/name/data tables (many OpenSSL/UEFI identifiers).
5. `rel ~230,360 .. EOF` (`abs ~1,016,792 .. 1,026,519`): Authenticode-style certificate region with embedded PKCS#7/CMS and X.509 chains.

## Visible APIs / Config / Data

### 1) SBAT configuration data
At `abs 884,736` starts a newline-separated SBAT CSV area containing:
- `sbat,1,SBAT Version,.../SBAT.md`
- `shim,4,UEFI shim,shim,1,...`
- vendor rows for Fedora/Red Hat flavoring:
  - `shim.rh,...,shim,16.1,...`
  - `shim.redhat,...,shim,16.1,...`
  - `shim.fedora,...,shim,16.1-1,...`

This is policy metadata used by Secure Boot/SBAT revocation logic.

### 2) Relocation-like table (start of chunk)
First `98,304` bytes parse cleanly as `4,096` records of `24` bytes each. Interpreting as 3 little-endian 64-bit fields:
- record pattern is highly regular;
- third field is `8` for `4,095/4,096` entries and `0` for final terminator-like entry;
- final record (`abs 884,712`) is `q1=0, q2=0` (sentinel flavor).

This strongly indicates a relocation fixup table used during image relocation/loading.

### 3) Symbol/name pools and internal identifiers
From around `abs 888,832` onward, many identifiers appear, including:
- shim/UEFI-related names: `SHIM_LOCK_GUID`, `SECUREBOOT_EFI_NAMESPACE_GUID`, `EFI_SECURE_BOOT_DB_GUID`, `MOK_VARIABLE_STORE`, `mok_state_variables`, `second_stage`, `ignore_db`.
- EFI protocol/GUID tokens: `EFI_SIMPLE_FILE_SYSTEM_GUID`, `EFI_HTTP_BINDING_GUID`, `SECURITY2_PROTOCOL_GUID`, `EFI_IP4_CONFIG2_GUID`, `EFI_IP6_CONFIG_GUID`, `EFI_TPM2_GUID`, `EFI_CC_MEASUREMENT_PROTOCOL_GUID`, `SHIM_IMAGE_LOADER_GUID`.
- crypto/OpenSSL runtime symbols and ASN.1 item descriptors: `OPENSSL_NONPIC_relocated`, `X509_*`, `PKCS7_*`, `OCSP_*`, `ASN1_*`, `RSA_PSS_PARAMS_it`, `dh_pkey_meth`, `cmac_asn1_meth`, etc.

This indicates the chunk contains substantial runtime metadata for crypto and UEFI integration.

### 4) Signature and certificate material near EOF
At `abs 1,016,808` (`rel 230,376`) appears a WinCertificate-like header:
- `dwLength = 0x25CF` (`9679`)
- `wRevision = 0x0200`
- `wCertificateType = 0x0002` (PKCS#7)
- followed immediately by DER `30 82 25 C3 ...` and OID `1.2.840.113549.1.7.2` (CMS SignedData).

Within this region, readable subject/issuer data includes:
- `Microsoft Corporation UEFI CA 2011`
- `Microsoft Windows UEFI Driver Publisher`
- `Microsoft Time-Stamp PCA 2010`
- `Microsoft Root Certificate Authority 2010`
- CRL/cert distribution URLs under `microsoft.com` and `crl.microsoft.com`.

Observed timestamp-like literals include:
- `20251017232658.054Z`
- `20251017230037Z`
- `20251018230037Z`

## Control-Flow Observations (Chunk-Local)

- No clear executable instruction stream dominates this slice; it is primarily data and metadata.
- Practical execution influence is indirect:
  - relocation table entries determine address fixups at load time;
  - SBAT strings drive version-policy acceptance/revocation decisions;
  - certificate blob drives signature verification/chain/timestamp evaluation;
  - symbol/name/GUID tables support lookup/dispatch in other sections.
- Core branching logic that consumes these structures is not located in this chunk (expected in earlier byte ranges / other sections).

## Dependencies Inferred From This Chunk

- Secure Boot trust infrastructure:
  - Microsoft UEFI CA / Microsoft root/timestamp chain components embedded in signature material.
- UEFI platform interfaces:
  - multiple EFI GUID/protocol dependencies (file system, network, security, TPM, measurement, image loader).
- Crypto stack:
  - OpenSSL-style ASN.1/X.509/PKCS7/OCSP object descriptors and methods.
- Shim policy ecosystem:
  - SBAT metadata and MOK/security namespace identifiers.

## Risks / Security Notes

1. Signature verification dependence on external policy/clock behavior.
- This chunk embeds cert/timestamp material; acceptance depends on verifier behavior, trust anchors, revocation handling, and clock semantics outside this file slice.

2. Potential date-sensitivity edge cases.
- Readable cert validity/timestamp strings indicate finite lifetimes; systems that ignore trusted timestamp semantics may treat previously valid signatures as invalid after signer cert expiry.

3. Parsing robustness risk.
- Multiple nested DER/CMS/X.509 structures near EOF imply a broad attack surface if parser hardening is weak (length handling, chain parsing, extension handling).

4. Revocation/SBAT policy drift risk.
- SBAT entries encode vendor/product generations; stale policy databases or mismatched revocation state can cause unexpected boot acceptance/rejection.

## Unresolved Cross-Chunk References

1. PE/COFF security directory linkage.
- Need earlier chunks containing PE headers/data directories to confirm exact certificate table pointer/size and whether all signature bytes are fully contained and aligned as declared.

2. Relocation table schema certainty.
- Record shape strongly matches relocation entries, but exact struct/type mapping needs section/header context from earlier chunks.

3. Runtime consumer code.
- Functions that parse SBAT, apply relocations, and verify PKCS#7 are outside this chunk; behavior details require earlier code-containing regions.

4. Import/export resolution.
- Symbol/name pools here suggest wide crypto/UEFI usage; final binding/import tables should be validated against earlier chunks.

## Concrete Offsets Worth Reuse

- SBAT start: `abs 884,736`
- Long zero run: `abs 885,153`, length `3,679`
- Symbol-rich region start: `abs 888,832`
- WinCertificate-like header: `abs 1,016,808`
- CMS SignedData OID hits: `abs 1,016,852` and `abs 1,020,507`
- EOF: `abs 1,026,519`

## Completion Notes
This is a per-chunk report only. No cross-chunk merge/final per-file report was produced.
