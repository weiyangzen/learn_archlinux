# Research: sources/base-system/systemd/test/fuzz/fuzz-user-record/crash-empty-image-path.json

Source group: `group-008938-f937ae05d028`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `auth-fido2.json`
- **Purpose:** Fuzz seed for FIDO2-backed authentication in a regular LUKS user record.
- **Important symbols/config:** `fido2HmacCredential[]`, `privileged.fido2HmacSalt[]` (`credential`, `salt`, `hashedPassword`, `up/uv/clientPin`), and `secret` toggles for presence/verification plus `tokenPin`.
- **Dependencies/integration:** Exercises parsing/linking between public credential IDs and privileged per-credential salt/hash metadata.
- **Risks:** Credential-to-salt mismatch, boolean policy conflicts (`uv` vs permitted flags), and accidental secret handling in logs.
- **Study notes:** Verify one-to-one mapping behavior when multiple credentials are present and when flags differ across entries.

### `auth-pkcs11.json`
- **Purpose:** Seed for PKCS#11 token authentication paths.
- **Important symbols/config:** `pkcs11TokenUri[]`, `privileged.pkcs11EncryptedKey[]` (`uri`, `data`, `hashedPassword`), `secret.tokenPin`, `pkcs11ProtectedAuthenticationPathPermitted`.
- **Dependencies/integration:** URI strings should correlate between top-level token list and privileged encrypted-key entries.
- **Risks:** URI normalization/escaping bugs, malformed base64 `data`, and protected-path policy misinterpretation.
- **Study notes:** Check behavior with multiple tokens and mixed token models (emulated + YubiKey-like URIs).

### `auth-recovery.json`
- **Purpose:** Seed for recovery-key authentication plus normal password hash.
- **Important symbols/config:** `recoveryKeyType[]`, `privileged.hashedPassword[]`, `privileged.recoveryKey[]` (`type`, `hashedPassword`).
- **Dependencies/integration:** Recovery key `type` should align with declared `recoveryKeyType`.
- **Risks:** Duplicate type handling, fallback precedence between main password and recovery hashes.
- **Study notes:** Useful for testing multi-recovery-key iteration and type validation consistency.

### `auto-resize-grow.json`
- **Purpose:** Tests auto-resize mode limited to growth.
- **Important symbols/config:** `diskSize`, `autoResizeMode: "grow"`, `rebalanceWeight: true` (boolean variant).
- **Dependencies/integration:** Interacts with storage sizing logic for LUKS images.
- **Risks:** Type ambiguity (`rebalanceWeight` appears numeric elsewhere), mode-specific boundary behavior.
- **Study notes:** Compare parser behavior against numeric `rebalanceWeight` samples.

### `auto-resize-modes.json`
- **Purpose:** Seed for full `shrink-and-grow` resize mode.
- **Important symbols/config:** `autoResizeMode: "shrink-and-grow"`, `rebalanceWeight: 100`, fixed `diskSize`.
- **Dependencies/integration:** Exercises enum parsing and scheduler/weight ingestion.
- **Risks:** Enum handling regressions and range checks for weight values.
- **Study notes:** Baseline positive case for resize+rebalance path.

### `auto-resize-off.json`
- **Purpose:** Tests explicit disablement of auto-resize.
- **Important symbols/config:** `autoResizeMode: "off"`, `rebalanceWeight: false`.
- **Dependencies/integration:** Verifies disabled mode tolerates companion rebalance field.
- **Risks:** Unexpected coupling where rebalance still affects logic despite `off`.
- **Study notes:** Good contrast case against grow/shrink-and-grow fixtures.

### `basic-regular.json`
- **Purpose:** Minimal realistic regular user profile.
- **Important symbols/config:** Core identity fields (`userName`, `uid/gid`, `homeDirectory`, `shell`, `disposition`).
- **Dependencies/integration:** Baseline for non-storage, non-auth parsing.
- **Risks:** Low; mainly schema defaults and required-field interpretation.
- **Study notes:** Use as control fixture when isolating advanced-field failures.

### `basic-system.json`
- **Purpose:** Basic system account representation.
- **Important symbols/config:** `disposition: "system"`, `locked: true`, low UID/GID.
- **Dependencies/integration:** Tests disposition-specific semantics for service accounts.
- **Risks:** Confusion between system/intrinsic/reserved account handling.
- **Study notes:** Helps verify policy differences from regular users.

