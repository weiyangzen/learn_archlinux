# Research: sources/base-system/systemd/src/cryptsetup/cryptsetup-tokens/cryptsetup-token-systemd-pkcs11.c

Source group: `group-008629-9b1b91eefc0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/cryptsetup/cryptsetup-tokens/cryptsetup-token-systemd-fido2.c`
- **Purpose**: libcryptsetup token plugin entrypoints for `systemd-fido2` (open/open_pin/dump/validate/version/free).
- **Important symbols/config**: `TOKEN_NAME`, `cryptsetup_token_open_pin()`, `cryptsetup_token_dump()`, `cryptsetup_token_validate()`. Uses optional JSON fields `fido2-rp`, `fido2-clientPin-required`, `fido2-up-required`, `fido2-uv-required`.
- **Dependencies**: `libcryptsetup` plugin ABI, `sd-json`, shared token utils, `luks2-fido2` acquisition/parser logic.
- **Integration role**: bridge between libcryptsetup callbacks and systemd FIDO2 key derivation (`acquire_luks2_key()`), including JSON validation before activation/dump paths.
- **Risks**: relies on assertions around token JSON retrieval; invalid runtime state may abort in debug builds. Validation is syntactic/type-level; deeper semantic mismatch is deferred to parse/acquire.
- **Study notes**: `usrptr` is treated as a device string (`const char *`) for FIDO2 acquisition; PIN normalization handles binary/trailing NUL input.

## FILE: `sources/base-system/systemd/src/cryptsetup/cryptsetup-tokens/cryptsetup-token-systemd-pkcs11.c`
- **Purpose**: libcryptsetup token plugin frontend for `systemd-pkcs11`.
- **Important symbols/config**: `cryptsetup_token_open_pin()` forwards JSON + PIN to `acquire_luks2_key()`. `validate()` enforces `pkcs11-uri` and `pkcs11-key`.
- **Dependencies**: `sd-json`, `pkcs11-util` (`pkcs11_uri_valid`), `luks2-pkcs11` backend.
- **Integration role**: enables cryptsetup activation via PKCS#11 token metadata in LUKS2 token JSON.
- **Risks**: URI validity is checked, but token availability/login behavior is deferred to backend callback flow; runtime failures happen post-validation.
- **Study notes**: supports both `open()` and `open_pin()`, with shared buffer-free callback contract from libcryptsetup.

## FILE: `sources/base-system/systemd/src/cryptsetup/cryptsetup-tokens/cryptsetup-token-systemd-tpm2.c`
- **Purpose**: libcryptsetup token plugin frontend for `systemd-tpm2`, including parse/decrypt, dump, and validation.
- **Important symbols/config**: `log_debug_open_error()`, `systemd_tpm2_plugin_params` handling via `usrptr`, `search_pcr_mask` filtering, base64 re-encoding of decrypted key for homed compatibility.
- **Dependencies**: `sd-json`, TPM helpers (`tpm2_parse_luks2_json`, `tpm2_*_to_string`, `acquire_luks2_key` in `luks2-tpm2.c`), token utility logging.
- **Integration role**: central adapter from LUKS2 token JSON to TPM2 unseal path, with optional caller-provided constraints (device/signature/pcrlock/search mask).
- **Risks**: complex JSON schema (arrays/scalars for blobs/policy hashes) increases edge-case surface; compatibility paths depend on strict error-code mapping.
- **Study notes**: validation enforces PCR array numeric range and optional algorithm-string correctness; `open_pin()` supports both interactive/systemd-driven and direct PIN flows via params.

## FILE: `sources/base-system/systemd/src/cryptsetup/cryptsetup-tokens/cryptsetup-token-util.c`
- **Purpose**: shared utility helpers for token modules.
- **Important symbols/config**: `crypt_dump_buffer_to_hex_string()`, `crypt_normalize_pin()`, uses `CRYPT_DUMP_LINE_SEP` line-break behavior.
- **Dependencies**: string helpers (`strextendf_with_separator`, `make_cstring`), alloc helpers.
- **Integration role**: provides consistent hex dump formatting and PIN normalization across FIDO2/TPM2/PKCS#11 plugins.
- **Risks**: repeated string extension in dump function may be costly for large buffers (likely acceptable for token payload sizes).
- **Study notes**: `MAKE_CSTRING_ALLOW_TRAILING_NUL` intentionally tolerates PIN payloads with terminal NUL.

