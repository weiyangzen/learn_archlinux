# Research: sources/base-system/shadow/tests/convtools/34_grpunconv_usage_extra_arg/config/etc/gshadow

Source group: `group-005127-468d2929d049`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/convtools/34_grpunconv_usage_extra_arg/config/etc/group`
- **Purpose:** Test fixture for `/etc/group` in a `grpunconv` convtools case (`usage_extra_arg`), providing a realistic system-group baseline.
- **Important symbols/config:** Standard `name:x:GID:members` format; password field is `x` (delegated to `gshadow`); mostly empty member lists; includes key IDs like `users:100`, `nogroup:65534`, `crontab:101`, `Debian-exim:102`.
- **Dependencies:** Must stay name-aligned with `gshadow`; GIDs should match primary groups referenced by `passwd`.
- **Integration role:** Input file that `grpunconv`/test harness reads when validating behavior under extra-argument usage conditions.
- **Risks:** Any name/GID drift vs `gshadow`/`passwd` can cause false negatives unrelated to argument-handling logic.
- **Study notes:** Fixture looks Debian-like and intentionally broad to catch parser/ordering assumptions.

### `sources/base-system/shadow/tests/convtools/34_grpunconv_usage_extra_arg/config/etc/gshadow`
- **Purpose:** Companion secure group database for the same test fixture.
- **Important symbols/config:** `name:passwd:admins:members`; most entries use `*` (locked/no valid group password), while `crontab` and `Debian-exim` use `x`; admin/member fields are empty throughout.
- **Dependencies:** Group names must exactly match `/etc/group`.
- **Integration role:** Source of shadowed group-password data that `grpunconv` would fold back into `/etc/group`.
- **Risks:** Non-uniform password markers (`*` vs `x`) may trigger edge behavior; inconsistent ordering/content with `group` can break conversion determinism.
- **Study notes:** This file likely exists to ensure tooling tolerates mixed but syntactically valid gshadow password markers.

### `sources/base-system/shadow/tests/convtools/34_grpunconv_usage_extra_arg/config/etc/passwd`
- **Purpose:** Account database fixture giving user/GID context for conversion-tool tests.
- **Important symbols/config:** Standard `name:x:UID:GID:gecos:home:shell`; system accounts dominate; `nobody` uses `65534`; `Debian-exim` uses UID/GID `102` with `/bin/false`.
- **Dependencies:** Primary GIDs should exist in `/etc/group`; usernames should align with `/etc/shadow`.
- **Integration role:** Provides a complete `/etc` environment for test execution, even if `grpunconv` focuses on group files.
- **Risks:** If UID/GID mappings diverge from group fixtures, failures may look like convtools issues but are fixture integrity issues.
- **Study notes:** Minimal interactive users; mostly service accounts to emulate a base-system state.

### `sources/base-system/shadow/tests/convtools/34_grpunconv_usage_extra_arg/config/etc/shadow`
- **Purpose:** Shadow password/aging fixture paired with `passwd`.
- **Important symbols/config:** `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; `root` has an MD5-style hash (`$1$...`), most others `*` (disabled), `Debian-exim` uses `!` (locked).
- **Dependencies:** Username set should match `/etc/passwd`.
- **Integration role:** Completes auth-related fixture realism for the convtools test environment.
- **Risks:** Mixed lock markers (`*` and `!`) and legacy hash format can expose parser assumptions; date fields are static test data, not policy guidance.
- **Study notes:** The fixture is deterministic and intentionally old-style, suitable for compatibility-path testing rather than security policy validation.

