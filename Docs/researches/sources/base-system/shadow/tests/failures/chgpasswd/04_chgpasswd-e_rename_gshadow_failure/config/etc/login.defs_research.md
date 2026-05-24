# Research: sources/base-system/shadow/tests/failures/chgpasswd/04_chgpasswd-e_rename_gshadow_failure/config/etc/login.defs

Source group: `group-005200-36e4cec93229`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a `chgpasswd -e` failure scenario where `gshadow` update/rename is expected to fail.
- **Important symbols/config:** Standard system groups plus test principals: `foo:x:1000:` and service groups like `crontab`/`Debian-exim`.
- **Dependencies:** Must stay aligned with `/etc/gshadow` by group name and ordering expectations in test harness logic.
- **Integration role:** Provides canonical non-shadow group metadata while `chgpasswd` attempts related secure group-file operations.
- **Risks:** Any drift vs `gshadow` (missing/extra group, reordered assumptions) can change failure mode and make the test assert the wrong behavior.
- **Study notes:** `foo` is the custom target identity anchor across fixtures; `nogroup` (GID 65534) ties to `nobody` patterns in passwd-like datasets.

### `config/etc/gshadow`
- **Purpose:** Secure group database fixture, central to this test because the case name indicates `rename(gshadow)` failure handling.
- **Important symbols/config:** Most entries use `*` lock marker; `crontab:x::` and `Debian-exim:x::` are notable non-`*` variants; includes `foo:*::`.
- **Dependencies:** Must correspond to `/etc/group`; touched by shadow utilities during atomic write+rename cycles.
- **Integration role:** Primary artifact for validating rollback/error behavior when `chgpasswd -e` cannot complete `gshadow` replacement.
- **Risks:** Inconsistent semantics of `*` vs `x` fields may introduce ambiguity if parser behavior changes; fixture can become brittle across upstream format strictness changes.
- **Study notes:** Because the test is explicitly about `gshadow` rename failure, this file is likely the failure focal point, not just background data.

### `config/etc/login.defs`
- **Purpose:** Global shadow-suite policy fixture loaded by account/password tools during test execution.
- **Important symbols/config:** `MAIL_DIR`, `PASS_MAX_DAYS/PASS_MIN_DAYS/PASS_WARN_AGE`, `UID_MIN/MAX`, `GID_MIN/MAX`, `USERGROUPS_ENAB`, `ENV_PATH`, `ENV_SUPATH`.
- **Dependencies:** Parsed by shadow utilities (`chgpasswd` and related binaries) for defaults/policy.
- **Integration role:** Stabilizes runtime behavior with a realistic Debian-style config so failure behavior is tested under normal policy context.
- **Risks:** Large, distro-like config can hide which keys truly matter for this case; upstream parsing changes in obsolete keys may create noisy failures.
- **Study notes:** No explicit `ENCRYPT_METHOD` here; with `-e` input, hashing policy should be less central than file-update mechanics.

### `config/etc/passwd`
- **Purpose:** Account identity fixture paired with `shadow` for user existence and UID/GID mapping during password operations.
- **Important symbols/config:** `foo:x:1000:1000:::/bin/false` test user; `nobody:foo:65534:65534...` is intentionally unusual (`foo` in passwd password field instead of `x`).
- **Dependencies:** Should map to `/etc/shadow` and `/etc/group` for expected users/groups.
- **Integration role:** Supplies user records that `chgpasswd` resolves while applying encrypted password updates.
- **Risks:** `nobody` lacking a matching shadow entry (and having inline passwd hash/text) can affect parser/validation behavior in ways unrelated to `gshadow` rename failure.
- **Study notes:** Fixture appears intentionally “messy” to emulate legacy/edge states and exercise robustness, not strict modern hygiene.

### `config/etc/shadow`
- **Purpose:** Secure password-aging fixture that `chgpasswd -e` would update directly with pre-encrypted values.
- **Important symbols/config:** Locked accounts mostly `*`; `Debian-exim:!` and `foo:!`; root has legacy MD5-style hash (`$1$...`); aging fields set (`:12977:0:99999:7:::` pattern).
- **Dependencies:** Must align with `/etc/passwd` usernames expected by tool logic.
- **Integration role:** Acts as the password-state target while the test verifies failure-path behavior around related file transactions (`gshadow` rename).
- **Risks:** Missing `nobody` shadow entry vs passwd presence could trigger side effects depending on strictness/version; old hash formats may behave differently under policy hardening.
- **Study notes:** The stable aging numbers suggest deterministic fixture snapshots, useful for regression comparisons when only transactional failure behavior should differ.

