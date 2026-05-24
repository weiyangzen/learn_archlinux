# Research: sources/base-system/shadow/tests/crypt/login.defs_none/02_chgpasswd/gshadow

Source group: `group-005167-ce285644cc27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/crypt/login.defs_none/02_chgpasswd/gshadow`

- **Purpose**: Test fixture for `shadow`’s `chgpasswd` crypt behavior when `login.defs` is absent/empty (`login.defs_none`). It provides a controlled `/etc/gshadow` baseline for the test case.
- **Important symbols/configuration**:
  - File uses standard `gshadow` 4-field format: `group:passwd:admins:members`.
  - Most system groups are locked with `*` in password field (no group password login).
  - `crontab:x::` and `Debian-exim:x::` use `x`, indicating password data is expected elsewhere/managed conventionally.
  - `nogroup:@PASS_DES test@::` is the key test token; `@PASS_DES ...@` appears to be a harness macro placeholder for a DES-encoded password value.
- **Dependencies**:
  - Shadow test harness/macros that expand `@PASS_DES ...@`.
  - Companion fixtures in the same test directory (likely matching `group`, passwd/shadow inputs, and expected outputs).
  - `chgpasswd` parsing/writing logic for `gshadow`.
- **Integration role**: Acts as input state for `02_chgpasswd`, enabling deterministic verification of how `chgpasswd` updates or preserves group password entries when default crypt config is not provided via `login.defs`.
- **Risks / fragility**:
  - If macro expansion (`@PASS_DES ...@`) changes, expected behavior may drift silently.
  - Parser strictness differences around special tokens/spacing can break tests.
  - Fixture assumes Debian-like system group set; portability across distros is limited.
- **Study notes**:
  - Correlate with expected output files in the same test case to confirm whether `nogroup` is the only intended mutation target.
  - Verify how the harness resolves `@PASS_DES test@` (exact salt/hash determinism and locale effects).
  - Check whether `x` vs `*` semantics are explicitly asserted by this test or only incidental baseline data.