### `capabilities-full.json`
- **Purpose:** Stress capability parsing with broad bounding set.
- **Important symbols/config:** Large `capabilityBoundingSet[]`, smaller `capabilityAmbientSet[]`.
- **Dependencies/integration:** Capability name parsing and subset handling between bounding/ambient sets.
- **Risks:** Unknown capability token handling, duplicates/order sensitivity.
- **Study notes:** Good fixture for validating full capability enum coverage.

### `crash-empty-image-path.json`
- **Purpose:** Crash/regression seed with sparse data around storage.
- **Important symbols/config:** Only `userName` and `storage: "luks"`; no `imagePath`.
- **Dependencies/integration:** Targets required-field validation for storage backends.
- **Risks:** Null/empty path dereference or weak validation path.
- **Study notes:** Key negative test for defensive checks before image operations.

### `default-area.json`
- **Purpose:** Tests default home “area” plus hostname-specific override.
- **Important symbols/config:** `defaultArea`, `perMachine[].matchHostname/defaultArea`.
- **Dependencies/integration:** Exercises per-machine override precedence over global default.
- **Risks:** Hostname match order/priority bugs.
- **Study notes:** Validate deterministic selection when multiple match rules exist.

### `disposition-container.json`
- **Purpose:** Container-oriented user disposition sample.
- **Important symbols/config:** `disposition: "container"`, high UID namespace-like values, `/bin/sh`.
- **Dependencies/integration:** Ensures parser accepts non-regular disposition with standard identity fields.
- **Risks:** Misapplied regular-user constraints to container users.
- **Study notes:** Useful in disposition matrix tests.

### `disposition-dynamic.json`
- **Purpose:** Dynamic user account sample.
- **Important symbols/config:** `disposition: "dynamic"`, runtime-style home path, `locked: true`.
- **Dependencies/integration:** Tests transient-account semantics.
- **Risks:** Persistence assumptions leaking into dynamic paths.
- **Study notes:** Compare with system/regular handling in auth and lifecycle logic.

### `disposition-foreign.json`
- **Purpose:** Foreign identity record sample.
- **Important symbols/config:** `disposition: "foreign"` with external-looking UID/GID range.
- **Dependencies/integration:** Verifies acceptance of externally managed identities.
- **Risks:** UID range assumptions or local policy overreach.
- **Study notes:** Good for federation/identity-source edge paths.

### `disposition-intrinsic.json`
- **Purpose:** Intrinsic/root-like account sample.
- **Important symbols/config:** UID/GID `0`, `disposition: "intrinsic"`.
- **Dependencies/integration:** Tests privileged account classification.
- **Risks:** Security policy misclassification if treated like regular user.
- **Study notes:** Anchor case for root/intrinsic branching.

### `disposition-reserved.json`
- **Purpose:** Reserved account sample with login disabled.
- **Important symbols/config:** `disposition: "reserved"`, nologin shell, `locked: true`.
- **Dependencies/integration:** Validates reserved-account semantics and lock state parsing.
- **Risks:** Reserved accounts accidentally treated as active principals.
- **Study notes:** Useful for enforcement checks around shell/login gating.

### `edge-empty-arrays.json`
- **Purpose:** Edge-case seed for empty lists across many optional collections.
- **Important symbols/config:** Empty arrays in aliases/env/languages/groups/caps/auth blobs/signature/secrets/per-machine.
- **Dependencies/integration:** Exercises zero-length container handling across nested structures.
- **Risks:** Assumptions of non-empty arrays, null-vs-empty confusion, iteration bugs.
- **Study notes:** Important for parser robustness and serialization round-trips.

### `edge-long-strings.json`
- **Purpose:** String-length stress test.
- **Important symbols/config:** Very long `realName`, `location`, env var value, long SSH key blob, many groups.
- **Dependencies/integration:** Hits memory allocation, bounds checking, and tokenization paths.
- **Risks:** Truncation, buffer pressure, performance degradation.
- **Study notes:** Pair with sanitizer runs for overflow/oom-style regressions.

### `edge-max-values.json`
- **Purpose:** Numeric upper-bound stress fixture.
- **Important symbols/config:** Near-`uint64` maxima across sizes, times, limits; large `uid/gid`, `umask/accessMode` maxima.
- **Dependencies/integration:** Validates integer parsing, range enforcement, and unit conversions.
- **Risks:** Overflow/wraparound, signedness errors, unrealistic values bypassing policy checks.
- **Study notes:** Critical for fuzzing conversion code (`USec`, sizes, weights).

