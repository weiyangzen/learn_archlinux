# Chunk Research: shim-16.1-4.el10.x64.msft2011.efi (chunk-84844c7bfc01-00004-of-00004)

## Scope
- Source file: `sources/base-system/efivar/tests/shim-16.1-4.el10.x64.msft2011.efi`
- Byte range inspected: `786432-1026560` (length `240128` bytes)
- This report is strictly based on visible data in this chunk only.

## High-Level Layout Within This Chunk
- `rel 0-98303` (`abs 786432-884735`): mostly low-entropy structured binary data (likely tables/relocations/packed metadata; not directly human-readable logic).
- `rel 98304+` (`abs 884736+`): clear SBAT CSV payload.
- `rel ~102400-230300`: dense symbol/string tables covering shim internals, UEFI protocol names, OpenSSL/X509/PKCS APIs, and policy variable labels.
- `rel ~230400-end`: certificate/signature-related ASN.1-like text material with Microsoft subject/issuer strings, CRL/AIA URLs, and timestamp metadata.

## Visible APIs, Config, and Data

### 1) SBAT and shim identity data
At `rel 98304` (`abs 884736`):
- `sbat,1,SBAT Version,sbat,1,https://github.com/rhboot/shim/blob/main/SBAT.md`
- `shim,4,UEFI shim,shim,1,https://github.com/rhboot/shim`
- `shim.redhat,3,Red Hat Inc,shim,15.8,secalert@redhat.com`

Implications:
- SBAT revocation metadata is embedded in this chunk.
- Build branding/version signals indicate Red Hat shim line (`15.8` string visible).

### 2) Shim secure boot / policy variable surface
Visible names include:
- `sbat_var`, `sbat_policy`, `ssp_policy`, `parse_sbat_var`, `parse_sbat_var_data`, `verify_sbat`, `verify_sbat_section`, `set_sbat_uefi_variable`, `set_sbat_uefi_variable_internal`, `cleanup_sbat_var`, `preserve_sbat_uefi_variable`
- `MOK_VARIABLE_STORE`, `mok_state_variables`, `n_mok_state_variables`, `mok_state_variable_data`, `trust_mok_list`, `mok_policy`
- `check_allowlist`, `check_denylist`, `check_db_hash`, `check_db_cert`, `check_db_hash_in_ram`, `check_db_cert_in_ram`, `variable_is_secureboot`
- `ignore_db`, `user_insecure_mode`, `secure_mode`, `set_shim_nx_policy`, `get_shim_nx_capability`

Implications:
- This chunk carries substantial string/symbol evidence of revocation policy and MOK state handling.
- Presence of both strict and bypass-related labels indicates policy branching paths exist in implementation (code body likely in earlier chunks).

### 3) Loader and lifecycle hooks
Visible names include:
- `efi_main`, `shim_init`, `shim_fini`, `init_image_loader`, `handle_image`, `read_image`, `verify_image`, `shim_verify`, `AuthenticodeVerify`
- `shim_load_image` / `system_load_image`
- `shim_start_image` / `system_start_image`
- `shim_exit` / `system_exit`
- `shim_unload_image` / `system_unload_image`
- `install_shim_protocols`, `uninstall_shim_protocols`, `hook_exit`, `unhook_exit`

Implications:
- Control points for intercepting standard EFI image lifecycle are present.
- Pairing of `shim_*` and `system_*` names suggests wrapper/hook behavior around firmware services.

### 4) EFI/UEFI protocol and GUID dependency surface
Representative visible GUID/protocol symbols:
- `EFI_HTTP_PROTOCOL_GUID`, `EFI_HTTP_BINDING_GUID`
- `EFI_MEMORY_ATTRIBUTE_PROTOCOL_GUID`
- `EFI_TPM_GUID`, `EFI_TPM2_GUID`, `EFI_CC_MEASUREMENT_PROTOCOL_GUID`
- `EFI_SECURE_BOOT_DB_GUID`, `SECUREBOOT_EFI_NAMESPACE_GUID`
- `EFI_LOADED_IMAGE_GUID`, `SHIM_LOADED_IMAGE_GUID`, `SHIM_IMAGE_LOADER_GUID`, `SHIM_LOCK_GUID`
- `EFI_SIMPLE_FILE_SYSTEM_GUID`, `EFI_FILE_INFO_GUID`, `EFI_FILE_SYSTEM_INFO_GUID`
- `EFI_IP4_CONFIG2_GUID`, `EFI_IP6_CONFIG_GUID`
- crypto cert type GUIDs: `EFI_CERT_TYPE_X509_GUID`, `EFI_CERT_TYPE_PKCS7_GUID`, `EFI_CERT_RSA2048_GUID`, `EFI_CERT_TYPE_RSA2048_SHA256_GUID`, `EFI_CERT_SHA1_GUID`, `EFI_CERT_SHA224_GUID`, `EFI_CERT_SHA256_GUID`, `EFI_CERT_SHA384_GUID`, `EFI_CERT_SHA512_GUID`

Implications:
- Shim behavior in this binary version appears coupled to Secure Boot variable namespaces, measured boot paths, HTTP boot, filesystem, and image loading protocols.