## FILE: `sources/base-system/systemd/src/cryptsetup/cryptsetup-tokens/cryptsetup-token-util.h`
- **Purpose**: shared macros + function declarations for cryptsetup token modules.
- **Important symbols/config**: logging wrappers (`crypt_log_*`), errno-preserving `crypt_log_full_errno`, `CRYPT_DUMP_LINE_SEP`.
- **Dependencies**: dynamically-resolved `sym_crypt_logf` from cryptsetup util layer.
- **Integration role**: normalizes logging/error semantics across all token backends.
- **Risks**: macro-based logging can hide control-flow/side effects if misused; errno rewriting must remain carefully scoped.
- **Study notes**: returns negative errno consistently from logging helpers, matching systemd-style error propagation.

## FILE: `sources/base-system/systemd/src/cryptsetup/cryptsetup-tokens/cryptsetup-token.h`
- **Purpose**: public plugin ABI surface declarations expected by libcryptsetup token loader.
- **Important symbols/config**: required exported callbacks (`version/open/open_pin/dump/validate/buffer_free`).
- **Dependencies**: `struct crypt_device` forward declaration via shared headers.
- **Integration role**: contract header used by each token plugin implementation.
- **Risks**: ABI/signature drift would break plugin loading/runtime invocation.
- **Study notes**: mirrors libcryptsetup token plugin lifecycle (validate before use, open/open_pin during activation).

## FILE: `sources/base-system/systemd/src/cryptsetup/cryptsetup-tokens/cryptsetup-token.sym`
- **Purpose**: linker version script controlling exported plugin symbols.
- **Important symbols/config**: version node `CRYPTSETUP_TOKEN_1.0`; only callback symbols are global, everything else local.
- **Dependencies**: build/link stage of module targets.
- **Integration role**: enforces tight symbol surface for plugin compatibility and avoids leaking internal helpers.
- **Risks**: missing/renamed exports would cause runtime plugin load failures.
- **Study notes**: aligns with header ABI exactly; useful checkpoint when adding/removing callbacks.

## FILE: `sources/base-system/systemd/src/cryptsetup/cryptsetup-tokens/luks2-fido2.c`
- **Purpose**: FIDO2-specific LUKS2 JSON parsing and key acquisition.
- **Important symbols/config**: `acquire_luks2_key()`, `parse_luks2_fido2_data()`, flags fallback (`*_IF_NEEDED` / `UV_OMIT`) for older token formats.
- **Dependencies**: `sd-json`, `libfido2-util` (`fido2_use_hmac_hash`), base64 helpers, string vector PIN handling.
- **Integration role**: backend used by `cryptsetup-token-systemd-fido2.c` to convert token metadata + authenticator interaction into unlock passphrase.
- **Risks**: error remap `-ENOLCK -> -ENOANO` collapses distinction; malformed JSON fields produce unlock-time failures if validation bypassed.
- **Study notes**: returned passphrase is base64-encoded decrypted key for compatibility with other systemd components.

## FILE: `sources/base-system/systemd/src/cryptsetup/cryptsetup-tokens/luks2-fido2.h`
- **Purpose**: declarations for FIDO2 parse/acquire backend functions.
- **Important symbols/config**: acquire and parse signatures, `Fido2EnrollFlags` output.
- **Dependencies**: `libfido2-util.h`.
- **Integration role**: interface boundary between plugin callback layer and FIDO2 implementation.
- **Risks**: function-name overlap (`acquire_luks2_key`) with other backends requires per-module compile isolation.
- **Study notes**: parse function expects validated-ish JSON but still performs strict decoding checks.

