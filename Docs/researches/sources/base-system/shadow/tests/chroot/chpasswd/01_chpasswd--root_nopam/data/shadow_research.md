# Research: sources/base-system/shadow/tests/chroot/chpasswd/01_chpasswd--root_nopam/data/shadow

Source group: `group-004671-d470bb911f12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chroot/chpasswd/01_chpasswd--root_nopam/data/shadow`

### Purpose
Test fixture for `/etc/shadow` used by the `chpasswd` chroot test (`01_chpasswd--root_nopam`). It provides baseline account password/aging state before test-time substitutions and updates.

### Important symbols / configuration
- File format is standard `shadow` entries:  
  `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`
- Password field patterns present:
  - `*` and `!` for locked/non-login system accounts.
  - `$1$...` hashes (MD5-crypt) for `root` and `myuser`.
  - Template tokens for generated values:
    - `@PASS_SHA256 test2@` (`lp`)
    - `@PASS_SHA256 test@` (`nobody`)
    - `@TODAY@` for `lastchg`.
- Aging defaults are mostly `0:99999:7` (min/max/warn), with empty inactive/expire/reserved fields.

### Dependencies
- Depends on the test harness/template preprocessor that replaces `@PASS_SHA256 ...@` and `@TODAY@`.
- Consumed by Shadow test tooling and `chpasswd` invocation inside a chrooted test rootfs.

### Integration role
- Acts as input state for validating `chpasswd` behavior when operating with `--root` in a no-PAM scenario.
- Mixes pre-hashed static entries and tokenized dynamic entries, allowing deterministic setup plus date/hash portability.

### Risks
- Mixed hash schemes (`$1$` MD5 vs generated SHA-256 tokens) can obscure expected outcomes if assertions assume one algorithm.
- If token expansion fails, file becomes invalid for auth semantics and may produce misleading test failures.
- Hardcoded day numbers (`12977`, `12991`) may interact poorly with tests that assume fully normalized `lastchg` values.

### Study notes
- Track which accounts the test actually mutates versus control rows.
- Verify whether expected output checks hash *format* or exact hash value.
- Confirm token expansion stage order (before/after chroot setup) when debugging nondeterministic failures.