### 5) Crypto/PKI/OpenSSL dependency footprint
Large symbol population indicates embedded/static linkage style exposure for legacy OpenSSL interfaces:
- X509/PKCS7/PKCS12/OCSP families (`X509_*`, `PKCS7_*`, `PKCS12_*`, `OCSP_*`)
- RSA/DH/BN families (`RSA_*`, `DH_*`, `BN_*`)
- Hash families (`SHA1_*`, `SHA224_*`, `SHA256_*`, `SHA384_*`, `SHA512_*`, `MD5_*`)
- OpenSSL runtime/util (`OPENSSL_*`, `CRYPTO_*`, `ERR_*`, `EVP_*`)

Notable shim-linked crypto entry names in this chunk:
- `Pkcs7Verify`, `WrapPkcs7Data`, `Pkcs7GetSigners`, `Pkcs7GetAttachedContent`
- `drain_openssl_errors`, `init_openssl`
- `verify_buffer`, `verify_single_entry`

Implications:
- Signature verification is deeply dependent on X.509 + PKCS7 processing.
- Legacy algorithm support symbols (including SHA1/MD5 families) are present; policy gating determines practical usage.

### 6) TPM / measurement and netboot-related symbols
Visible names:
- `tpm_present`, `tpm_defective`, `tpm_locate_protocol`
- `tpm_log_event_raw`, `tpm_log_event`, `tpm_log_pe`, `tpm_measure_variable`
- `find_httpboot`, `httpboot_fetch_buffer`, `receive_http_response`, `convert_http_status_code`, `FetchNetbootimage`

Implications:
- Measured-boot logging and network boot retrieval paths are represented.

### 7) Embedded certificate/signature textual artifacts
In late chunk region (`rel ~230633+`), visible certificate authority/subject and URL material includes:
- `Microsoft Corporation UEFI CA 2011`
- `Microsoft Windows UEFI Driver Publisher`
- `Microsoft Corporation Third Party Marketplace Root`
- `Microsoft Time-Stamp PCA 2010`
- `Microsoft Time-Stamp Service`
- CRL/AIA URLs under `microsoft.com` / `crl.microsoft.com`
- Timestamp-like values such as `20251017232406.165Z`, `20251017124111Z`, `20251018124111Z`

Implications:
- This chunk includes Authenticode/certificate table payload portions and timestamp-chain evidence.

## Inferred Control Flow (From Symbol Evidence Only)
Because this chunk is predominantly string/symbol/cert data, control flow is inferred rather than disassembled:
1. Entry/initialization path likely starts near `efi_main` -> `shim_init` -> loader/protocol setup.
2. Image processing path likely includes `read_image`/`handle_image` -> `verify_image`/`shim_verify` -> `AuthenticodeVerify` -> allow/deny and db checks.
3. Policy path likely branches through SBAT and Secure Boot variable handlers (`parse_sbat_*`, `verify_sbat*`, `set_sbat_uefi_variable*`, `check_allowlist`/`check_denylist`, `ignore_db`, `secure_mode`).
4. Runtime service wrapping likely handled by `shim_load_image`/`shim_start_image`/`shim_exit` wrappers with paired `system_*` calls.
5. Cleanup path likely includes uninstall/unhook routines (`uninstall_shim_protocols`, `unhook_exit`, `cleanup_sbat_var`).

## Dependencies Observed in This Chunk
- UEFI firmware protocols and GUID ecosystems (image, filesystem, HTTP, network config, TPM, memory attributes).
- OpenSSL-style cryptographic and ASN.1/X509 stack.
- Authenticode and PKCS7 validation pipeline.
- Microsoft-rooted certificate/timestamp metadata embedded in signed payload area.

## Risks and Security-Relevant Observations
1. Policy bypass surface exists in naming (`ignore_db`, `user_insecure_mode`), requiring cross-chunk code audit to confirm enforcement boundaries.
2. Complex verification stack (X509/PKCS7/OCSP + MOK/SBAT + db/dbx checks) increases attack surface for parsing/logic flaws.
3. Network boot-related handlers (`httpboot_*`, `receive_http_response`) indicate external input paths requiring strict validation.
4. Legacy algorithm symbol presence (SHA1/MD5 families) suggests compatibility paths; policy constraints must ensure weak algorithms are not accepted in secure contexts.
5. Embedded trust/timestamp chain data implies operational dependence on certificate validity and revocation ecosystem; mismatch with platform policy can cause boot failures or acceptance drift.

## Unresolved Cross-Chunk References
These cannot be fully resolved from this byte range alone and require earlier chunks / full-file structural mapping:
- Actual code bodies for the named functions (`verify_image`, `check_denylist`, `set_sbat_uefi_variable_internal`, etc.).
- Precise PE/COFF section boundaries and RVA mapping for `.sbatlevel`, `.vendor_cert`, symbol tables, and cert table.
- Whether `ignore_db`/`user_insecure_mode` are debug-only, gated, or user-configurable in practice.
- Exact call graph ordering among `efi_main`, shim wrappers, OpenSSL init, and verification callbacks.
- Full integrity of certificate table parsing and how this chunk’s late certificate data is referenced by headers earlier in file.

## Chunk-Only Conclusion
This final chunk is primarily metadata-rich: SBAT records, shim/policy symbol tables, large crypto/UEFI dependency strings, and certificate/signature chain material (including Microsoft UEFI CA and timestamp chain artifacts). It provides strong evidence of the verification and policy surface but limited direct executable logic visibility without correlating earlier chunks.
