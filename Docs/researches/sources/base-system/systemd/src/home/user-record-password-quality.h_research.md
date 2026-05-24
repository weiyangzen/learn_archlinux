# Research: sources/base-system/systemd/src/home/user-record-password-quality.h

Source group: `group-008650-6830dbf9a4dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/home/homework.c`
- **Purpose:** Main implementation of `systemd-homework` worker verbs (`activate`, `deactivate`, `create`, `update`, `resize`, `passwd`, `lock`, etc.) for homed-managed home areas.
- **Important symbols/configuration:**
  - `user_record_authenticate()` handles multi-source auth: plaintext password, recovery key, cached PKCS#11/FIDO2 secrets, live token flows, and keyring volume-key shortcut.
  - `BAD_PASSWORD_DELAY_USEC` enforces minimum/multiples-of-3s response delay on bad password/recovery-key results.
  - Identity lifecycle: `read_identity_file()`, `write_identity_file()`, `home_load_embedded_identity()`, `home_store_embedded_identity()`, `home_extend_embedded_identity()`.
  - Setup/teardown orchestration: `home_setup()`, `home_setup_done()`, `home_setup_undo_mount()`, `home_setup_undo_dm()`.
  - Verb dispatcher in `run()`, with JSON input parsing and optional internal blob-FD map extraction.
- **Dependencies:** Heavy coupling to backend helpers (`homework-luks/fscrypt/cifs/directory/mount/blob/password-cache/pkcs11/fido2`) plus JSON (`sd-json`), bus helpers, keyring, loop/dm/cryptsetup, filesystem utilities.
- **Integration role:** Acts as privileged execution backend called by `systemd-homed`; maps low-level failures to stable errno semantics that homed translates into D-Bus errors.
- **Risks:**
  - High control-flow complexity and errno-overloading for state machine behavior.
  - Authentication bypass path via keyring volume key when secret is blank (intentional but security-sensitive).
  - Offline update mode (`SYSTEMD_HOMEWORK_UPDATE_OFFLINE`) skips embedded sync/auth steps.
  - Many cleanup branches; correctness depends on `home_setup_done()` always running.
- **Study notes:** Track the three-record reconciliation model (host/header/embedded) and when `strict_verify` is relaxed vs required.

## FILE: `sources/base-system/systemd/src/home/homework.h`
- **Purpose:** Shared interface/state for homework operations.
- **Important symbols/configuration:**
  - `HomeSetup` holds transient activation context (loop/dm/fds/UUIDs/volume key/flags/temp paths).
  - `HOME_SETUP_INIT` sets safe invalid defaults (`root_fd`, `image_fd`, `key_serial`, partition fields).
  - `HomeSetupFlags` controls behavior (already-active path, CIFS mkdir, resize policy flags).
  - `HOME_RUNTIME_WORK_DIR` is staging mount path `/run/systemd/user-home-mount`.
- **Dependencies:** Pulls fscrypt, keyctl, id128, user-record utility types.
- **Integration role:** Contract used across `homework-*.c` modules for consistent setup/teardown.
- **Risks:** Bitfield flags are easy to misuse if not reset; wrong lifecycle ordering can leak mapped devices or mounts.
- **Study notes:** Read alongside `home_setup_done()` to understand ownership and cleanup responsibilities.

## FILE: `sources/base-system/systemd/src/home/meson.build`
- **Purpose:** Build wiring for homed components, helper binaries, PAM module, tests, and installed policy/service files.
- **Important symbols/configuration:**
  - Guarded by `ENABLE_HOMED`.
  - Defines sources for `systemd-homed`, `systemd-homework`, `homectl`, `pam_systemd_home`.
  - `systemd-homework` links shared objects from `systemd-homed` and depends on `blkid/fdisk/openssl/p11kit`.
  - Generates `homed-gperf.c` from `homed-gperf.gperf`.
- **Dependencies:** Meson templates (`libexec_template`, `pam_template`, etc.), feature dependencies (`HAVE_PAM`, crypto/token libs).
- **Integration role:** Encodes packaging/install surface (D-Bus policy, service, polkit, fallback-shell symlink).
- **Risks:** Feature toggles can silently change auth/token capabilities; source/object sharing means ABI/internal coupling.
- **Study notes:** Good map of component boundaries before diving into runtime code.

## FILE: `sources/base-system/systemd/src/home/org.freedesktop.home1.conf`
- **Purpose:** D-Bus daemon policy for bus name `org.freedesktop.home1`.
- **Important symbols/configuration:**
  - Root can own/send/receive unrestricted for this service.
  - Default policy denies sends, then allowlists introspection/properties and specific Manager/Home methods.
- **Dependencies:** D-Bus policy engine.
- **Integration role:** First-line IPC access control for homed API surface.
- **Risks:** Large allowlist; additions/removals must stay aligned with actual API and security expectations.
- **Study notes:** Compare method allowlist with homed bus interface implementation for drift detection.

