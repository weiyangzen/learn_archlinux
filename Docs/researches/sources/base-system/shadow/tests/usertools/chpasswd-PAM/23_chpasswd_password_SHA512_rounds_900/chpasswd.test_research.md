# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/23_chpasswd_password_SHA512_rounds_900/chpasswd.test

Source group: `group-007634-c8a71efc1aa1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/23_chpasswd_password_SHA512_rounds_900/chpasswd.test`

**Purpose**
- Regression/integration test for `chpasswd` PAM path when using `--crypt-method SHA512 -s 900`.
- Verifies that requested rounds below minimum are clamped to SHA512 minimum (`1000`), not used as-is.
- Ensures only shadow data changes; passwd/group/gshadow structural files remain expected.

**Important symbols / configuration**
- `set -e`: fail fast on any command error.
- Shared harness imports:
  - `../../../common/config.sh` (environment setup helpers like `save_config`, `change_config`, `restore_config`)
  - `../../../common/log.sh` (`log_start`, `log_status`)
- Trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` ensures cleanup + failure log on any premature exit.
  - Cleared at end with `trap '' 0` after success path.
- Core command under test:
  - `echo 'nobody:test\nlp:test2' | chpasswd --crypt-method SHA512 -s 900`
- Assertions:
  - `compare_file.pl` checks `/etc/passwd`, `/etc/group`, `/etc/gshadow` against expected fixtures.
  - `/etc/shadow` compared against fixture plus explicit grep:
    - `grep nobody /etc/shadow | grep -q ':\$6\$rounds=1000\$'`

**Dependencies**
- Runtime tools: `chpasswd`, `grep`, shell.
- Test harness scripts/perl helper:
  - `common/config.sh`, `common/log.sh`, `common/compare_file.pl`
- Fixture files:
  - `config/etc/passwd`, `config/etc/group`, `config/etc/gshadow`, `data/shadow`

**Integration role in suite**
- Fits a parameter-boundary test bucket (`...SHA512_rounds_900...`) validating policy enforcement for hashing rounds.
- Complements functional password-change tests by checking crypt metadata format (`$6$...`) and minimum-round behavior.

**Risks / fragility**
- Hardcoded account names (`nobody`, `lp`) assume fixture/environment includes both users.
- `grep nobody /etc/shadow` can be fragile if unexpected formatting or duplicate-like entries appear.
- Depends on deterministic shadow output and exact fixture alignment; PAM/libcrypt behavior drift could break comparisons.
- Test manipulates account DB state; correctness relies on `save_config`/`restore_config` always working.

**Study notes**
- This test encodes a security baseline: SHA512 rounds must not drop below 1000 even if CLI requests 900.
- The extra grep check is the key semantic assertion; file comparisons mainly guard against unintended side effects.

