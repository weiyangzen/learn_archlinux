# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/03_chgpasswd_no_gshadow_file/data/group

Source group: `group-005664-d9fef7cc02af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/03_chgpasswd_no_gshadow_file/data/group`

- **Purpose**
  - Test fixture representing a synthetic `/etc/group` file for `chgpasswd` behavior when no `gshadow` file exists.
  - Supplies baseline system groups plus a few password-bearing group entries to validate update/parsing logic.

- **Important symbols / configuration**
  - Standard group format: `name:passwd_field:gid:members`.
  - Most entries use `x` in the password field (shadow-style placeholder).
  - Two key test entries use templated password markers:
    - `disk:@PASS_DES test2@:6:`
    - `nogroup:@PASS_DES test@:65534:`
  - `@PASS_DES ...@` appears to be a harness substitution token for deterministic DES-hash test data.

- **Dependencies**
  - Depends on the test runner/template system that resolves `@PASS_DES ...@`.
  - Consumed by `chgpasswd` grouptools tests in this scenario directory (`03_chgpasswd_no_gshadow_file`).
  - Semantics rely on libc/group parsing rules for `/etc/group`-style files.

- **Integration role**
  - Acts as input state for a no-`gshadow` path, where group password handling is expected to occur via `/etc/group` entries.
  - Provides realistic distro-like group population so test coverage includes non-target rows and special GIDs (e.g., `0`, `65534`).

- **Risks / edge cases**
  - If token substitution fails, raw `@PASS_DES ...@` could invalidate expected assertions.
  - Empty member lists everywhere may miss bugs tied to member parsing/updating.
  - Fixture is distro-shaped (Debian-like names/GIDs); portability assumptions should stay limited to parser behavior, not exact catalog.

- **Study notes**
  - Compare this fixture with sibling tests that include `gshadow` to understand precedence rules (`group` vs `gshadow` password storage).
  - Track which groups are targeted by each test command (`disk`, `nogroup` likely intentional probes).