### `edge-min-values.json`
- **Purpose:** Numeric lower-bound fixture.
- **Important symbols/config:** Minimal positive limits, zeros where allowed, `niceLevel: -20`, root-like identity.
- **Dependencies/integration:** Exercises floor checks and signed range handling.
- **Risks:** Off-by-one validation bugs and invalid “zero means disabled” interpretation.
- **Study notes:** Complementary to `edge-max-values` for boundary pair testing.

### `edge-missing-optionals.json`
- **Purpose:** Confirms omission of optional fields is accepted.
- **Important symbols/config:** Only core regular-user identity fields.
- **Dependencies/integration:** Tests defaulting behavior without advanced properties.
- **Risks:** Hidden requiredness creeping into optional schema fields.
- **Study notes:** Baseline for strict-vs-lenient schema behavior.

### `edge-null-values.json`
- **Purpose:** Nullability stress test for optionals.
- **Important symbols/config:** Explicit `null` for resize, LUKS discard, and tmpfs limit fields.
- **Dependencies/integration:** Distinguishes explicit `null` from omission/default.
- **Risks:** Type confusion, null dereference, inconsistent fallback behavior.
- **Study notes:** Important for JSON decoder semantics and canonicalization rules.

### `edge-unicode-strings.json`
- **Purpose:** Unicode/i18n coverage fixture.
- **Important symbols/config:** Multiscript `realName`, IDN-like email domain, emoji/location, non-Latin env values, multilingual language list.
- **Dependencies/integration:** Tests UTF-8 handling across identity, locale, env, and privileged hints.
- **Risks:** Encoding normalization issues, display/storage mismatches.
- **Study notes:** Good seed for locale-aware validation and logging safety checks.

### `full-featured.json`
- **Purpose:** Comprehensive “all major fields” integration seed.
- **Important symbols/config:** Identity, blobs/signatures, limits, storage/LUKS tuning, auth (password/PKCS11/FIDO2/recovery), per-machine overrides, binding/status maps, session/policy fields.
- **Dependencies/integration:** Crosses nearly every user-record subsystem; validates nested object parsing and cross-field coherence.
- **Risks:** High complexity can hide subtle contradictions (policy precedence, per-machine override collisions, secret/privileged data exposure).
- **Study notes:** Primary regression corpus item; ideal for round-trip parse/serialize and precedence-resolution tests.

### `luks-complete.json`
- **Purpose:** Focused full LUKS configuration sample.
- **Important symbols/config:** Full crypto/storage knobs (`luksCipher*`, PBKDF params, sector/key sizes), UUIDs, mount flags, resize config.
- **Dependencies/integration:** Exercises storage backend config parsing without unrelated auth/session noise.
- **Risks:** Invalid parameter combinations, units/range mismatches in PBKDF and sector settings.
- **Study notes:** Good targeted fixture for encrypted-home configuration validation.

### `minimal.json`
- **Purpose:** Absolute-minimal record seed.
- **Important symbols/config:** Only `userName`.
- **Dependencies/integration:** Tests minimal acceptance path and default inference behavior.
- **Risks:** Overly permissive parsing if required fields should be enforced by context.
- **Study notes:** Useful for quickly reproducing “missing field” validation behavior.

### `password-policy.json`
- **Purpose:** Password policy and rotation control fixture.
- **Important symbols/config:** `enforcePasswordPolicy`, `passwordChangeNow`, min/max/warn/inactive windows, rate-limit fields, privileged password hash/hint.
- **Dependencies/integration:** Connects account policy timestamps with auth metadata.
- **Risks:** Time-unit misinterpretation (`USec`), contradictory policy states, hint/hash leakage.
- **Study notes:** Validate temporal policy logic and forced-change triggers.

### `per-machine-complex.json`
- **Purpose:** Advanced per-machine override matrix.
- **Important symbols/config:** Multiple `perMachine` entries with positive/negative matches, scalar/list match values, and diverse override types (resources, session, blobs, mutability).
- **Dependencies/integration:** Exercises rule matching, precedence, and merge semantics.
- **Risks:** Non-deterministic rule resolution, conflicting matches, mixed scalar/array matcher handling.
- **Study notes:** High-value for testing override engine determinism and conflict policy.

### `rlimits-all.json`
- **Purpose:** Broad RLIMIT coverage fixture.
- **Important symbols/config:** `resourceLimits` map across many RLIMIT_* keys with `cur/max`.
- **Dependencies/integration:** Validates key-name mapping and numeric bounds by resource type.
- **Risks:** Unsupported key handling, signed/unsigned limit overflow, per-limit max constraints (e.g., NICE/RTPRIO).
- **Study notes:** Good for schema-driven limit validation and canonical formatting tests.