## FILE: `sources/base-system/systemd/src/cryptsetup/cryptsetup-tokens/luks2-pkcs11.c`
- **Purpose**: PKCS#11-specific key unwrap flow from LUKS2 token metadata.
- **Important symbols/config**: callback-based token scan/login/decrypt (`luks2_pkcs11_callback`), dual modes `acquire_luks2_key_by_pin()` vs `acquire_luks2_key_systemd()`, JSON parser `parse_luks2_pkcs11_data()`.
- **Dependencies**: `p11-kit`, PKCS#11 helpers (`pkcs11_find_token`, login/decrypt helpers), `sd-json`, base64 conversion.
- **Integration role**: backend for plugin open path; converts encrypted key in token JSON into decrypted key via hardware token private key.
- **Risks**: PIN handling complexity (interactive callback vs direct PIN) can confuse callers; lockout/low-tries messaging depends on token flags freshness.
- **Study notes**: sensitive buffers are erased on cleanup; in systemd interactive mode, direct PIN argument is intentionally ignored with verbose log.

## FILE: `sources/base-system/systemd/src/cryptsetup/cryptsetup-tokens/luks2-pkcs11.h`
- **Purpose**: declarations for PKCS#11 parse/acquire backend.
- **Important symbols/config**: `acquire_luks2_key()` with `userdata` mode switch, `parse_luks2_pkcs11_data()`.
- **Dependencies**: shared forward declarations.
- **Integration role**: API used by `cryptsetup-token-systemd-pkcs11.c`.
- **Risks**: `userdata` is untyped `void *`; caller/callee must agree on struct layout/meaning.
- **Study notes**: password output contract matches libcryptsetup token callbacks (plus plugin buffer-free hook).

## FILE: `sources/base-system/systemd/src/cryptsetup/cryptsetup-tokens/luks2-tpm2.c`
- **Purpose**: TPM2-specific unseal backend for LUKS2 token data.
- **Important symbols/config**: `acquire_luks2_key()` handles auto TPM device discovery, optional PIN salting (`PBKDF2-HMAC-SHA256` + base64), optional PCR signature loading, optional pcrlock policy loading, then `tpm2_unseal()`.
- **Dependencies**: TPM2 utility stack, `ask-password-api` ecosystem, crypto helpers (`sha256`, base64), JSON variant for signature payload.
- **Integration role**: core TPM unseal engine called by token plugin frontend after JSON parsing.
- **Risks**: many environment-dependent failure modes (no TPM, bad PCR state, lockout, wrong PIN, missing pcrlock policy). Correct errno mapping is critical for caller UX/retry behavior.
- **Study notes**: returns `-EAGAIN` when TPM device absent (retry semantics), and maps TPM bad-PIN to `ENOANO` to match cryptsetup expectations.

## FILE: `sources/base-system/systemd/src/cryptsetup/cryptsetup-tokens/luks2-tpm2.h`
- **Purpose**: declaration of TPM2 backend acquire function.
- **Important symbols/config**: rich parameter set (PCR masks/bank, pubkey/signature, blobs/policy hashes, salt/SRK/PCRLock NV, flags).
- **Dependencies**: `tpm2-util.h` types (`TPM2Flags`, `iovec`).
- **Integration role**: strongly-typed boundary between token parser/frontend and TPM unseal backend.
- **Risks**: high-arity API is error-prone for call-site ordering; future schema evolution must preserve parameter consistency.
- **Study notes**: no parser API here; parsing is handled in token frontend via `tpm2_parse_luks2_json`.

## FILE: `sources/base-system/systemd/src/cryptsetup/cryptsetup-tokens/meson.build`
- **Purpose**: build wiring for shared token utility lib + three cryptsetup token plugin modules.
- **Important symbols/config**: `lib_cryptsetup_token_common` static lib; per-plugin source sets; shared `template` with version script and install path; feature conditions (`HAVE_*`).
- **Dependencies**: `libshared`, libcryptsetup cflags, plus backend-specific deps (`tpm2`, `libfido2`, `p11kit`).
- **Integration role**: controls whether each plugin is produced/installed and guarantees consistent export policy via `cryptsetup-token.sym`.
- **Risks**: feature-flag mismatch at build time can silently omit plugin availability at runtime.
- **Study notes**: module install target is `libcryptsetup_plugins_dir`; `install_rpath` set to `pkglibdir` to support runtime resolution.

