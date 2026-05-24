# Research: sources/base-system/sudo/plugins/sudoers/regress/fuzz/fuzz_sudoers_ldif.dict

Source group: `group-008372-cc5df8812642`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/plugins/sudoers/regress/fuzz/fuzz_policy.c`

- **Purpose**: LibFuzzer harness for the `sudoers_policy` plugin API lifecycle (`open`, `check_policy`, `list`, `validate`, `invalidate`, `close`) with synthetic frontend inputs.
- **Important symbols/config**:
  - `LLVMFuzzerTestOneInput()` parses line-oriented fuzz input into `plugin_args`, `settings`, `user_info`, `argv`, `env_add`.
  - `enum fuzz_policy_pass` + global `pass` drives deterministic multi-pass behavior (version, run/list/validate/invalidate, path-not-found variants).
  - `sudo_file_getdefs()` seeds many Defaults keys (local + remote log-server options) and toggles remote logging based on `pass`.
  - `find_path()` stub changes return (`FOUND`, `NOT_FOUND`, `NOT_FOUND_DOT`) by pass to force command resolution branches.
  - `getaddrinfo/freeaddrinfo` fuzz-only override (under `FUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION`) avoids DNS timeouts by pinning to `127.0.0.1`.
- **Dependencies**:
  - Heavy coupling to sudoers internals: `policy_plugin`, NSS interfaces, defaults engine (`set_default`), lookup/session/timestamp/log hooks.
  - Relies on many local stubs to satisfy link/runtime behavior (auth, audit, logging, interfaces, NSS, path, iolog callbacks).
- **Integration role**:
  - Acts as end-to-end policy-plugin exerciser, not parser-only fuzzing.
  - Repeats calls in same process to expose leak/state-retention bugs.
  - Provides stable harness behavior in CI fuzzing environments without network/auth side effects.
- **Risks/limitations**:
  - Stubs can mask real-world failures (auth backend, filesystem ACLs, real NSS/LDAP, plugin loading).
  - Global `pass` and duplicated defaults (`iolog_flush`, `ignore_iolog_errors`) may hide subtle state assumptions.
  - `putenv()` with static strings is fine here, but environment mutation can cause cross-test coupling in non-libFuzzer reuse.
- **Study notes**:
  - Input grammar is line-key based; unknown lines become generic settings.
  - Good target for auditing lifecycle reentrancy, cleanup symmetry, and “second-call” safety.

---

## `sources/base-system/sudo/plugins/sudoers/regress/fuzz/fuzz_policy.dict`

- **Purpose**: Dictionary tokens for `fuzz_policy` corpus mutation efficiency.
- **Important symbols/config**:
  - Covers plugin args (`sudoers_file`, `ldap_conf`, etc.), frontend settings (`runas_user`, `noninteractive`, etc.), and user info keys (`uid`, `groups`, `tty`, `umask`).
- **Dependencies**:
  - Aligned with key parsing logic in `fuzz_policy.c` (`strncmp` prefixes and `key=value` convention).
- **Integration role**:
  - Improves mutation toward syntactically meaningful key names so harness reaches deeper policy code paths faster.
- **Risks/limitations**:
  - Only includes keys, not representative values/formats; value-space exploration remains mostly random.
  - Missing newer/less common keys can bias coverage.
- **Study notes**:
  - Serves as an implicit schema for accepted fuzz input prefixes.

---

## `sources/base-system/sudo/plugins/sudoers/regress/fuzz/fuzz_stubs.c`

- **Purpose**: Shared link-time/runtime stubs for fuzz targets to avoid platform/plugin dependencies.
- **Important symbols/config**:
  - Stubs: `get_interfaces`, `init_eventlog_config`, `group_plugin_query`, `set_perms/restore_perms/rewind_perms`, `sudo_nss_can_continue`.
  - Returns “safe success” defaults in most cases.
- **Dependencies**:
  - Includes sudoers/timestamp/interfaces headers; provides symbols expected by parser/policy code.
- **Integration role**:
  - Keeps fuzz binaries minimal and deterministic by replacing external system interactions.
- **Risks/limitations**:
  - Positive-return stubs may suppress error-handling paths and security-relevant negative cases.
- **Study notes**:
  - Baseline harness infrastructure; behavior assumptions here affect all linked fuzzers.

---

## `sources/base-system/sudo/plugins/sudoers/regress/fuzz/fuzz_sudoers.c`

- **Purpose**: LibFuzzer harness focused on sudoers file parsing, defaults processing, rule matching, and privilege display flows.
- **Important symbols/config**:
  - `open_sudoers()` always returns `NULL` to block include-file traversal (reproducibility/sandboxing).
  - `set_cmnd_path()` reallocates `ctx->user.cmnd` intentionally to shake out pointer/ownership bugs.
  - Builds synthetic passwd/group caches (`root`, `millert`, `operator`; `wheel`, `staff`, `sudo`) and gid lists.
  - Parses fuzzed sudoers text via `sudoersrestart()`/`sudoersparse()` then exercises:
    - `sudoers_lookup()` in normal and pseudo-command mode.
    - `display_privs()` verbose/non-verbose.
    - `update_defaults`, `check_defaults`, `check_aliases`, tilde expansion for `def_runcwd/def_runchroot`.
- **Dependencies**:
  - Depends on parser globals (`parse_error`) and many core sudoers subsystems (locale, caches, defaults, alias checker, lookup engine).
  - Uses stubbed I/O/logging/env hooks and interfaces infrastructure.
- **Integration role**:
  - Main grammar+semantic fuzz target for file-format sudoers policy.
  - Bridges syntax parsing to semantic evaluation (runas/user/group/command matching).
- **Risks/limitations**:
  - Synthetic identity/network environment may not mirror production NSS/netgroup edge behavior.
  - Include directives effectively disabled due to `open_sudoers()` policy.
  - Input size floor (`size < 5` early return) intentionally skips ultra-small mutations.
- **Study notes**:
  - Useful for studying parser-to-evaluator handoff correctness and context mutation across multiple user scenarios.

---

## `sources/base-system/sudo/plugins/sudoers/regress/fuzz/fuzz_sudoers.dict`

- **Purpose**: High-coverage dictionary for sudoers grammar tokens and Defaults keys.
- **Important symbols/config**:
  - Includes aliases, tags (`NOPASSWD`, `NOEXEC`), digest prefixes, timeout/date specs, and extensive Defaults option names (including modern logging/intercept/resource-limit keys).
- **Dependencies**:
  - Mirrors tokens recognized by sudoers lexer/parser and downstream defaults handlers.
- **Integration role**:
  - Speeds up discovery of valid/near-valid parse states and semantic option handling.
- **Risks/limitations**:
  - Duplicate token (`"sudoOption"` appears twice in LDIF dict analog; here wide but still finite).
  - Token-only approach may under-exercise value validation corner cases without crafted corpora.
- **Study notes**:
  - Acts as a compact map of parser surface area and supported Defaults vocabulary.

---

## `sources/base-system/sudo/plugins/sudoers/regress/fuzz/fuzz_sudoers.out.ok`

- **Purpose**: Expected output fixture for regression-style sudoers parsing/matching runs over sample inputs (`examples/sudoers`, `regress/sudoers/test*.in`).
- **Important symbols/config**:
  - Captures both success and denial cases, syntax/semantic error diagnostics, defaults rendering, digest rule display, and repeated display modes.
- **Dependencies**:
  - Tied to deterministic user/group cache setup and display formatting behavior used by the associated test harness.
- **Integration role**:
  - Golden file for output comparison; detects behavior/output regressions in parser/matcher/reporting paths.
- **Risks/limitations**:
  - Formatting-sensitive; benign text changes can cause noisy diffs.
  - Snapshot may lag intentional behavior updates if not refreshed.
- **Study notes**:
  - Good reference for expected diagnostics (invalid timeout, empty group/netgroup, syntax positions).

---

## `sources/base-system/sudo/plugins/sudoers/regress/fuzz/fuzz_sudoers_ldif.c`

- **Purpose**: LibFuzzer harness for LDIF-format sudoers parsing (`sudoers_parse_ldif`).
- **Important symbols/config**:
  - Minimal context setup (`sudoers_context`, `sudoers_parse_tree`), then parses with fixed LDAP base DN: `"ou=SUDOers,dc=sudo,dc=ws"`.
  - `open_sudoers()` disabled similarly to avoid uncontrolled include behavior.
  - `set_cmnd_path()` returns `NOT_FOUND` intentionally unless command is set elsewhere.
  - Uses `fuzz_conversation`/`fuzz_printf` no-op style for silent fuzz operation.
- **Dependencies**:
  - Depends on sudoers LDIF parser and parse tree lifecycle helpers (`init_parse_tree`, `free_parse_tree`).
- **Integration role**:
  - Dedicated harness for LDAP/LDIF policy ingestion path, complementing file-based parser fuzzing.
- **Risks/limitations**:
  - Focuses parse robustness more than full policy evaluation semantics.
  - Fixed base DN may miss DN-variation handling issues.
- **Study notes**:
  - Compact target ideal for parser hardening of LDAP policy input format.

---

## `sources/base-system/sudo/plugins/sudoers/regress/fuzz/fuzz_sudoers_ldif.dict`

- **Purpose**: Dictionary of LDIF attribute names relevant to sudoRole objects.
- **Important symbols/config**:
  - Tokens include `objectClass`, `sudoUser`, `sudoHost`, `sudoCommand`, `sudoOption`, `sudoRunAs*`, `sudoOrder`.
- **Dependencies**:
  - Matches attributes consumed by LDIF parser in sudoers LDAP mode.
- **Integration role**:
  - Guides mutation toward structurally meaningful LDIF entries.
- **Risks/limitations**:
  - Attribute-only tokens; limited help for value encodings, multi-valued attributes, and LDIF folding edge cases.
  - Contains duplicate `"sudoOption"` entry (harmless but redundant).
- **Study notes**:
  - Useful quick checklist of primary LDAP sudo schema fields exercised by fuzzing.

