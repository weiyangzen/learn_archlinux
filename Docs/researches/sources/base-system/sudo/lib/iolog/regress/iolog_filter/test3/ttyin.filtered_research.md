# Research: sources/base-system/sudo/lib/iolog/regress/iolog_filter/test3/ttyin.filtered

Source group: `group-008267-0454c82779a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/lib/iolog/regress/iolog_filter/test3/log`
- **Purpose**: Session metadata fixture for `iolog_filter` regression test 3.
- **Important symbols/config**:
  - Header-like record: `1645201461:millert:root::/dev/ttyp0:24:80`
  - Captured CWD: `/home/millert`
  - Executed command: `/usr/bin/ssh -oPubkeyAuthentication=no localhost`
- **Dependencies**: Assumes OpenSSH client behavior and sudo I/O log format used by the test harness.
- **Integration role**: Anchors the scenario context (user, target user, tty, terminal size, command) that the related `ttyin`, `ttyout`, and `timing` files describe.
- **Risks**: Format coupling; if upstream log-field layout changes, this fixture may stop matching parser expectations.
- **Study notes**: `-oPubkeyAuthentication=no` forces password flow, which is necessary for testing input masking/filtering paths.

### `sources/base-system/sudo/lib/iolog/regress/iolog_filter/test3/timing`
- **Purpose**: Replay timing script for the test session’s I/O events.
- **Important symbols/config**:
  - Repeated triplets like `<event_type> <delta_seconds> <length_or_count>`.
  - Event types present: `3` and `4` (exact semantic mapping is parser-defined).
- **Dependencies**: Consumed by sudo I/O log replay/filter logic; interpreted together with `ttyin`/`ttyout`.
- **Integration role**: Preserves event ordering and pacing so filter behavior is tested against realistic interleaving.
- **Risks**:
  - Timing fixtures can be brittle if tests require strict event alignment.
  - Event code meaning is implicit; maintainers need source-level mapping to modify safely.
- **Study notes**: Many `count=1` entries suggest character-by-character interactive exchange; larger counts (`27`, `40`, `79`) likely correspond to prompt/status chunks.

### `sources/base-system/sudo/lib/iolog/regress/iolog_filter/test3/ttyin`
- **Purpose**: Raw terminal input fixture (user-typed secrets/attempts).
- **Important symbols/config**:
  - Three lines of attempted passwords:
    - `not a password`
    - `nope, sorry`
    - `try again please`
- **Dependencies**: Paired with `ttyin.filtered` for expected redaction outcome.
- **Integration role**: Primary sensitive-input source that filter logic must sanitize.
- **Risks**: If this content ever appears unmasked downstream, it indicates a secret-leak regression.
- **Study notes**: Plaintext here is intentional in fixture data to verify deterministic masking.

### `sources/base-system/sudo/lib/iolog/regress/iolog_filter/test3/ttyin.filtered`
- **Purpose**: Expected filtered output for `ttyin`.
- **Important symbols/config**:
  - Three masked lines using `*`, each matching original input length.
- **Dependencies**: Generated/validated by `iolog_filter` test assertions against raw `ttyin`.
- **Integration role**: Golden file proving that password-like input is redacted without changing structural shape (line count/length profile).
- **Risks**: Policy changes (different mask char or strategy) will require fixture updates; length-preserving masks still leak input length.
- **Study notes**: Length-preserving redaction is useful for replay fidelity but has minor metadata leakage tradeoff.

### `sources/base-system/sudo/lib/iolog/regress/iolog_filter/test3/ttyout`
- **Purpose**: Captured terminal output fixture from SSH authentication failures.
- **Important symbols/config**:
  - Repeated prompt/error cycle:
    - `root@localhost's password:`
    - `Permission denied, please try again.`
  - Final failure:
    - `Permission denied (publickey,password,keyboard-interactive).`
- **Dependencies**: Depends on SSH server/client message text and auth configuration.
- **Integration role**: Verifies output-side replay context while input filtering is validated; confirms three failed attempts path.
- **Risks**:
  - Locale/version-sensitive text may change across SSH builds and break strict fixture matching.
  - Output includes auth-method list that can vary by server config.
- **Study notes**: This file provides the behavioral narrative for why three password entries exist in `ttyin` and `timing`.