### `session-prefs.json`
- **Purpose:** Session behavior preference seed.
- **Important symbols/config:** `autoLogin`, `preferredSessionType`, `preferredSessionLauncher`, `stopDelayUSec`, `killProcesses`.
- **Dependencies/integration:** Tests session manager preference ingestion and shutdown semantics.
- **Risks:** Invalid launcher/type combinations and lifecycle timing misinterpretation.
- **Study notes:** Useful for policy around autologin + process-kill behavior.

### `ssh-keys.json`
- **Purpose:** SSH authorized-keys format diversity fixture.
- **Important symbols/config:** `privileged.sshAuthorizedKeys[]` includes ed25519, rsa, ecdsa, security-key type, and key options prefix.
- **Dependencies/integration:** Exercises parsing/storage of key lines with options and varied algorithms.
- **Risks:** Partial-key placeholders, option parsing edge cases, unsafe acceptance of malformed entries.
- **Study notes:** Validate exact string preservation and per-line validation boundaries.

### `storage-cifs.json`
- **Purpose:** CIFS-backed home storage configuration.
- **Important symbols/config:** `storage: "cifs"`, domain/user/service path, extra mount options, membership groups.
- **Dependencies/integration:** Integrates identity with remote share mount configuration.
- **Risks:** UNC/service string validation, option injection, dependency on external auth/domain assumptions.
- **Study notes:** Good for backend-selection and CIFS option parsing tests.

### `storage-classic.json`
- **Purpose:** Classic Unix storage mode fixture.
- **Important symbols/config:** `storage: "classic"` with standard identity fields.
- **Dependencies/integration:** Baseline non-managed-storage path.
- **Risks:** Misrouting to managed backend logic.
- **Study notes:** Control case for storage-mode dispatch.

### `storage-directory.json`
- **Purpose:** Directory-based managed storage fixture.
- **Important symbols/config:** `storage: "directory"`, `imagePath`, `accessMode`, `diskSize`.
- **Dependencies/integration:** Tests directory backend with quota/permission-like metadata.
- **Risks:** Confusion around meaning/requirement of `imagePath` for directory mode.
- **Study notes:** Compare semantics with `subvolume` and `fscrypt` fixtures.

### `storage-fscrypt.json`
- **Purpose:** `fscrypt` storage backend sample.
- **Important symbols/config:** `storage: "fscrypt"`, `fileSystemType: "ext4"`, `imagePath`, `accessMode`, `diskSize`.
- **Dependencies/integration:** Exercises fscrypt-specific storage selection and fs type coupling.
- **Risks:** Backend/filesystem compatibility assumptions; path handling edge cases.
- **Study notes:** Useful for backend capability gating logic.

### `storage-subvolume.json`
- **Purpose:** Btrfs subvolume storage fixture.
- **Important symbols/config:** `storage: "subvolume"`, `fileSystemType: "btrfs"`, `imagePath`, mode/size.
- **Dependencies/integration:** Tests subvolume backend selection and Btrfs-typed configuration.
- **Risks:** Backend/fs mismatch handling and size semantics for subvolumes.
- **Study notes:** Pair with `storage-directory`/`storage-fscrypt` for comparative dispatch tests.

### `time-constraints.json`
- **Purpose:** Account validity window fixture.
- **Important symbols/config:** `notBeforeUSec`, `notAfterUSec`, `lastChangeUSec`, `locked`.
- **Dependencies/integration:** Drives time-based access logic separate from password-policy fields.
- **Risks:** Epoch/unit conversion errors and boundary inclusivity bugs.
- **Study notes:** Good for deterministic tests around “before/after validity” evaluation.

### `tmpfs-limits.json`
- **Purpose:** Tmpfs/dev-shm quota settings fixture.
- **Important symbols/config:** `tmpLimit`, `tmpLimitScale`, `devShmLimit`, `devShmLimitScale`.
- **Dependencies/integration:** Tests memory-backed filesystem sizing parameters.
- **Risks:** Limit vs scale precedence ambiguity and overflow in derived values.
- **Study notes:** Validate consistent unit math and fallback rules.

### `with-realm.json`
- **Purpose:** Realm-qualified identity sample.
- **Important symbols/config:** `realm`, realm-qualified home path, regular disposition.
- **Dependencies/integration:** Exercises name/realm handling for multi-domain identity scenarios.
- **Risks:** Username normalization and path/account mapping inconsistencies with realm suffixes.
- **Study notes:** Useful for tests that compare local vs realm-qualified account behavior.

