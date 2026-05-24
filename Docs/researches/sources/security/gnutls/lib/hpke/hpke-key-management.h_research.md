# Research: sources/security/gnutls/lib/hpke/hpke-key-management.h

Source group: `group-026658-7f4efdee221a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnutls/lib/hpke/Makefile.am`
- **Purpose:** Defines Automake build rules for the internal HPKE sub-library (`libgnutls_hpke.la`).
- **Important config/symbols:** `ENABLE_HPKE` gates full implementation sources; `ENABLE_MINITASN1` adds extra include path; `noinst_LTLIBRARIES` means not installed as standalone artifact.
- **Dependencies:** Pulls shared flags from `lib/common.mk`; includes GnuTLS internal headers and `gl` support dirs.
- **Integration role:** Always compiles `hpke-api.c`; conditionally compiles core HPKE engine/helpers when HPKE feature is enabled.
- **Risks/study notes:** Dual include entries for `../../gl` appear redundant; build gating implies API symbols may exist even when implementation is disabled (handled by stubs).

## `sources/security/gnutls/lib/hpke/hpke-api.c`
- **Purpose:** Public HPKE API entrypoints and docs; provides fallback stub behavior.
- **Important symbols/configuration:** Under `ENABLE_HPKE`, macro-renames public symbols to internal (`gnutls_hpke_init` -> `_gnutls_hpke_init`) to avoid symbol clashes with real implementation in `hpke.c`.
- **Dependencies:** `<gnutls/hpke.h>`, `gnutls_int.h`, compile-time `config.h`.
- **Integration role:** In non-HPKE builds, every API returns `GNUTLS_E_UNIMPLEMENTED_FEATURE`; in HPKE builds, renamed bindings allow coexistence/selection of implementation path.
- **Risks/study notes:** This file is intentionally non-functional at runtime; behavior depends entirely on build configuration and link symbol mapping correctness.

## `sources/security/gnutls/lib/hpke/hpke-builders.c`
- **Purpose:** Constructs HPKE-labeled byte strings used by KDF/extract/expand and schedule logic.
- **Important symbols/configuration:** Label constants (`"HPKE-v1"`, `"eae_prk"`, `"shared_secret"`); builders for `suite_id`, `expand_info`, `key_schedule_context`, `ikm/info` labels.
- **Dependencies:** `hpke-builders.h`, `num.h` (`_gnutls_write_uint16`), `memcpy`.
- **Integration role:** Shared serialization layer used by HKDF/key-management/core schedule paths to match RFC-style HPKE transcript formatting.
- **Risks/study notes:** No internal bounds checks in `append_*`; callers must provision correctly sized buffers. Endianness handling is explicit and important for interoperability.

## `sources/security/gnutls/lib/hpke/hpke-builders.h`
- **Purpose:** Internal interface for HPKE byte-label/suite-id builders.
- **Important symbols/configuration:** Declares all `_gnutls_hpke_build_*` helpers; include guard `HPKE_BUILDERS_HELPER_H`.
- **Dependencies:** `gnutls/gnutls.h`, `stdint.h`, optional `config.h`.
- **Integration role:** Contract shared by `hpke.c`, `hpke-hkdf.c`, and key management.
- **Risks/study notes:** API assumes mutable destination buffers are preallocated by caller with correct max sizes.

## `sources/security/gnutls/lib/hpke/hpke-hkdf.c`
- **Purpose:** Implements HPKE “labeled extract” helper over GnuTLS HKDF.
- **Important symbols/configuration:** `HPKE_MAX_EXTRACT_KEY_SIZE` (94) temp buffer; `_gnutls_hpke_labeled_extract`.
- **Dependencies:** `hpke-hkdf.h`, `hpke-builders.h`, `errors.h`, `<gnutls/crypto.h>`.
- **Integration role:** Used by schedule and deterministic key derivation to enforce HPKE domain separation (`HPKE-v1 || suite_id || label || ikm`).
- **Risks/study notes:** Fixed max extract buffer depends on bounded input sizes; if upstream limits change, this constant must be revalidated.

## `sources/security/gnutls/lib/hpke/hpke-hkdf.h`
- **Purpose:** Declares internal labeled-extract function.
- **Important symbols/configuration:** `_gnutls_hpke_labeled_extract(...)`; include guard `HPKE_HKDF_HELPER_H`.
- **Dependencies:** `gnutls/gnutls.h`, optional `config.h`.
- **Integration role:** Lightweight abstraction so HPKE core/key-management can share one labeled extract path.
- **Risks/study notes:** Output buffer ownership/lifetime is caller-managed; caller must size `out->data` for selected MAC length.

