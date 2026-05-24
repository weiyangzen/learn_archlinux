# Research: sources/security/openssl/providers/fips/include/fips/fipsindicator.h

Source group: `group-027039-65894cdefbad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/providers/fips/include/fips/fipsindicator.h`

**Purpose**
- Defines a reusable “FIPS approval indicator” mechanism for provider algorithm contexts.
- Tracks whether an operation remains FIPS-approved across multiple checks, with optional strict/tolerant overrides per check.
- Exposes helpers/macros so algorithm implementations can declare, initialize, set/get params, and mark unapproved status consistently.

**Important symbols and configuration**
- Check-slot IDs: `OSSL_FIPS_IND_SETTABLE0..7`, `OSSL_FIPS_IND_SETTABLE_MAX` (supports up to 8 configurable check points per ctx).
- Per-slot states:
  - `OSSL_FIPS_IND_STATE_UNKNOWN` (`-1`) initial/unset
  - `OSSL_FIPS_IND_STATE_STRICT` (`1`)
  - `OSSL_FIPS_IND_STATE_TOLERANT` (`0`)
- Core state type:
  - `OSSL_FIPS_IND { unsigned char approved; signed char settable[...] }`
- Main APIs:
  - lifecycle/state: `ossl_FIPS_IND_init`, `ossl_FIPS_IND_set_approved`, `ossl_FIPS_IND_copy`
  - override handling: `ossl_FIPS_IND_set_settable`, `ossl_FIPS_IND_get_settable`
  - failure path: `ossl_FIPS_IND_on_unapproved(...)`
  - param plumbing: `*_set_ctx_param*`, `*_get_ctx_param*`
  - notifier/callback: `ossl_FIPS_IND_callback(...)`
- Specialized checks:
  - RSA: `ossl_fips_ind_rsa_key_check`
  - EC (guarded by `!OPENSSL_NO_EC`): `ossl_fips_ind_ec_key_check`
  - digest exchange/sign checks: `ossl_fips_ind_digest_exch_check`, `ossl_fips_ind_digest_sign_check`
- Compile-time gating:
  - Under `FIPS_MODULE`: full implementation declarations/macros.
  - Otherwise: macros become no-ops / success stubs, allowing shared code to compile outside FIPS provider.

**Dependencies**
- OpenSSL core/provider types and params: `<openssl/core.h>`, `<openssl/indicator.h>`.
- Crypto key/digest types: `"crypto/types.h"`, `<openssl/ec.h>`.
- FIPS config IDs/policy linkage: `"fipscommon.h"`.

**Integration role**
- Intended to be embedded in each algorithm context via `OSSL_FIPS_IND_DECLARE`.
- Macros standardize usage in algorithm code:
  - init/reset (`OSSL_FIPS_IND_INIT`, `OSSL_FIPS_IND_SET_APPROVED`)
  - mark failures (`OSSL_FIPS_IND_ON_UNAPPROVED`)
  - expose settable/gettable params to provider dispatch tables
  - copy indicator state for ctx duplication paths.
- Centralizes policy behavior so multiple algorithms share consistent “approved indicator” semantics.

**Risks / pitfalls**
- ID coupling risk: `id` used in `ON_UNAPPROVED` must match param mapping macros; mismatch can apply wrong override.
- State latching behavior: once unapproved, remains unapproved until explicit reset; forgetting reset in reinit paths can leak prior state.
- Silent non-FIPS behavior: outside `FIPS_MODULE`, many checks/macros no-op, which can mask assumptions if code expects enforcement.
- Capacity bound: only 8 settable slots; complex alg contexts must map checks carefully.

**Study notes**
- This header encodes a policy pattern: “optimistically approved, then downgrade on failed checks”.
- Parameter-facing macros indicate this is part of OpenSSL provider `OSSL_PARAM` configuration/query flow.
- `config_id` threading into `on_unapproved` and digest-sign check suggests runtime policy knobs from FIPS config influence strict vs tolerant handling.