## FILE: `sources/base-system/systemd/src/home/org.freedesktop.home1.policy`
- **Purpose:** Polkit authorization policy for privileged homed actions.
- **Important symbols/configuration:**
  - Action IDs for create/remove/authenticate/update/resize/passwd/activate/signing-key management.
  - Most defaults are `auth_admin_keep`; notable exception: `update-home-by-owner` has `allow_active=yes`.
- **Dependencies:** polkit agent/rules infrastructure.
- **Integration role:** Runtime authorization layer beyond D-Bus message permissioning.
- **Risks:** Misconfigured defaults can broaden who can mutate homes.
- **Study notes:** Track action IDs against bus method handlers to ensure consistent privilege checks.

## FILE: `sources/base-system/systemd/src/home/org.freedesktop.home1.service`
- **Purpose:** D-Bus service activation descriptor for `org.freedesktop.home1`.
- **Important symbols/configuration:**
  - `Exec=/bin/false` with `SystemdService=dbus-org.freedesktop.home1.service` delegates actual activation to systemd unit.
  - Runs as `User=root`.
- **Dependencies:** D-Bus activation + systemd service aliasing.
- **Integration role:** Bridges bus-name requests to systemd-managed daemon startup.
- **Risks:** If unit aliasing breaks, bus activation fails even though policy is correct.
- **Study notes:** Minimal file; operational behavior mostly defined in the corresponding systemd unit.

## FILE: `sources/base-system/systemd/src/home/pam_systemd_home.c`
- **Purpose:** PAM module integrating login/session/password flows with systemd-homed.
- **Important symbols/configuration:**
  - `AcquireHomeFlags` (`MUST_AUTHENTICATE`, `PLEASE_SUSPEND`, `REF_ANYWAY`) control acquisition strategy.
  - `acquire_home()` loop tries `RefHome`/`AcquireHome`/`RefHomeUnrestricted` with adaptive prompting and retry.
  - `handle_generic_user_record_error()` maps homed D-Bus errors to PAM prompts/actions (password, recovery key, token PIN, token presence/verification).
  - Exports standard PAM entrypoints (`pam_sm_authenticate`, `open_session`, `close_session`, `acct_mgmt`, `chauthtok`).
- **Dependencies:** PAM APIs, sd-bus, homed bus contract/errors, user-record helpers, i18n.
- **Integration role:** Frontline UX/flow controller for homed-backed accounts in SSH/TTY/display-manager contexts.
- **Risks:**
  - Complex prompt/error loop; fragile in non-interactive PAM stacks.
  - Caching in PAM data requires careful keying by username to avoid cross-user bleed.
  - Fallback-shell path (`ACQUIRE_REF_ANYWAY`) intentionally permits incomplete session state.
- **Study notes:** Follow data keys (`systemd-home-user-record-*`, `systemd-home-fd-*`) and retry semantics; this explains many field reports.

## FILE: `sources/base-system/systemd/src/home/pam_systemd_home.sym`
- **Purpose:** Linker version script for PAM module symbol export control.
- **Important symbols/configuration:** Exports only PAM entrypoints; everything else local.
- **Dependencies:** Linker symbol versioning support.
- **Integration role:** Prevents accidental ABI/symbol leakage from module internals.
- **Risks:** Missing export breaks PAM loading; extra exports increase ABI surface.
- **Study notes:** Simple but critical for module correctness.

## FILE: `sources/base-system/systemd/src/home/test-homectl-prompts.c`
- **Purpose:** Manual test utility for homectl prompt helpers (`prompt_groups`, `prompt_shell`).
- **Important symbols/configuration:** Verb-dispatch mini CLI (`groups`, `shell`) plus shared option/help table rendering.
- **Dependencies:** homectl prompt helper code, table/help/verbs test infra.
- **Integration role:** Isolated interactive validation for prompt logic outside full homectl flow.
- **Risks:** Manual test (`type: manual`) so regressions may slip without explicit execution.
- **Study notes:** Useful for quick UX checks when editing prompt behavior.

## FILE: `sources/base-system/systemd/src/home/test-homed-regression-31896.c`
- **Purpose:** Regression test for PR #31896 crash/no-reply scenario.
- **Important symbols/configuration:** Calls `RefHomeUnrestricted`, fires async `AuthenticateHome`, then `ReleaseHome`; asserts no `SD_BUS_ERROR_NO_REPLY`.
- **Dependencies:** system bus availability, homed manager interface, test harness.
- **Integration role:** Protects asynchronous bus interaction stability during release while auth is in flight.
- **Risks:** Environment-dependent (requires homed/test setup) and marked manual in build config.
- **Study notes:** Good reference for expected behavior around concurrent auth/release operations.

## FILE: `sources/base-system/systemd/src/home/user-record-password-quality.c`
- **Purpose:** Password quality gate for user-record updates.
- **Important symbols/configuration:**
  - Compiled only with `HAVE_PASSWDQC || HAVE_PWQUALITY`.
  - `user_record_check_password_quality()` evaluates each new password against old-password candidates to run quality checks with context.
  - On weak password, sets `BUS_ERROR_LOW_PASSWORD_QUALITY`.