## `sources/security/gnutls/lib/hpke/hpke-key-management.c`
- **Purpose:** HPKE key conversion, deterministic key derivation from IKM, and ephemeral keypair generation.
- **Important symbols/configuration:** Curve order constants (`p256_order`, `p384_order`, `p521_order`); clamping for X25519/X448; max sizes (`GNUTLS_HPKE_MAX_RAW_KEY_COORDINATE_SIZE`, `GNUTLS_HPKE_MAX_MONTGOMERY_KEY_SIZE`).
- **Dependencies:** `hpke-params/builders/hkdf`, `gnutls_int.h`, `abstract_int.h`, `ecc.h`, `errors.h`, GnuTLS pub/priv key APIs.
- **Integration role:** Supplies core `hpke.c` with key serialization/deserialization and deterministic/ephemeral DHKEM key generation.
- **Risks/study notes:**
  - `prime_curve_keypair_from_raw_privkey()` may return uninitialized `ret` if all 256 candidates fail (no explicit terminal error set).
  - Uses `memcmp` for scalar/order comparison (not constant-time); likely acceptable for public derivation flow but worth security review.
  - Careful zeroization of stack secrets is present and generally good.

## `sources/security/gnutls/lib/hpke/hpke-key-management.h`
- **Purpose:** Internal key-management API and HPKE size constants.
- **Important symbols/configuration:** `HPKE_MAX_DHKEM_PUBKEY_SIZE`, `HPKE_MAX_HASH_SIZE`, `HPKE_SUITE_ID_SIZE`, `HPKE_MAX_LABELED_EXPAND_INFO_SIZE`; conversion/generation function declarations.
- **Dependencies:** `gnutls/hpke.h`, optional `config.h`.
- **Integration role:** Shared contract between HPKE core and key-management implementation.
- **Risks/study notes:** Constants drive stack-buffer sizing across files; any KEM/cipher-suite expansion must update these limits consistently.

## `sources/security/gnutls/lib/hpke/hpke-params.c`
- **Purpose:** Maps HPKE enums to concrete GnuTLS curve/PK/MAC/cipher algorithms and validates DHKEM type.
- **Important symbols/configuration:** `_gnutls_is_kem_dh`, `_gnutls_hpke_kem_to_curve`, `_gnutls_hpke_get_kem_associated_pk_algorithm`, `_gnutls_hpke_kdf_to_mac`, `_gnutls_hpke_kem_to_mac`, `_gnutls_hpke_aead_to_cipher`.
- **Dependencies:** `hpke-params.h`, GnuTLS enum definitions.
- **Integration role:** Central translation layer used by HPKE validation, KDF choice, and AEAD setup.
- **Risks/study notes:** Unknown values map to `*_UNKNOWN`/invalid enums; callers must check and propagate errors (most do).

## `sources/security/gnutls/lib/hpke/hpke-params.h`
- **Purpose:** Header for HPKE parameter mapping/validation helpers.
- **Important symbols/configuration:** Declarations for enum mapping helpers; include guard `HPKE_PARAMS_HELPER_H`.
- **Dependencies:** `"gnutls/hpke.h"`, optional `config.h`.
- **Integration role:** Shared internal API consumed by HPKE core and key-management.
- **Risks/study notes:** Thin header; correctness is in caller-side error handling after mapping.

## `sources/security/gnutls/lib/hpke/hpke.c`
- **Purpose:** Main HPKE implementation: context lifecycle, encapsulation/decapsulation, schedule derivation, AEAD seal/open, exporter secret, deterministic `ikme` hook.
- **Important symbols/configuration:**
  - `struct gnutls_hpke_context_st` holds mode/role/suite, derived keying material (`key`, `base_nonce`, `exporter_secret`), `seq`, optional `ikme`.
  - Size limits such as `HPKE_MAX_PARAMETER_SIZE` (66), `HPKE_PSK_MIN_SIZE` (32), nonce/key-schedule buffer bounds.
  - Test hooks: `_gnutls_hpke_get_seq`, `_gnutls_hpke_set_ikme`.
- **Dependencies:** Internal helpers (`hpke-params`, `hpke-builders`, `hpke-key-management`, `hpke-hkdf`), GnuTLS HKDF/AEAD/key APIs, `errors.h`.
- **Integration role:** Orchestrates complete HPKE flow; currently DHKEM-only (`TODO` for ML-KEM branches).
- **Risks/study notes:**
  - In error paths, calls like `zeroize_key(shared_secret, shared_secret->size)` pass `gnutls_datum_t*` instead of `shared_secret->data` (likely bug in two places).
  - `schedule()` returns success before `cleanup`, so temporary stack buffers are not zeroized on success; sensitive-material hygiene may be incomplete.
  - `gnutls_hpke_init()` does not validate enum combinations upfront; invalid suites fail later.
  - Replay/state safety relies on monotonic `seq` and caller discipline (single init + single encap/decap before seal/open loops).

