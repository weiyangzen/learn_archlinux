# Research: sources/security/openssl/providers/implementations/skeymgmt/generic.inc.in

Source group: `group-027059-0e7923b5380d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/providers/implementations/skeymgmt/aes_skmgmt.c`

- **Purpose**: Defines AES-specific `SKEYMGMT` provider hooks by reusing generic secret-key import/export logic and adding AES key-size/type validation.
- **Important symbols/configuration**:
  - `aes_import(...)`: wraps `generic_import`, then enforces AES lengths (`16/24/32` bytes), sets `aes->type = SKEY_TYPE_AES`.
  - `aes_export(...)`: verifies `aes->type == SKEY_TYPE_AES` before delegating to `generic_export`.
  - `ossl_aes_skeymgmt_functions[]`: OpenSSL dispatch table exposing `FREE`, `IMPORT`, `EXPORT`, and `IMP_SETTABLE_PARAMS`.
- **Dependencies**:
  - Local generic helpers from `prov/skeymgmt_lcl.h` (`generic_import`, `generic_export`, `generic_free`, settable params).
  - `PROV_SKEY` and key type constants from `internal/skey.h`.
  - Provider dispatch ABI from `<openssl/core_dispatch.h>`.
- **Integration role**: Algorithm-specialized layer on top of shared skey management; ensures AES keys entering provider pipeline are structurally valid for AES.
- **Risks/edge cases**:
  - Rejects non-standard AES lengths by returning `NULL` at import (expected, but caller must handle).
  - Export hard-fails (`0`) on type mismatch, so misuse across key types is blocked.
- **Study notes**: This file demonstrates OpenSSL’s “base generic + algorithm guardrails” pattern for provider keymgmt implementations.

## FILE: `sources/security/openssl/providers/implementations/skeymgmt/build.info`

- **Purpose**: Build wiring for skeymgmt sources across provider libraries (`default`, `fips`, conditionally `legacy`).
- **Important symbols/configuration**:
  - `$AES_GOAL=../../libdefault.a ../../libfips.a`
  - `$GENERIC_GOAL` includes `../../liblegacy.a` only when modules are enabled (`!$disabled{module}`).
  - Source mapping:
    - `SOURCE[$AES_GOAL]=aes_skmgmt.c`
    - `SOURCE[$GENERIC_GOAL]=generic.c`
- **Dependencies**: OpenSSL unified build system semantics (`IF[...]`, `SOURCE[...]`, goal vars).
- **Integration role**: Controls which providers receive AES-specific vs generic skeymgmt objects; explicitly keeps AES out of legacy while allowing generic code there when configured.
- **Risks/edge cases**:
  - Misconfigured goal lists could silently omit keymgmt from a provider archive.
  - Conditional legacy inclusion depends on module build mode; packaging differences may alter runtime algorithm availability.
- **Study notes**: Useful for tracing why a symbol exists in one provider binary but not another.

## FILE: `sources/security/openssl/providers/implementations/skeymgmt/generic.c`

- **Purpose**: Implements common secret-key management primitives (import/export/free + dispatch) for provider-side raw secret keys.
- **Important symbols/configuration**:
  - `generic_free(void *keydata)`: zeroizes secret bytes via `OPENSSL_clear_free`, then frees struct.
  - `generic_import(...)`:
    - Requires provider running: `ossl_prov_is_running()`.
    - Requires `OSSL_SKEYMGMT_SELECT_SECRET_KEY` in `selection`.
    - Decodes params via generated `generic_skey_import_decoder`.
    - Requires `raw_bytes` param present and `OSSL_PARAM_OCTET_STRING`.
    - Allocates `PROV_SKEY`, copies raw bytes, sets `type = SKEY_TYPE_GENERIC`.
  - `generic_imp_settable_params(...)`: returns `generic_skey_import_list` (generated param schema).
  - `generic_export(...)`:
    - Requires running provider, non-null key, and secret-key selection bit.
    - Emits `OSSL_SKEY_PARAM_RAW_BYTES` via callback.
  - `ossl_generic_skeymgmt_functions[]`: dispatch table for generic keymgmt.
- **Dependencies**:
  - Generated decoder/list from `providers/implementations/skeymgmt/generic.inc`.
  - Provider context extraction `PROV_LIBCTX_OF(provctx)`.
  - `PROV_SKEY` layout and skey param names/constants.
- **Integration role**: Base implementation reused directly (`ossl_generic_skeymgmt_functions`) and indirectly by algorithm-specific wrappers (like AES).
- **Risks/edge cases**:
  - No algorithm-specific key-size checks here by design; callers/wrappers must enforce constraints.
  - Imports any octet-string size, so oversized secrets depend on upper-layer policy.
  - Export relies on callback behavior; failed/misbehaving callbacks propagate as export failure.
- **Study notes**: Core security-relevant behavior is memory ownership and zeroization discipline; algorithm correctness is intentionally deferred to specialized wrappers.

## FILE: `sources/security/openssl/providers/implementations/skeymgmt/generic.inc.in`

- **Purpose**: Template input used to generate decoder boilerplate (`generic.inc`) for generic skey import params.
- **Important symbols/configuration**:
  - Uses `OpenSSL::paramnames` helper `produce_param_decoder`.
  - Declares decoder `generic_skey_import` with one field:
    - `OSSL_SKEY_PARAM_RAW_BYTES` → struct member `raw_bytes` of type `octet_string`.
- **Dependencies**:
  - OpenSSL Perl-based codegen pipeline.
  - Consumed by `generic.c` via generated include `generic.inc`.
- **Integration role**: Defines authoritative import parameter schema used by `generic_import` and `generic_imp_settable_params`.
- **Risks/edge cases**:
  - Drift between template and consuming C code can break decode assumptions.
  - Build/codegen failures could remove required generated symbols (`generic_skey_import_decoder`, param list).
- **Study notes**: When tracing parameter handling bugs, inspect generated `generic.inc` output alongside this template.

