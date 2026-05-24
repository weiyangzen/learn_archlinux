# Research: sources/base-system/shadow/tests/usertools/47_usermod-l_no_shadow_file/usermod.test

Source group: `group-007494-90b1d18682f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` (`tests/usertools/47_usermod-l_no_shadow_file/config.txt`)

### Purpose
Defines the initial account fixture for the test scenario:
- `foo` exists with UID `1000`
- `foo2` exists with UID `1001`

This setup enables a username rename test (`foo` -> `foo2`) where the target name already maps to an existing identity in fixture state semantics.

### Important symbols / configuration
- Plain fixture lines, interpreted by the shared test harness setup scripts.
- Key identities: `foo`, `foo2`; key UIDs: `1000`, `1001`.

### Dependencies
- Consumed indirectly by common test infra (`config.sh` and related fixture loaders), not by shell logic in this file itself.

### Integration role
Acts as declarative input to the `usermod.test` script’s environment preparation (`save_config` / `change_config`).

### Risks
- Ambiguity if harness interpretation of “exists” differs across test environments.
- Potential fixture collision if reused with other tests expecting different `foo`/`foo2` states.

### Study notes
- Useful to inspect neighboring `data/` expected files to confirm how this fixture is materialized into `/etc/passwd`, `/etc/group`, and `/etc/gshadow`.

---

## `usermod.test` (`tests/usertools/47_usermod-l_no_shadow_file/usermod.test`)

### Purpose
Validates that `usermod -l` (login rename) works even when `/etc/shadow` is absent.  
Test claim is explicit in log title: “usermod does not require a shadow file”.

### Important symbols / configuration
- `set -e`: fail-fast on command errors.
- `save_config`, `change_config`, `restore_config`: shared harness lifecycle.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: ensures cleanup + failure status on exit unless cleared.
- Core action:
  - `rm -f /etc/shadow`
  - `usermod -l foo2 foo`
- Verification checks:
  - `compare_file.pl data/passwd /etc/passwd`
  - `compare_file.pl data/group /etc/group`
  - `test ! -f /etc/shadow`
  - `compare_file.pl data/gshadow /etc/gshadow`

### Dependencies
- Shared helper scripts:
  - `../../common/config.sh`
  - `../../common/log.sh`
  - `../../common/compare_file.pl`
- System tool under test: `usermod`.
- Expected-state fixtures under local `data/`.

### Integration role
This is a targeted regression/behavior test in Shadow’s usertools suite, asserting robustness when one authentication database (`/etc/shadow`) is missing while other account files remain consistent.

### Risks
- Highly environment-sensitive: manipulates real `/etc/*` paths (safe only within controlled test root/chroot/container).
- Behavior may vary if NSS/PAM backend assumptions differ from fixture-only local files.
- Rename command (`foo` -> `foo2`) depends on fixture semantics; if `foo2` truly pre-exists as an active login, command outcome could differ.

### Study notes
- Review sibling tests for `usermod -l` to compare expected collision behavior and determine whether `foo2` is intended as preexisting user, reserved slot, or transformed state.
- Cross-check local `data/passwd`, `data/group`, and `data/gshadow` for exact post-rename expectations.

