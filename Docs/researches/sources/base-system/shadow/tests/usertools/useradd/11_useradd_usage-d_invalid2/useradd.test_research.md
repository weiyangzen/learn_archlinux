# Research: sources/base-system/shadow/tests/usertools/useradd/11_useradd_usage-d_invalid2/useradd.test

Source group: `group-007737-0b5bf3d9851b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/11_useradd_usage-d_invalid2/config.txt`
- **Purpose:** Declarative fixture describing initial account/group state for this test case.
- **Important symbols/configuration:**  
  - Commented credential hints for test environment users (`root`, `myuser`).  
  - Multiple `user foo` lines encode distinct membership/admin scenarios across `users`, `tty`, `floppy`, `disk`, `fax`, `cdrom`.  
  - Includes asymmetric presence cases like “only in `/etc/group`” and “only in `/etc/gshadow`”.
- **Dependencies:** Indirectly tied to the test harness that prepares `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` before execution (via shared scripts in `../../../common`).
- **Integration role:** Establishes a nontrivial baseline so the `useradd` invalid-invocation path can be checked for **no side effects** on account/group databases.
- **Risks:**  
  - Format appears custom and parser-dependent; small text changes can silently alter fixture meaning.  
  - Asymmetric group/gshadow entries can be brittle if parser/normalizer behavior changes.
- **Study notes:** Focus on how this text is transformed into `config/etc/*` by the common harness; that mapping is key to understanding expected post-test invariants.

### `sources/base-system/shadow/tests/usertools/useradd/11_useradd_usage-d_invalid2/useradd.test`
- **Purpose:** Verifies `useradd` fails with usage error when passed an invalid `-d` value containing a newline (`'/home/no\nbody'`), and that system account files remain unchanged.
- **Important symbols/configuration:**  
  - `set -e` for fail-fast behavior.  
  - Harness hooks: `. ../../../common/config.sh`, `. ../../../common/log.sh`.  
  - Lifecycle: `save_config`, `change_config`, `restore_config`, `trap ... 0`.  
  - Core assertion: capture exit status from failed `useradd`, require `status == 3`.  
  - Output assertion: `diff -au data/usage.out tmp/usage.out`.  
  - State assertions: `compare_file.pl` checks of passwd/group/shadow/gshadow against `config/etc/*`.
- **Dependencies:**  
  - `useradd` binary behavior and exit-code contract.  
  - Shared test utilities in `../../../common/*`.  
  - Golden output file `data/usage.out`.  
  - Writable `tmp/` directory.
- **Integration role:** Negative CLI-usage regression test in Shadow’s `usertools/useradd` suite; ensures both correct diagnostics and transactional safety on invalid input.
- **Risks:**  
  - Exit code `3` and usage text are strict; upstream message/code changes can break test without functional regression.  
  - Locale/environment differences may affect stderr text comparison if not normalized by harness.
- **Study notes:** This is a strong “error path must be side-effect free” pattern; similar tests can reuse the same structure: invoke-invalid, assert code/message, then compare all relevant auth DB files.

