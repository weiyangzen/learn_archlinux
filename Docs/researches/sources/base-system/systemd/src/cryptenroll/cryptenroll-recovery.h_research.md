# Research: sources/base-system/systemd/src/cryptenroll/cryptenroll-recovery.h

Source group: `group-008627-f051723ef0ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/cryptenroll/cryptenroll-fido2.c`
- **Purpose:** Implements FIDO2-based unlock (`load_volume_key_fido2`) and enrollment (`enroll_fido2`) for LUKS2.
- **Important symbols/config:** `HAVE_LIBFIDO2` compile gate; `Fido2EnrollFlags`; RP ID fixed to `io.systemd.cryptsetup`; optional `parameters_in_header`.
- **Dependencies:** `cryptsetup-*` wrappers, `fido2-util`/`libfido2-util`, JSON builder, ask-password API, base64 helpers.
- **Integration role:** Called from main flow to either derive volume key from token secret or add a new FIDO2-backed keyslot and token metadata.
- **Risks:** If header storage is disabled, user must preserve credential ID/salt externally; token JSON add failure after keyslot add has no local rollback; unlock path maps some token errors to retry-style `-EAGAIN`.
- **Study notes:** Secret is always base64-encoded before `sym_crypt_volume_key_get`/keyslot add for compatibility with homed/manual entry.

### `sources/base-system/systemd/src/cryptenroll/cryptenroll-fido2.h`
- **Purpose:** Public interface for FIDO2 unlock/enroll helpers.
- **Important symbols/config:** `load_volume_key_fido2(...)`, `enroll_fido2(...)`.
- **Dependencies:** `shared-forward.h` for opaque/shared types.
- **Integration role:** Included by `cryptenroll.c` orchestration layer.
- **Risks/study notes:** Thin declaration-only header; behavior/security details live in `.c`.

### `sources/base-system/systemd/src/cryptenroll/cryptenroll-list.c`
- **Purpose:** Lists active LUKS2 keyslots and inferred enrollment type.
- **Important symbols/config:** `struct keyslot_metadata`; token type mapping via `luks2_token_type_from_string`; conflict marker uses `POINTER_MAX`.
- **Dependencies:** libcryptsetup wrappers, sd-json parsing, table formatting.
- **Integration role:** Default action when no enroll/wipe operation is requested.
- **Risks:** Malformed token JSON degrades to warnings/partial output; slots referenced by multiple token types show as `conflict`.
- **Study notes:** “password” is inferred as active slot with no matching token metadata.

### `sources/base-system/systemd/src/cryptenroll/cryptenroll-list.h`
- **Purpose:** Declaration for listing routine.
- **Important symbols/config:** `int list_enrolled(struct crypt_device *cd);`
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Invoked from main `_ENROLL_TYPE_INVALID` path.
- **Risks/study notes:** No additional logic.

### `sources/base-system/systemd/src/cryptenroll/cryptenroll-password.c`
- **Purpose:** Password-based unlock and password enrollment.
- **Important symbols/config:** Env overrides `PASSWORD` and `NEWPASSWORD`; ask-password IDs `cryptenroll:*`; retry loops; quality check via `check_password_quality`.
- **Dependencies:** ask-password API, cryptsetup wrappers, env/string/strv utilities, password quality helper.
- **Integration role:** Default unlock mode; optional enrollment mode `--password`.
- **Risks:** Env-provided secrets are sensitive; quality failures are warnings (enrollment still proceeds); limited retry attempts.
- **Study notes:** On failed unlock attempts, cached passwords are disabled to force fresh input.

### `sources/base-system/systemd/src/cryptenroll/cryptenroll-password.h`
- **Purpose:** Password unlock/enroll API declarations.
- **Important symbols/config:** `load_volume_key_password(...)`, `enroll_password(...)`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Used by main CLI dispatcher.
- **Risks/study notes:** Declaration-only.

### `sources/base-system/systemd/src/cryptenroll/cryptenroll-pkcs11.c`
- **Purpose:** PKCS#11 enrollment into a new LUKS2 keyslot and token metadata.
- **Important symbols/config:** Compile gate `HAVE_P11KIT && HAVE_OPENSSL`; `uri_set_private_class()` normalizes URI class to private key.
- **Dependencies:** p11-kit URI helpers, OpenSSL EVP key handling, cryptsetup wrappers, JSON/base64 helpers, PKCS#11 utility layer.
- **Integration role:** `--pkcs11-token-uri` enrollment path in main tool.
- **Risks:** If token JSON write fails, created keyslot is not rolled back here; URI class rewriting is conditional and may leave original URI unchanged.
- **Study notes:** Stores `pkcs11-key` (saved key blob) plus URI in token JSON (`systemd-pkcs11`).

### `sources/base-system/systemd/src/cryptenroll/cryptenroll-pkcs11.h`
- **Purpose:** PKCS#11 enrollment API declaration.
- **Important symbols/config:** `int enroll_pkcs11(..., const char *uri);`
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Called by main enroll switch.
- **Risks/study notes:** Declaration-only.

### `sources/base-system/systemd/src/cryptenroll/cryptenroll-recovery.c`
- **Purpose:** Generates and enrolls a recovery key, prints it (and QR code), stores recovery token metadata.
- **Important symbols/config:** `make_recovery_key`, `print_qrcode`, JSON type `systemd-recovery`.
- **Dependencies:** cryptsetup wrappers, JSON helpers, ANSI/glyph output, recovery-key and QR utilities.
- **Integration role:** `--recovery-key` enrollment mode.
- **Risks:** Secret is intentionally displayed on terminal; capture/logging practices matter.
- **Study notes:** Has explicit rollback: destroys newly added keyslot if JSON token creation/storage fails.

