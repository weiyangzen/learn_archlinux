# Research: sources/base-system/systemd/src/shared/tpm2-util.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/systemd/src/shared/tpm2-util.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/systemd/src/shared/tpm2-util.c/chunk-735b07f32b29-00001-of-00002_research.md` |
| 2 | 262144-383945 | `Docs/researches/chunks/sources/base-system/systemd/src/shared/tpm2-util.c/chunk-735b07f32b29-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-735b07f32b29-00001-of-00002`

### `sources/base-system/systemd/src/shared/tpm2-util.c` (chunk 1/2)

**Purpose**
- Core TPM2 utility layer for systemd: dynamic TPM library loading, TPM context/session/handle lifecycle, capability discovery, PCR/policy digest math, key sealing/unsealing, NV index policy storage, and TPM/OpenSSL key conversions.
- Implements both online TPM command flows (`Esys_*`) and offline policy/blob calculations (marshal/hash/KDF paths) for compatibility and enrollment/recovery workflows.

**Important symbols and configuration**
- Build/runtime gates:
- `HAVE_TPM2`, `HAVE_OPENSSL`, `HAVE_TSS2_ESYS3`.
- Runtime `dlopen` of `libtss2-esys.so.0`, `libtss2-mu.so.0`, `libtss2-rc.so.0`, `libtss2-tcti-device.so.0`.
- `SYSTEMD_TPM2_DEVICE` controls TCTI selection; default fallback is `device:/dev/tpmrm0`.
- Key abstractions:
- `Tpm2Context` with cached capabilities (`algorithms`, `commands`, `ecc_curves`, `pcrs`), TCTI context/driver state.
- `Tpm2Handle` wrapper with cleanup policy (`flush` vs close semantics).
- Capability and support checks:
- `tpm2_cache_capabilities`, `tpm2_supports_alg/command/ecc_curve`, `tpm2_test_parms`.
- Requires AES+CFB support for encrypted sessions.
- PCR utilities:
- `TPMS/TPML_PCR_SELECTION` mask conversion/manipulation, validation/sorting of `Tpm2PCRValue`, string parse/format helpers.
- Policy construction:
- `tpm2_policy_*` + `tpm2_calculate_policy_*` for `AuthValue`, `PCR`, `OR`, `Authorize`, `AuthorizeNV`, `Signed`.
- Sealing paths:
- `tpm2_seal`, `tpm2_unseal`, plus generic `tpm2_seal_data`/`tpm2_unseal_data`.
- SRK management:
- `tpm2_get_srk`, `tpm2_get_or_create_srk`, template selection (`ECC` preferred over `RSA`).
- NV policy/pcrlock primitives:
- `tpm2_define_policy_nv_index`, `tpm2_write_policy_nv_index`, `tpm2_undefine_nv_index`, read/extend helpers.

**Dependencies**
- TPM stack: TSS2 ESYS/MU/RC APIs, TCTI modules, extensive marshalling/unmarshalling.
- systemd internals: logging, JSON, EFI var access, random/crypto helpers, iovec/string/memory utilities.
- OpenSSL (optional): HMAC/signature verification assist, PEM↔TPM key conversions, ECC/RSA operations, KDF wrappers.
- Kernel/firmware touchpoints:
- `/dev/tpmrm0`, EFI `LoaderTpm2ActivePcrBanks`, kernel RNG injection (`/run/systemd/tpm-rng-credited` guard file).

**Integration role**
- This file is the TPM backend used by higher-level systemd features for disk unlock enrollment and unlock execution (comments explicitly describe LUKS2 token sealing/unsealing flow).
- Bridges policy authoring, TPM object management, and persistent metadata serialization so other components can treat TPM-bound secrets as opaque blobs.

**Risks and sharp edges**
- Version/compatibility shims:
- Optional `Esys_TR_GetTpmHandle`; fallback behavior for older `tpm2-tss`.
- `HAVE_TSS2_ESYS3` hierarchy API differences.
- Known upstream issues worked around:
- Avoids `Esys_TR_Close()` due tpm2-tss handle refcount bug.
- Auth-value trailing-zero trimming workaround.
- Transient handle capability probing disabled due kernel RM mapping bug.
- Security degradation paths:
- May fall back to SHA1 PCR bank; logs `LOG_NOTICE`.
- If PCRs appear uninitialized (all `00`/`FF`), can proceed with effectively weak/unenforced PCR policy (explicit warning logs).
- Policy combinator limits:
- Signed-PCR policy and pcrlock policy combination explicitly unsupported in one policy.
- Robustness concerns:
- Heavy reliance on TPM vendor behavior and firmware correctness; many ENOTRECOVERABLE-style failures.
- Retry loops for PCR race (`TPM2_RC_PCR_CHANGED`) indicate real-time drift sensitivity during unseal.