- **Dependencies:** password-quality backend, password hash test helpers, sd-bus error reporting.
- **Integration role:** Enforces policy before accepting new credentials in homed workflows.
- **Risks:** Multi-password semantics are subtle; classification of old/new passwords depends on hashed set matching.
- **Study notes:** If quality checks appear skipped, check build-time feature macros first.

## FILE: `sources/base-system/systemd/src/home/user-record-password-quality.h`
- **Purpose:** Public declaration for password-quality check function.
- **Important symbols/configuration:** `user_record_check_password_quality(UserRecord*, UserRecord*, sd_bus_error*)`.
- **Dependencies:** shared forward declarations/types.
- **Integration role:** Small interface seam between homed logic and optional quality enforcement unit.
- **Risks:** None beyond ABI mismatch if signature changes.
- **Study notes:** Header is minimal; behavior lives entirely in `.c`.

## FILE: `sources/base-system/systemd/src/home/user-record-sign.c`
- **Purpose:** Sign/verify user-record JSON payloads.
- **Important symbols/configuration:**
  - `user_record_signable_json()` clones and strips non-signable fields (secret/binding/status/signature), normalizes JSON.
  - `user_record_sign()` signs canonical text and writes `signature` array entries `{data,key}`.
  - `user_record_verify()` checks signatures against provided public key and returns nuanced status (`SIGNED_EXCLUSIVE`, `SIGNED`, `FOREIGN`, `UNSIGNED`).
- **Dependencies:** OpenSSL EVP, digest/sign helpers, JSON variant manipulation, user-record clone/load.
- **Integration role:** Trust/integrity layer for record distribution and validation.
- **Risks:** Canonicalization stability is security-critical; signature status semantics must be interpreted correctly by callers.
- **Study notes:** Focus on exactly which fields are excluded before signing; that defines trust domain.

## FILE: `sources/base-system/systemd/src/home/user-record-sign.h`
- **Purpose:** Signature API and verification status constants.
- **Important symbols/configuration:** `user_record_sign`, `user_record_verify`, `user_record_has_signature`, and enum return values.
- **Dependencies:** shared crypto/user-record forward types.
- **Integration role:** Common contract for signing-aware components.
- **Risks:** Caller misuse of status enum (e.g., treating `SIGNED` and `SIGNED_EXCLUSIVE` as equivalent without policy intent).
- **Study notes:** Pair with `.c` for meaning of each status branch.

## FILE: `sources/base-system/systemd/src/home/user-record-util.c`
- **Purpose:** Core mutators/validators/helpers for `UserRecord`/`GroupRecord` lifecycle and policy state.
- **Important symbols/configuration:**
  - Synthesis: `user_record_synthesize()`, `group_record_synthesize()`.
  - Identity merge logic: `user_record_reconcile()` (host vs embedded, timestamp and compatibility rules).
  - Binding/per-machine mutation: `user_record_add_binding()`, `user_record_set_disk_size()`, `user_record_set_rebalance_weight()`.
  - Presence checks: `user_record_test_home_directory*()`, `user_record_test_image_path*()`.
  - Secret handling: set password/PIN and token permission flags, merge secret records.
  - Auth/account telemetry: good/bad auth counters, rate-limit tracking.
  - Blob manifest integrity: `user_record_ensure_blob_manifest()` computes SHA-256 and enforces key-set parity.
- **Dependencies:** sd-json/sd-bus, filesystem/stat/xattr, crypt/recovery-key helpers, hashmap/sha256/time/id128.
- **Integration role:** Shared policy+data plane used by homed daemon, homework worker, and PAM-adjacent flows.
- **Risks:**
  - Many in-place JSON edits with mask bookkeeping; drift between JSON and cached struct fields is a key hazard.
  - Reconcile modes (`REQUIRE_NEWER`, etc.) materially affect update acceptance/rejection.
  - Blob manifest creation enforces size/hash invariants; partial failures return filename pointer into caller-owned map.
- **Study notes:** Read with `user-record.h` field masks to understand which sections are authoritative at each stage.

## FILE: `sources/base-system/systemd/src/home/user-record-util.h`
- **Purpose:** Public declarations/enums/constants for user-record utility layer.
- **Important symbols/configuration:**
  - Internal JSON field name `HOMEWORK_BLOB_FDMAP_FIELD` (intentionally namespaced/snake_case).
  - `UserReconcileMode` and reconcile result enums.
  - `USER_TEST_*` probe result enums for home/image checks.
  - Function surface for synthesis, validation, secret mutation, auth counters, rebalance, blob manifest.
- **Dependencies:** shared forward types.
- **Integration role:** Central contract consumed across homed/homework/pam codepaths.
- **Risks:** Wide API; enum/contract changes have cross-module impact.
- **Study notes:** Keep this header as reference map when tracing call chains in `homework.c` and `homed-*`.

