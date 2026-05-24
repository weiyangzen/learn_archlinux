# Research: sources/base-system/shadow/tests/grouptools/gpasswd/69_gpasswd_change_passwd_2_tries/data/gshadow

Source group: `group-006002-1ec3108e7b52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/grouptools/gpasswd/69_gpasswd_change_passwd_2_tries/data/gshadow`

### Purpose
Test fixture for `gpasswd` behavior (scenario: changing a group password with 2 tries).  
This file provides the initial `/etc/gshadow` state consumed by the test.

### Important Symbols / Configuration
- File format is standard `gshadow`: `group:passwd:admins:members`.
- Most groups use `*` as password field, indicating locked/no usable group password.
- Notable non-`*` entries:
  - `crontab:x::`
  - `Debian-exim:x::`
  - `users:@PASS_DES usersPAS@:myuser:`
- `users` line is the key test target:
  - Contains an apparent placeholder/tokenized password field (`@PASS_DES usersPAS@`) rather than a literal hash.
  - `myuser` appears in the admins field (3rd field), members field empty.

### Dependencies
- Consumed by Shadow test harness under `tests/grouptools/gpasswd/...`.
- Likely paired with setup/substitution logic that resolves placeholder tokens before or during execution.
- Behavior depends on `gpasswd` parsing semantics and test driver expectations for this fixture.

### Integration Role
- Serves as deterministic input state for the specific regression/behavior test.
- Enables validation that password-change flow (including retry logic) updates or validates the `users` group entry correctly.

### Risks / Fragility
- Placeholder token syntax in `users` entry is brittle: if substitution logic changes, test may fail for fixture reasons rather than product behavior.
- Tight coupling to exact parsing of `gshadow` fields; whitespace/token anomalies can create misleading failures.
- Mixed password markers (`*`, `x`, tokenized value) may mask what the test specifically asserts unless checked alongside expected output files.

### Study Notes
- Cross-read this fixture with:
  - the test script for `69_gpasswd_change_passwd_2_tries`,
  - expected-result files (`gshadow` after run),
  - any helper that injects DES hash placeholders.
- Confirm whether `myuser` is intended as admin vs member in this scenario, since field position matters for `gpasswd` behavior.

