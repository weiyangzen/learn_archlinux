# Research: sources/base-system/shadow/tests/failures/chpasswd-PAM/02_chpasswd-e_open_shadow_failure/config/etc/login.defs

Source group: `group-005206-e59c4539755d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/chpasswd-PAM/02_chpasswd-e_open_shadow_failure/config/etc/group`
- **Purpose**: Group database fixture for a `shadow` test case targeting `chpasswd` PAM failure handling.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `tty`, `sudo`, etc.) with conventional low GIDs.
  - Test-relevant regular group: `foo:x:1000:`.
  - `nogroup:x:65534:` present for Debian-like baseline behavior.
- **Dependencies**:
  - Must stay consistent with `passwd` primary GIDs and `gshadow` group names.
  - Parsed by libc/NSS and shadow-utils tooling.
- **Integration role**:
  - Provides group resolution context while `chpasswd` updates account credentials.
  - Ensures test runs in a realistic Debian-like account/group topology.
- **Risks**:
  - Any name/GID drift from `passwd`/`gshadow` can create misleading failures unrelated to the intended `open shadow` error path.
- **Study notes**:
  - Verify every group listed here exists in `gshadow` with matching name.

### `sources/base-system/shadow/tests/failures/chpasswd-PAM/02_chpasswd-e_open_shadow_failure/config/etc/gshadow`
- **Purpose**: Secure group database counterpart for the test fixture.
- **Important symbols/config**:
  - Most entries use `*` (no usable group password).
  - `crontab` and `Debian-exim` use `x` placeholder.
  - `foo:*::` aligns with test user’s group.
- **Dependencies**:
  - Must mirror `/etc/group` group names exactly.
  - Used by shadow-aware group management paths.
- **Integration role**:
  - Completes group-auth metadata expected by shadow suite environment.
- **Risks**:
  - Mismatch with `/etc/group` can trigger parser/consistency errors and mask the real `chpasswd` failure mode.
- **Study notes**:
  - Focus on semantic differences of `*`, `x`, and empty admin/member fields in test behavior.

### `sources/base-system/shadow/tests/failures/chpasswd-PAM/02_chpasswd-e_open_shadow_failure/config/etc/login.defs`
- **Purpose**: Global shadow/login policy baseline used by tools under test.
- **Important symbols/config**:
  - Password aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
  - UID/GID ranges: `UID_MIN 1000`, `GID_MIN 100`.
  - PAM-era notes: many legacy options marked obsolete-by-PAM.
  - Environment paths: `ENV_SUPATH`, `ENV_PATH`.
  - Logging and retry controls: `FAILLOG_ENAB`, `LOGIN_RETRIES`, `LOGIN_TIMEOUT`.
- **Dependencies**:
  - Consumed by shadow utilities (`useradd`, `login`, `su`, etc.); PAM config still governs many runtime auth behaviors.
- **Integration role**:
  - Stabilizes policy knobs so failure test isolates `chpasswd` shadow-file-open path rather than policy variance.
- **Risks**:
  - Assumptions about `login.defs` effect may be wrong in PAM-dominant flows.
  - Divergent distro defaults could change side behavior if fixture reused elsewhere.
- **Study notes**:
  - For this failure case, treat `login.defs` as background context; primary trigger is likely external file access/permission state on `/etc/shadow`.

### `sources/base-system/shadow/tests/failures/chpasswd-PAM/02_chpasswd-e_open_shadow_failure/config/etc/passwd`
- **Purpose**: User account database fixture for the failure scenario.
- **Important symbols/config**:
  - Standard system accounts plus `Debian-exim` and test user `foo:x:1000:1000::/nonexistent:/bin/sh`.
  - `root` has `/bin/bash`; many service users use `/bin/sh`; `Debian-exim` uses `/bin/false`.
- **Dependencies**:
  - Username alignment required with `/etc/shadow`.
  - Primary GIDs must resolve in `/etc/group`.
- **Integration role**:
  - Supplies account identities that `chpasswd` targets and that PAM/shadow lookups resolve.
- **Risks**:
  - Inconsistent UID/GID/name mapping against other fixture files can produce lookup failures not related to shadow open error.
- **Study notes**:
  - `foo` appears to be the likely mutation target in tests; check whether test script feeds `foo:newpass` into `chpasswd`.

### `sources/base-system/shadow/tests/failures/chpasswd-PAM/02_chpasswd-e_open_shadow_failure/config/etc/shadow`
- **Purpose**: Secure password/aging database central to this failure test.
- **Important symbols/config**:
  - `root` has an MD5-style hash (`$1$...`), others mostly locked (`*` or `!`).
  - `foo:!` indicates locked password for test account before change.
  - Aging fields mostly `12977:0:99999:7`.
- **Dependencies**:
  - Must map one-to-one with `/etc/passwd` usernames.
  - Directly accessed by `chpasswd`/PAM stack; this is the file implicated by `e_open_shadow_failure`.
- **Integration role**:
  - Primary state target for password update; failure path likely triggers when open/read/write/lock on this file fails.
- **Risks**:
  - Legacy MD5 hash for `root` is weak (acceptable for fixture, not production).
  - If lock markers (`!`, `*`) are unintentionally changed, test semantics shift.
- **Study notes**:
  - In this specific case, data content looks structurally valid; expected failure is probably induced by file permissions/ownership/locking outside these inline contents.