### `sources/base-system/systemd/src/cryptenroll/cryptenroll-recovery.h`
- **Purpose:** Recovery enrollment declaration.
- **Important symbols/config:** `int enroll_recovery(...)`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Main enroll dispatcher.
- **Risks/study notes:** Declaration-only.

### `sources/base-system/systemd/src/cryptenroll/cryptenroll-tpm2.c`
- **Purpose:** TPM2-based unlock and enrollment with support for PCR policies, signed policies, PIN, and pcrlock.
- **Important symbols/config:** `HAVE_TPM2`; helpers `search_policy_hash`, `get_pin`; main APIs `load_volume_key_tpm2`, `enroll_tpm2`; `TPM2Flags`; optional sharded policy hashes (up to 2).
- **Dependencies:** TPM2 utility stack (`tpm2-util`, `cryptsetup-tpm2`), sd-json, ask-password/env/random/sha256/base64 helpers, cryptsetup wrappers.
- **Integration role:** Handles `--unlock-tpm2-device` and `--tpm2-*` enrollment flows; can signal old slot wipe for PIN update.
- **Risks:** High branch complexity; some failure paths after keyslot creation (e.g., token add failure) do not locally rollback; offline `device_key` mode cannot combine signed PCR + pcrlock policies.
- **Study notes:** Duplicate policy hash detection avoids redundant enrollments (except PIN refresh case); optional seal/unseal self-check validates policy correctness when enough runtime context exists.

### `sources/base-system/systemd/src/cryptenroll/cryptenroll-tpm2.h`
- **Purpose:** TPM2 unlock/enroll API declarations.
- **Important symbols/config:** Long `enroll_tpm2(...)` signature captures all TPM policy inputs and wipe hint out-param.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Main command dispatcher interface.
- **Risks/study notes:** Declaration-only; call sites must pass coherent policy args.

### `sources/base-system/systemd/src/cryptenroll/cryptenroll-wipe.c`
- **Purpose:** Slot/token removal engine supporting explicit indexes, scope-based wipe, and type-mask wipe.
- **Important symbols/config:** Helpers `find_all_slots`, `find_empty_passphrase_slots`, `find_slots_by_mask`, `find_slot_tokens`, `slots_remain`; public `wipe_slots(...)`.
- **Dependencies:** set/sort utilities, JSON parser, parse helpers, cryptsetup wrappers, shared enroll type mapping.
- **Integration role:** Used standalone (`--wipe-slot`) and post-enrollment cleanup (while protecting newly created slot via `except_slot`).
- **Risks:** Token/slot metadata inconsistencies can widen keep/wipe sets; destructive operations are best-effort with warning-on-failure; safety check blocks operations that would remove all valid slots.
- **Study notes:** “keep set wins” rule prevents wiping the newly enrolled slot when removing slots by type.

### `sources/base-system/systemd/src/cryptenroll/cryptenroll-wipe.h`
- **Purpose:** Wipe API declaration.
- **Important symbols/config:** `wipe_slots(...)` with explicit slots, scope, type bitmask, and exception slot.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Called from `cryptenroll.c`.
- **Risks/study notes:** Behavior semantics are in `.c`.

### `sources/base-system/systemd/src/cryptenroll/cryptenroll.c`
- **Purpose:** Main CLI/orchestration for `systemd-cryptenroll`: argument parsing, device selection, unlock, enrollment, listing, wiping.
- **Important symbols/config:** Global `arg_*` state; enums `EnrollType`/`UnlockType`/`WipeScope`; `parse_argv`, `prepare_luks`, `run`; string tables for enroll/token types.
- **Dependencies:** All feature modules (`*-password/fido2/pkcs11/recovery/tpm2/wipe/list`), cryptsetup dynamic loader, option parser, block device and TPM/FIDO/PKCS#11 discovery utilities.
- **Integration role:** Central control plane connecting user CLI intent to specialized enrollment/unlock backends.
- **Risks:** Large parser surface with many mutual exclusions; default-node heuristic depends on `/var` mapping to a LUKS2 DM device; wipe is refused without explicit target device for safety.
- **Study notes:** Refuses homed-managed LUKS2 volumes; does `mlockall` best-effort; for TPM2 PIN update flow it enrolls new slot then wipes old matching slot.

### `sources/base-system/systemd/src/cryptenroll/cryptenroll.h`
- **Purpose:** Shared enums and string-table declarations for cryptenroll operations.
- **Important symbols/config:** `EnrollType`, `UnlockType`, `WipeScope`; lookup declarations for `enroll_type` and `luks2_token_type`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Common type contract across parser, list, and wipe logic.
- **Risks/study notes:** `ENROLL_PASSWORD` intentionally has no LUKS2 token type mapping.

### `sources/base-system/systemd/src/cryptenroll/meson.build`
- **Purpose:** Build wiring for `systemd-cryptenroll`.
- **Important symbols/config:** Build only when `HAVE_LIBCRYPTSETUP=1`; source list includes all cryptenroll modules; dependency cflags include cryptsetup/fido2/openssl/p11kit.
- **Dependencies:** Meson configuration flags and shared executable template machinery.
- **Integration role:** Registers `systemd-cryptenroll` as public executable in systemd build.
- **Risks/study notes:** Feature code is runtime/compile-gated in C files, but binary inclusion itself is gated only by libcryptsetup presence.

