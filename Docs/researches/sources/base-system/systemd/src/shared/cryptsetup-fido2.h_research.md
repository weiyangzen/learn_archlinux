# Research: sources/base-system/systemd/src/shared/cryptsetup-fido2.h

Source group: `group-008808-79247bfcf016`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/shared/creds-util.c`

- **Purpose**
  - Core credential handling for systemd shared code: credential name validation, directory resolution, plaintext/encrypted credential reads, AES-GCM credential envelope encryption/decryption, TPM2/host-key integration, varlink IPC wrappers, and credential “pickup” installers.
- **Important symbols/configuration**
  - Validation: `credential_name_valid()`, `credential_glob_valid()`.
  - Directory env vars: `CREDENTIALS_DIRECTORY`, `ENCRYPTED_CREDENTIALS_DIRECTORY`, `SYSTEMD_SYSTEM_CREDENTIALS_DIRECTORY`, `SYSTEMD_ENCRYPTED_SYSTEM_CREDENTIALS_DIRECTORY`.
  - Main APIs: `read_credential()`, `read_credential_with_decryption()`, `encrypt_credential_and_warn()`, `decrypt_credential_and_warn()`.
  - Host secret lifecycle: `get_credential_host_secret()`, `make_credential_host_secret()`, format struct `credential_host_secret_format`.
  - Wire/layout structs: `encrypted_credential_header`, `tpm2_credential_header`, `tpm2_public_key_credential_header`, `scoped_credential_header`, `metadata_credential_header`.
  - Behavior toggles via env: `SYSTEMD_CREDENTIAL_SECRET`, `SYSTEMD_CREDENTIAL_VALIDATE_NAME`, `SYSTEMD_CREDENTIAL_VALIDATE_NOT_AFTER`.
  - IPC endpoint: `/run/systemd/io.systemd.Credentials` with methods `Encrypt`/`Decrypt`.
- **Dependencies**
  - Heavy internal shared helpers (`fileio`, `fd-util`, `path-util`, `json-util`, `random-util`, etc.).
  - Crypto path via `crypto-util` (OpenSSL wrappers).
  - TPM2 path via `tpm2-util`, `tpm2-pcr`, EFI checks (`efivars`, secure boot helpers).
  - Varlink/JSON stack: `sd-varlink`, `sd-json`.
- **Integration role**
  - Acts as the central credential plumbing for generators, PID1-adjacent flows, and service/runtime credential consumers.
  - Bridges local file-based credentials with encrypted credential blobs and externalized encryption/decryption service (IPC mode for non-root contexts).
  - Provides boot-path credential location discovery (`get_global_boot_credentials_path`) and credential materialization (`pick_up_credentials`).
- **Risks / sharp edges**
  - Complex format parsing and size arithmetic; protected by many bounds checks, but high complexity increases maintenance risk.
  - Null-key mode intentionally weak; guarded by SecureBoot/TPM logic, but policy misconfiguration could weaken guarantees.
  - UID-scoped key derivation depends on username/machine-id consistency; account renames or unusual NSS behavior can affect decryption expectations.
  - Host secret file integrity assumptions (`0400`, single link, regular file) are strict; operational mispermissions can hard-fail.
  - TPM2 availability/state and PCR policy drift are common operational failure sources.
- **Study notes**
  - Read encryption and decryption functions together; they define the on-disk format contract.
  - Track `CRED_KEY_*` macro semantics from header while reading auto-mode resolution.
  - Map returned errno values in decryption comments to varlink error table for API behavior.

---

## `sources/base-system/systemd/src/shared/creds-util.h`

- **Purpose**
  - Public interface and constants for credential handling/encryption in shared systemd code.
- **Important symbols/configuration**
  - Size limits: `CREDENTIAL_SIZE_MAX`, `CREDENTIALS_TOTAL_SIZE_MAX`, `CREDENTIAL_ENCRYPTED_SIZE_MAX`.
  - Directory constants: `SYSTEM_CREDENTIALS_DIRECTORY`, `ENCRYPTED_SYSTEM_CREDENTIALS_DIRECTORY`.
  - Key IDs and auto IDs (`CRED_AES256_GCM_*`, `_CRED_AUTO*`) plus selector macros (`CRED_KEY_REQUIRES_*`, `CRED_KEY_WANTS_*`).
  - Flags enums: `CredentialSecretFlags`, `CredentialFlags`.
  - Exported APIs for read/encrypt/decrypt/IPC/pickup/error mapping.
- **Dependencies**
  - `sd-id128`, shared forward declarations, fd name constraints (`FDNAME_MAX`).
- **Integration role**
  - Defines the ABI/contract used by callers across systemd components and aligns on encrypted credential format/key-selection policy.
- **Risks / sharp edges**
  - Macro-driven key policy is dense; easy to misuse without tracing requires/wants/auto behavior.
  - Auto key IDs are internal-only by convention; accidental persistence would break assumptions.
- **Study notes**
  - Treat this header as the policy matrix for credential keying modes.
  - Keep key-mode macros and `creds-util.c` auto-resolution logic in sync during audits.

---

## `sources/base-system/systemd/src/shared/crypto-util.c`

- **Purpose**
  - Dynamic OpenSSL integration layer plus reusable crypto helpers: digest/HMAC/cipher/KDF, RSA/ECC key utilities, PKCS7 helpers, key/cert loading from file/engine/provider, and ask-password UI bridge for token-backed keys.
- **Important symbols/configuration**
  - `dlopen_libcrypto()` loads `libcrypto.so.3` symbols lazily with extensive `sym_*` indirection.
  - Utility APIs: `openssl_digest_many`, `openssl_hmac_many`, `openssl_cipher_many`, `kdf_ss_derive`, `kdf_kb_hmac_derive`.
  - Asymmetric helpers: `rsa_*`, `ecc_*`, `pkey_generate_volume_keys()`.
  - Signing/cert: `digest_and_sign()`, `pkcs7_new()`, `x509_fingerprint()`, `openssl_load_x509_certificate()`, `openssl_load_private_key()`.
  - Source parsers: `parse_openssl_certificate_source_argument()`, `parse_openssl_key_source_argument()`.
- **Dependencies**
  - OpenSSL 3 APIs (with compatibility blocks for deprecated/engine paths), systemd ask-password, file I/O/memstream/logging.
- **Integration role**
  - Shared cryptographic substrate used by credential encryption, TPM/LUKS tooling, and signing/certificate workflows without hard link-time dependency on libcrypto.
- **Risks / sharp edges**
  - Very large symbol surface: compatibility burden across OpenSSL builds/policies.
  - Engine/provider/UI flows are sensitive to runtime policy and token behavior; user interaction path can fail in headless contexts.
  - Mixed legacy/deprecated OpenSSL paths increase long-term maintenance cost.
- **Study notes**
  - Start from `dlopen_libcrypto()` to understand symbol availability guarantees.
  - Follow “many” APIs first (`digest_many`, `hmac_many`, `cipher_many`) since higher-level code composes from them.

---

## `sources/base-system/systemd/src/shared/crypto-util.h`

- **Purpose**
  - Public declarations/macros for crypto utilities and the `sym_*` OpenSSL indirection interface.
- **Important symbols/configuration**
  - Source-type enums: `CertificateSourceType`, `KeySourceType`.
  - `X509_FINGERPRINT_SIZE`, `dlopen_libcrypto()`.
  - Large `extern DLSYM_PROTOTYPE(...)` export list and compatibility macros (`sym_BN_num_bytes`, `sym_EVP_MD_CTX_get_size`, stack helpers).
  - Public helper function declarations for digest/HMAC/cipher/KDF/RSA/ECC/PKCS7/cert/key loading.
- **Dependencies**
  - Conditional `HAVE_OPENSSL`; includes OpenSSL headers when available.
- **Integration role**
  - Contract layer for all shared code that needs crypto primitives while preserving optional runtime linkage.
- **Risks / sharp edges**
  - Header is tightly coupled to exact symbol set loaded in `crypto-util.c`; drift causes runtime failures.
  - Extensive macro wrappers can obscure ownership and error semantics if not read carefully.
- **Study notes**
  - Cross-check each externally used `sym_*` symbol against `dlopen_libcrypto()` load list during refactors.

---

## `sources/base-system/systemd/src/shared/cryptsetup-fido2.c`

- **Purpose**
  - FIDO2-assisted LUKS unlock path: derive unlock key from token credential/salt, handle PIN/user presence/verification requirements, and auto-discover token metadata from LUKS2 JSON tokens.
- **Important symbols/configuration**
  - Entry points: `acquire_fido2_key()`, `acquire_fido2_key_auto()`.
  - Required flags handling: `Fido2EnrollFlags` (`PIN`, `UP`, `UV` variants and compatibility defaults).
  - PIN sources: `PIN` env var first, then `ask_password_auto()` prompt.
  - Default RP ID fallback: `"io.systemd.cryptsetup"`.
  - Return contract includes `-EAGAIN` for “device absent / wait and retry”.
- **Dependencies**
  - `libfido2-util`, `fido2-util`, `cryptsetup-util`, `sd-json`, ask-password and env helpers.
- **Integration role**
  - Bridges stored LUKS2 token JSON metadata (`systemd-fido2`) to runtime FIDO2 challenge operations for unlocking.
- **Risks / sharp edges**
  - User-interaction requirements conflict with headless mode unless env PIN is supplied.
  - Token metadata parsing is strict; malformed JSON fields hard-fail.
  - Device hotplug timing and UV blocking surface retry behavior (`-EAGAIN`) to callers.
- **Study notes**
  - Useful to trace preflight behavior in `fido2_use_hmac_hash()` call path to understand when PIN prompts are avoided.

---

## `sources/base-system/systemd/src/shared/cryptsetup-fido2.h`

- **Purpose**
  - Public API declarations for FIDO2-based key acquisition (direct + auto token discovery).
- **Important symbols/configuration**
  - Function signatures expose both file-backed salt input and pre-supplied `iovec` salt paths.
- **Dependencies**
  - Shared forward declarations (`crypt_device`, flags types).
- **Integration role**
  - Interface consumed by cryptsetup-related higher-level flows.
- **Risks / sharp edges**
  - API has many parameters; misuse risk is mostly at call-site assembly.
- **Study notes**
  - Match call sites against `acquire_fido2_key_auto()` when possible to reduce manual argument wiring errors.

---

## `sources/base-system/systemd/src/shared/cryptsetup-tpm2.c`

- **Purpose**
  - TPM2-assisted LUKS unlock and metadata discovery from `systemd-tpm2` LUKS2 JSON tokens.
- **Important symbols/configuration**
  - Entry points: `acquire_tpm2_key()`, `find_tpm2_auto_data()`.
  - PIN path (`get_pin()`): `PIN` env var or interactive prompt (`askpw_credential`, timeout).
  - Supports blob loading from key file/socket, optional PCR signature JSON, optional PCR lock policy (`TPM2_FLAGS_USE_PCRLOCK`), optional PIN salting via PBKDF2-SHA256.
  - Auto device discovery via `tpm2_find_device_auto()`; returns `-EAGAIN` if absent.
- **Dependencies**
  - `tpm2-util`, `cryptsetup-util`, `sd-json`, ask-password, file/random/env helpers.
- **Integration role**
  - Converts token metadata and runtime TPM state into unsealed key material for cryptsetup activation.
- **Risks / sharp edges**
  - Sensitive to PCR drift, TPM dictionary lockout (`-ENOLCK`), and key integrity mismatches (`-EREMOTE`).
  - Interactive PIN retry loop capped (5 attempts) with cache acceptance toggled off after first prompt.
  - Multi-source policy artifacts (file vs credentials) can complicate debugging.
- **Study notes**
  - Understand token parsing contract via `tpm2_parse_luks2_json()` and how `find_tpm2_auto_data()` filters by PCR mask.

---

## `sources/base-system/systemd/src/shared/cryptsetup-tpm2.h`

- **Purpose**
  - Public declarations for TPM2-based key acquisition and LUKS2 token auto-data discovery.
- **Important symbols/configuration**
  - Exposes full unseal parameter set, including PCR/public-key policy blobs, SRK, pcrlock data, and flags.
- **Dependencies**
  - `sys/uio.h`, shared forward types.
- **Integration role**
  - API boundary between higher-level cryptsetup orchestration and TPM2 implementation.
- **Risks / sharp edges**
  - Rich parameter surface requires strict caller discipline for coherent policy inputs.
- **Study notes**
  - Prefer using `find_tpm2_auto_data()` output directly as input to `acquire_tpm2_key()` for consistency.

---

## `sources/base-system/systemd/src/shared/cryptsetup-util.c`

- **Purpose**
  - Shared libcryptsetup integration utilities: dynamic symbol loading, logging bridge, PBKDF tuning, LUKS2 token JSON helpers, and volume-key identification helpers.
- **Important symbols/configuration**
  - `dlopen_cryptsetup()` loads `libcryptsetup.so.12` symbols and optional newer APIs.
  - Logging hookup: `cryptsetup_enable_logging()`, `cryptsetup_log_glue()`.
  - Token helpers: `cryptsetup_get_token_as_json()`, `cryptsetup_add_token_json()`, `cryptsetup_get_keyslot_from_token()`.
  - Key ID helpers: `cryptsetup_get_volume_key_prefix()`, `cryptsetup_get_volume_key_id()` (HMAC-SHA256 over structured prefix).
  - Env config: `SYSTEMD_CRYPTSETUP_TOKEN_PATH` for external token path.
- **Dependencies**
  - `sd-json`, dlfcn helpers, hash/HMAC utilities, parse/string helpers.
- **Integration role**
  - Foundational runtime glue for TPM2/FIDO2 cryptsetup modules and other disk-unlock code paths.
- **Risks / sharp edges**
  - Runtime symbol/version mismatch across libcryptsetup versions; optional symbols handled but still a compatibility hotspot.
  - Token JSON format assumptions (e.g., single-element `keyslots`) may reject third-party layouts.
- **Study notes**
  - Start debugging cryptsetup feature issues from `dlopen_cryptsetup()` and token parsing helpers before deeper TPM/FIDO layers.

