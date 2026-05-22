# Chunk Research: `sources/base-system/efivar/tests/shim-16.1-4.el10.x64.msft2011.msft2023.efi` (chunk `00004-of-00004`)

## Scope
- File: `sources/base-system/efivar/tests/shim-16.1-4.el10.x64.msft2011.msft2023.efi`
- Chunk byte range analyzed: `786432..1036063` (length `249632` bytes)
- Analysis constraints honored: no web, chunk-local focus only.

## High-level structure in this chunk
- This chunk is the end-of-file region (it reaches exact EOF at `1036063`).
- It contains three major zones:
1. A table-like binary region at chunk start (`rel 0x00000` onward), with repeated fixed-width records.
2. A COFF symbol table + COFF string table region (strongly aligned with PE metadata recovered in chunk `00001`).
3. A trailing Authenticode/certificate payload region containing Microsoft certificate-chain and timestamp artifacts.

## Visible APIs / config / data

### 1) SBAT payload rows (cleartext CSV)
At approximately `rel 98304` (`abs 884736`), visible strings include:
- `sbat,1,SBAT Version,sbat,1,https://github.com/rhboot/shim/blob/main/SBAT.md`
- `shim,4,UEFI shim,shim,1,https://github.com/rhboot/shim`
- `shim.redhat,3,Red Hat Inc,shim,15.8,secalert@redhat.com`

This is explicit secure-boot revocation policy metadata (SBAT generation/vendor/product tuple data).

### 2) COFF symbol and string tables are materially visible in this chunk
Using chunk-local parsing with known offsets/counts from PE headers (from chunk `00001`):
- Symbol table start: `abs 0x000d9000` (`888832`, `rel 102400`)
- Symbol count: `3740`
- Record size: `18` bytes
- Symbol table span: `67320` bytes (fully in this chunk)
- String table start: `rel 169720` (`abs 956152`)
- String table length field: `60681` bytes
- String table end: `rel 230401` (`abs 1016833`)

Parsed symbol characteristics (from this slice):
- Primary symbols parsed: `3740`
- Storage classes: `2 (external)=2459`, `3 (static)=1281`
- Type field is `0` for all entries (no typed function markers in COFF type bits)
- Dominant section indices: `2` (code), `6` (data-like), with small counts in `7/8/9/10`

Representative internal/public symbol names visible:
- Shim lifecycle: `efi_main`, `shim_init`, `shim_verify`, `shim_load_image`, `shim_start_image`, `shim_exit`, `shim_unload_image`
- SBAT flow: `parse_sbat_section`, `parse_sbat_var`, `preserve_sbat_uefi_variable`, `cleanup_sbat_var`, `verify_sbat_helper`, `sbat_var`, `sbat_policy`
- Verification pipeline: `check_db_hash`, `check_db_cert`, `check_allowlist`, `check_denylist`, `internal_verify`, `update_verification_method`
- EFI/GUID config data: `EFI_CERT_TYPE_PKCS7_GUID`, `EFI_CERT_TYPE_X509_GUID`, `EFI_SECURE_BOOT_DB_GUID`, `SECUREBOOT_EFI_NAMESPACE_GUID`, `SHIM_LOCK_GUID`, `SHIM_IMAGE_LOADER_GUID`, `EFI_MEMORY_ATTRIBUTE_PROTOCOL_GUID`, `EFI_TPM2_GUID`, `EFI_HTTP_BINDING_GUID`, etc.
- OpenSSL-heavy dependencies: large `X509_*`, `RSA_*`, `BN_*`, `DH_*`, `BIO_*`, `PKCS7_*`, `OCSP_*`, ASN.1 type descriptors (`*_it`, `*_seq_tt`) and method tables.

### 3) Trailing certificate/signature material
Immediately after the string table terminates, the remaining tail contains DER/PKCS7-like certificate content and timestamp chain strings, including:
- `Microsoft UEFI CA 2023`
- `Microsoft UEFI CA 2023 signer`
- `Microsoft RSA Devices Root CA 2021`
- `Microsoft Time-Stamp PCA 2010`
- `Microsoft Time-Stamp Service`
- Multiple CRL/CRT distribution URLs under `http://www.microsoft.com/...` and `http://crl.microsoft.com/...`
- Timestamp/date-like fields such as `20251017232406.23Z`, `20251017121155Z`, `20251018121155Z`

This aligns with an Authenticode signature blob that includes signer/intermediate/root and countersignature timestamp metadata.

## Control-flow observations (chunk-local)
- This chunk is mostly metadata/data, not primary code bytes.
- Control flow is inferred from symbol names only (not from disassembled instructions in this region):
1. Entry path exists (`efi_main`) and likely initializes shim policy/state (`shim_init`).
2. SBAT parsing/validation path is explicit (`parse_sbat_section`, `parse_sbat_var`, `verify_sbat_helper`).
3. Image verification path is explicit (`shim_verify`, `check_db_*`, allowlist/denylist checks).
4. Runtime image handoff wrappers are explicit (`shim_load_image`, `shim_start_image`, `shim_exit`, `shim_unload_image`).
- Because these are symbol-table artifacts, exact branch order and error handling remain unresolved without code chunks.

## Dependencies inferred from this chunk
- UEFI runtime/protocol ecosystem via many `EFI_*_GUID` constants and shim lock/image loader identifiers.
- OpenSSL/libcrypto internals (X509/ASN1/RSA/BN/DH/BIO/PKCS7/OCSP) are deeply embedded.
- Microsoft PKI trust chain artifacts for both legacy (`UEFI CA 2011`) and newer (`UEFI CA 2023`) signer paths are present in signature/certificate data.
- SBAT policy/versioning is embedded and apparently used at runtime.

## Risks and security-relevant notes
- COFF symbol table is present and rich (not stripped): reveals substantial internal implementation details, verification flow names, and global data labels.
- Crypto surface includes legacy algorithm references (`MD5_version`, `SHA1_version`) alongside stronger hashes; presence alone is not proof of insecure use, but expands audit scope.
- Trust/signature data appears hard-embedded with dated validity/timestamp metadata; long-term test reproducibility may drift as tooling/policies evolve.
- Certificate metadata contains HTTP CRL/CRT distribution points (informational in certs, but still a provenance/revocation dependency indicator).
- Final ~512 bytes are high-entropy signature tail; any truncation/tamper in this region would likely break signature validation.

## Unresolved cross-chunk references
- Actual executable implementations for the visible symbols (`efi_main`, `shim_verify`, SBAT and DB-check functions) are outside this chunk and must be resolved in earlier chunks (`00001..00003`).
- The table-like bytes at this chunk’s beginning (`rel 0..~98k`) are structurally consistent with linker/relocation or metadata tables but cannot be fully typed from this slice alone.
- The exact security directory header/entry semantics (e.g., WIN_CERTIFICATE structure boundaries) require correlation with PE header data and preceding chunk context.
- Whether all exposed crypto routines are reachable in runtime policy paths cannot be determined from symbol data alone.

## Analyst confidence
- High confidence: SBAT strings, COFF symbol/string table presence and parsing, and certificate-chain textual artifacts.
- Medium confidence: exact sub-structure typing of initial binary table region and full Authenticode boundary decoding without full PE-parser reconstruction in this chunk report.
- Low confidence: precise runtime control-flow ordering (symbol names provide intent, not execution proof).
