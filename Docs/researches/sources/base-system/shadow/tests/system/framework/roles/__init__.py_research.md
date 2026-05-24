# Research: sources/base-system/shadow/tests/system/framework/roles/__init__.py

Source group: `group-007267-5fe300ed6970`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/system/framework/roles/__init__.py`
- **Purpose**: Package marker for `roles`; currently only module docstring and `__future__.annotations`.
- **Important symbols/configuration**: None exported or defined.
- **Dependencies**: No runtime imports beyond `__future__`.
- **Integration role**: Enables the `roles` package namespace for role modules (`base.py`, `shadow.py`).
- **Risks**: None apparent; minimal file.
- **Study notes**: This file is informational only; behavior lives in sibling modules.

### `sources/base-system/shadow/tests/system/framework/roles/base.py`
- **Purpose**: Shared role/object foundation for multihost shadow system tests. Centralizes host access, type-safe role/object generics, and common Linux utilities.
- **Important symbols/configuration**:
  - `HostType`, `RoleType`: generic type vars for stronger typing.
  - `DeleteAttribute` + `BaseRole.Delete`: sentinel to distinguish “delete attribute” from empty value assignment.
  - `BaseObject`: provides `role`, `host`, `cli` shortcuts to object manager classes.
  - `BaseRole`:
    - `is_delete_attribute()` with `TypeGuard`.
    - `features` property proxies `host.features`.
    - `ssh()` helper builds an `SSHClient`, reusing host/port if underlying connection is SSH.
  - `BaseLinuxRole`:
    - Initializes helpers: `fs`, `firewall.postpone_setup()`, `tc.postpone_setup()`, `tools`, `journald`, `coredumpd`.
    - Reads `host.config["coredumpd"]` with defaults: `mode="ignore"`, `filter=None`.
- **Dependencies**:
  - Heavy dependency on `pytest_mh` abstractions (`MultihostRole`, connection, utilities).
  - Local framework contracts: `BaseHost`, `LinuxToolsUtils`.
- **Integration role**:
  - Core superclass for concrete roles (like `Shadow`) used directly in tests as fixtures.
  - Encapsulates host utilities and deferred setup behavior for cleanup/revert patterns in test lifecycle.
- **Risks**:
  - `ssh()` assumes password-based auth inputs; mismatch if tests need key-based behavior.
  - `postpone_setup()` usage implies setup ordering matters; misuse in subclasses could skip activation/cleanup if lifecycle hooks are not respected.
  - Sentinel pattern (`Delete`) relies on consumers consistently using `is_delete_attribute()`.
- **Study notes**:
  - Trace `pytest_mh` role lifecycle (`setup`/`teardown`) to understand when postponed utilities are applied/reverted.
  - Verify where `host.features` and `host.config["coredumpd"]` are defined to map capability gates.

### `sources/base-system/shadow/tests/system/framework/roles/shadow.py`
- **Purpose**: Concrete Linux role API for testing `shadow` toolchain (`useradd/usermod/passwd/newusers/...`) on remote hosts with logging and file-change tracking.
- **Important symbols/configuration**:
  - `DEFAULT_INTERACTIVE_TIMEOUT = 60` for `expect` scripts.
  - `Shadow(BaseLinuxRole[ShadowHost])`:
    - `login_defs = LoginDefsConfig(...).postpone_setup()`.
    - `teardown()` calls `host.detect_file_mismatches()` before superclass cleanup.
  - Helper methods:
    - `_parse_args()` extracts target name from shell-like args.
    - `_has_non_interactive_passwd_flags()` gates interactive passwd flow.
    - `_passwd_as_root()` / `_passwd_as_user()` implement expect-driven interactive handling; raise `ExpectScriptError` on rc > 200.
  - Command wrappers for shadow suite:
    - `useradd/usermod/userdel`, `groupadd/groupmod/groupdel`, `chage`, `newusers`, `newgrp`, `passwd`, `chpasswd`, `gpasswd`, `chgpasswd`, `vipw`.
  - Cache/inventory invalidation pattern:
    - After mutating operations, calls `host.discard_file(...)` for relevant files (`/etc/passwd`, `/etc/shadow`, `/etc/group`, `/etc/gshadow`).
- **Dependencies**:
  - External: `pytest_mh.conn` (`ProcessResult`, `ProcessLogLevel`, `expect`/`run` execution model).
  - Local: `ShadowHost`, `LoginDefsConfig`, `ExpectScriptError`, base role stack.
  - Shell tooling assumptions: `passwd`, `su`, `newgrp`, `vipw`, `vi`, `expect`-compatible interaction behavior.
- **Integration role**:
  - Main high-level fixture API for system tests to mutate/query account/group state safely while keeping host state tracking coherent.
  - Bridges raw command execution and framework-level cleanup/mismatch detection.
- **Risks**:
  - Command construction uses string interpolation with raw args/data (`echo '{...}' | ...`, `su -c '...'`); fragile with quotes/special chars and can introduce command-injection risk in test inputs.
  - `_parse_args(*args)`/call sites assume `args[0]` exists and is parseable; empty args can fail.
  - `echo`-pipe handling for batch password/user data can corrupt multiline or special-character payloads.
  - Expect scripts rely on prompt/locale patterns; environment differences may cause flakiness (partially mitigated in `vipw` by `LC_ALL=C`).
  - `vipw` command-script generation sends vi keystrokes heuristically; timing-sensitive (`sleep 0.1/0.2`) and potentially flaky under load.
- **Study notes**:
  - Map `host.discard_file()` and `detect_file_mismatches()` semantics to understand consistency guarantees after each wrapper.
  - Prioritize reviewing `expect` exit-code conventions (`201/202`) and how `ExpectScriptError` is reported in tests.
  - Inspect callers to see whether arguments are sanitized upstream or intentionally trusted as test-controlled input.