**Study notes**
- This chunk ends mid-function (`tpm2_unseal_data`), so remaining cleanup/error paths and any later helpers are not visible yet.
- For follow-up review, track:
- Exact callers of `tpm2_seal`/`tpm2_unseal` and how error codes are surfaced to UX.
- Serialized blob/schema consumers (compatibility guarantees across versions).
- Security posture around SHA1 fallback and “PCR uninitialized but proceed” behavior.

### Chunk 2: `chunk-735b07f32b29-00002-of-00002`

## `sources/base-system/systemd/src/shared/tpm2-util.c` (chunk `735b07f32b29-00002-of-00002`)

- **Purpose**
  - Implements TPM2 utility logic for device discovery, PCR/NvPCR measurements, policy construction/validation, TPM-related JSON serialization (LUKS2 token + pcrlock), and support/capability probing.
  - This chunk is the “high-level orchestration + serialization” half of the file, bridging TPM operations with systemd state files, credentials, and boot-time policy inputs.

- **Important symbols/configuration**
  - Feature gates: `#if HAVE_TPM2`, `#if HAVE_OPENSSL`.
  - TPM device enumeration: `tpm2_list_devices()`, `tpm2_find_device_auto()`, `/sys/class/tpmrm`, `/dev/tpmrm*`.
  - Userspace measurement log: `tpm2_userspace_log_*()` with env overrides:
    - `SYSTEMD_MEASURE_LOG_USERSPACE` (default `/run/log/systemd/tpm2-measure.log`)
    - `SYSTEMD_MEASURE_LOG_FIRMWARE` (default `/sys/kernel/security/tpm0/binary_bios_measurements`)
  - Hash/asym/sym mappings: `tpm2_hash_alg_*`, `tpm2_asym_alg_*`, `tpm2_sym_*`.
  - NvPCR config model: `NvPCRData` loaded from `*.nvpcr` via `CONF_PATHS_NULSTR("nvpcr")`.
  - Anchor secret lifecycle: `tpm2_nvpcr_acquire_anchor_secret()`, copies across `/run/systemd/nvpcr`, `/var/lib/systemd/nvpcr`, and boot credentials.
  - PCR prediction/policy engine: `Tpm2PCRPrediction`, `tpm2_calculate_policy_super_pcr()`, `tpm2_policy_super_pcr()`.
  - pcrlock policy handling: `tpm2_pcrlock_policy_*()` from file or encrypted credentials.
  - LUKS2 token JSON helpers: `tpm2_make_luks2_json()`, `tpm2_parse_luks2_json()` with shard-aware fields (`tpm2-blob`, `tpm2-policy-hash`).
  - Utility parsing/helpers: `tpm2_parse_pcr_argument*()`, `tpm2_load_pcr_signature()`, `tpm2_load_pcr_public_key()`, `tpm2_util_pbkdf2_hmac_sha256()`.

- **Dependencies**
  - TPM stack via dynamic loading (`dlopen_tpm2*`, ESAPI calls like `Esys_PCR_Extend`, `Esys_NV_Extend`).
  - OpenSSL EVP/HMAC for digest/HMAC operations.
  - systemd core helpers: `sd-json`, `iovec`, locking/fsync/file-atomic writes, credential encrypt/decrypt, boot entry token, udev `sd_device`.
  - External state paths in `/run`, `/var/lib`, `/sys`, and encrypted system credential directory.

- **Integration role**
  - Acts as shared infrastructure for TPM-backed boot/unlock flows: measurements into PCR/NvPCR, persistence of anchor/material, and policy exchange formats consumed across boot stages.
  - Connects TPM state to systemd credential transport and LUKS2 metadata, enabling initrd↔userspace continuity.

- **Risks / edge cases**
  - Intentional best-effort behavior in some logging paths can hide audit gaps when log file operations fail.
  - NvPCR flow depends on anchor marker files under `/run/systemd/nvpcr`; lifecycle or early-boot ordering mistakes can block valid measurements.
  - Multi-device TPM environments return `ENOTUNIQ` in auto-detect path.
  - Policy variant scaling is capped (`>8` alternatives per PCR rejected).
  - `tpm2_util_pbkdf2_hmac_sha256()` is fixed-parameter/single-block (SHA256 dkLen only), so not a general PBKDF2 API.
  - Comment/code mismatch worth reviewing: anchor file open mode comment says restrictive `0600`, call uses `0644` in `tpm2_nvpcr_acquire_anchor_secret()`.

- **Study notes**
  - Cross-check chunk-1 for structure/type definitions and lower-level TPM helpers called here (`tpm2_define_nvpcr_nv_index`, `tpm2_extend_nvpcr_nv_index`, `tpm2_policy_*`).
  - Trace call sites of `tpm2_make_luks2_json()`/`tpm2_parse_luks2_json()` to understand on-disk token compatibility expectations.
  - Verify security rationale around anchor credential permissions and lock semantics in runtime vs persistent locations.
