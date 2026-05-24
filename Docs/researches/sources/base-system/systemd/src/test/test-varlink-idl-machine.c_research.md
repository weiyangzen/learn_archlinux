# Research: sources/base-system/systemd/src/test/test-varlink-idl-machine.c

Source group: `group-008860-979d3a15c5ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/test/test-unit-name.c`
- **Purpose:** Exhaustive behavioral test suite for unit naming/parsing/mangling/escaping logic and `%` specifier expansion (`unit_full_printf`).
- **Important symbols/config:** `unit_name_is_valid`, `unit_name_replace_instance`, `unit_name_from_path[_instance]`, `unit_name_to_path`, `unit_name_mangle[_with_suffix]`, `unit_name_from_dbus_path`, `slice_*` helpers, `unit_name_prefix_equal`; `TEST_RET(unit_printf, .sd_booted = true)`; `DEFINE_TEST_MAIN_WITH_INTRO`.
- **Dependencies:** Heavy coupling to manager/unit internals (`manager_new`, `unit_new`, `unit_set_default_slice`), specifier providers (`specifier_*`), cgroup availability (`enter_cgroup_subroot`), fake runtime dir setup.
- **Integration role:** Protects core invariants used by unit loading, D-Bus object path conversion, path-based units (`.mount/.device`), templating, and specifier interpolation across systemd.
- **Risks:** Very large fixed corpus (especially D-Bus path cases) is brittle to intentional encoding-rule changes; some behavior is environment-gated (`sd_booted`, machine-id availability), reducing determinism on unusual test hosts.
- **Study notes:** Pair with implementation in `unit-name.*`, `unit-printf.*`, and D-Bus escaping logic to understand round-trip guarantees vs accepted lossy paths (e.g., hashed names).

## `sources/base-system/systemd/src/test/test-unit-serialize.c`
- **Purpose:** Validates deserialization of serialized exec command lines for service state restore paths.
- **Important symbols/config:** `service_deserialize_exec_command`, keys `main-command`/`control-command`, absolute vs relative `ExecStart` strings, malformed-input negatives.
- **Dependencies:** `Manager` test instance (`MANAGER_TEST_RUN_MINIMAL`), `Service` unit object, cgroup subroot + fake runtime dir intro.
- **Integration role:** Guards daemon-reexec/reload state parsing so serialized command metadata is accepted/rejected consistently.
- **Risks:** Comment notes accepted parse can still later be rejected due to empty command list, so this test focuses parse layer only and may miss higher-level matching regressions.
- **Study notes:** Cross-read `service_serialize/deserialize*` paths and command matching logic to see where semantic validation occurs after syntax parse.

## `sources/base-system/systemd/src/test/test-user-record.c`
- **Purpose:** Tests policy decision function `user_record_self_changes_allowed` for mutable vs immutable self-service fields.
- **Important symbols/config:** `USER(...)` macro builds JSON records; tests default allowlist, explicit allowlist (`selfModifiableFields`, `selfModifiablePrivileged`), privileged section handling, and explicit admin-only field (`birthDate`).
- **Dependencies:** `sd-json` builder macros and `user-record` object construction/comparison.
- **Integration role:** Verifies security boundary for user self-edit APIs and prevents privilege escalation via JSON field mutation.
- **Risks:** Hard-coded field policy can drift from docs/API expectations; only spot-checks one admin-only field, so coverage breadth depends on implementation-side tables.
- **Study notes:** Inspect allowlist definitions in `user-record.*` and any API endpoint using this gate to confirm alignment.

## `sources/base-system/systemd/src/test/test-user-util.c`
- **Purpose:** Broad validation of user/group utility helpers: parsing, validation rules, credential lookup, gid list ops, and gecos mangling.
- **Important symbols/config:** `uid_to_name`, `gid_to_name`, `parse_uid`, `parse_uid_range`, `valid_user_group_name` with flags (`VALID_USER_RELAX`, `VALID_USER_ALLOW_NUMERIC`), `get_user_creds`, `get_group_creds`, `merge_gid_lists`, `mangle_gecos`.
- **Dependencies:** Runtime NSS/userdb state (`root`, `nobody`, groups), synthesize behavior (`synthesize_nobody()`), libc group APIs.
- **Integration role:** Locks down identity parsing/validation semantics used by unit directives and account handling paths.
- **Risks:** Environment-sensitive expectations (nobody synthesis, local passwd/group differences); some tests skip strict assertions in non-synthesized setups.
- **Study notes:** Useful map of “strict vs relaxed” naming policy; compare with where each flag set is used in parser call sites.

## `sources/base-system/systemd/src/test/test-utf8.c`
- **Purpose:** Tests UTF-8/ASCII validators, escaping, width/codepoint accounting, and UTF-8↔UTF-16 conversions.
- **Important symbols/config:** `utf8_is_printable`, `utf8_is_valid[_n]`, `ascii_is_valid[_n]`, `utf8_to_ascii`, `utf8_escape_invalid`, `utf8_escape_non_printable[_full]`, `utf8_encoded_valid_unichar`, `utf8_console_width`, `utf8_n_codepoints`, `utf8_to_utf16`, `utf16_to_utf8`, `utf8_last_length`.
- **Dependencies:** string/alloc helpers; no privileged runtime requirements.
- **Integration role:** Protects text sanitation and terminal formatting behavior used across logging, UI output, and parser diagnostics.
- **Risks:** Unicode edge cases are vast; suite covers many malformed/truncated byte sequences but may still miss normalization/grapheme-cluster nuances.
- **Study notes:** Pay attention to “console width” tests versus codepoint count; they assert East Asian width and emoji handling assumptions.

## `sources/base-system/systemd/src/test/test-utmp.c`
- **Purpose:** Diagnostic test that iterates and logs current `utmpx` entries.
- **Important symbols/config:** `utxent_start`, `getutxent`, enum-to-name mapping of `ut_type`, address rendering via `IN_ADDR_TO_STRING`.
- **Dependencies:** Host utmp/wtmp availability and format; reads live system state.
- **Integration role:** Smoke-check for utmp parsing/formatting helpers and visibility into runtime session records.
- **Risks:** Non-deterministic output and weak assertions (mostly logging); useful for manual inspection, limited as strict regression guard.
- **Study notes:** Treat as observational coverage; deeper behavior checks likely live in `utmp-wtmp` unit tests elsewhere.

## `sources/base-system/systemd/src/test/test-varlink-idl-job.c`
- **Purpose:** Confirms job-related C enum/string tables match varlink IDL enum definitions.
- **Important symbols/config:** `TEST_IDL_ENUM(JobType/JobState/JobResult, ..., vl_type_*)`.
- **Dependencies:** `job.h`, generated varlink header `varlink-io.systemd.Job.h`, shared test helper macros.
- **Integration role:** Prevents drift between API schema and internal enum conversion tables.
- **Risks:** Coverage is enum-focused only; method signatures/field schema mismatches are out of scope.
- **Study notes:** Follow `test-varlink-idl-util.h` macros to see exact round-trip checks.

## `sources/base-system/systemd/src/test/test-varlink-idl-machine.c`
- **Purpose:** IDL consistency checks for machine-related enums.
- **Important symbols/config:** `TEST_IDL_ENUM(MachineClass, ...)`, `TEST_IDL_ENUM(KillWhom, ...)`.
- **Dependencies:** `machine.h` plus generated `varlink-io.systemd.Machine.h`.
- **Integration role:** Keeps varlink machine API enum names synchronized with internal mappings.
- **Risks:** Same as other IDL enum tests: narrow schema slice.
- **Study notes:** Good quick signal when adding enum members; update C tables + IDL together.

## `sources/base-system/systemd/src/test/test-varlink-idl-manager.c`
- **Purpose:** Manager API enum/IDL compatibility tests, including special-case handling for non-roundtrippable names.
- **Important symbols/config:** `TEST_IDL_ENUM` for `LogTarget`, `OOMPolicy`, `CGroupPressureWatch`, `EmergencyAction`; `TEST_IDL_ENUM_TO_STRING` for `ExecOutput` due to `'+'` mapping caveat.
- **Dependencies:** manager-adjacent enums from multiple headers and generated `varlink-io.systemd.Manager.h`.
- **Integration role:** Enforces API stability for manager varlink surface.
- **Risks:** Explicit one-way test for `ExecOutput` documents known asymmetry; future refactors could accidentally assume bidirectional mapping.
- **Study notes:** The comment on `underscorify/dashify` is key for understanding why from-string round-trip is intentionally skipped.

## `sources/base-system/systemd/src/test/test-varlink-idl-unit.c`
- **Purpose:** Large compatibility sweep between Unit-related varlink IDL enums and internal enums.
- **Important symbols/config:** Many `TEST_IDL_ENUM*` checks across Exec/Kill/CGroup/Service/Socket/Timer/Unit contexts; targeted exceptions (`sched_policy`, `ioprio_class`, `mount_propagation_flag` manual checks).
- **Dependencies:** Many subsystem headers plus generated `varlink-io.systemd.Unit.h`, shared varlink-idl helpers.
- **Integration role:** Central guard against interface drift for the biggest varlink API surface.
- **Risks:** Breadth is high but still enum-centric; non-enum field semantics not covered here.
- **Study notes:** Exception comments identify mapping irregularities worth reviewing before changing enum/string tables.

## `sources/base-system/systemd/src/test/test-verbs.c`
- **Purpose:** Tests verb dispatcher behavior for CLI command tables.
- **Important symbols/config:** `_dispatch_verb`, `Verb` table entries with min/max argc, `VERB_DEFAULT`, `VERB_GROUP_MARKER`.
- **Dependencies:** `verbs.h` dispatch engine, `strv` argv constructors.
- **Integration role:** Protects command routing and argument-count validation used by systemd CLI tools.
- **Risks:** Focuses on selection/arity only; does not exercise actual handler side effects.
- **Study notes:** Group markers are explicitly non-dispatchable; useful when structuring help output groups.

## `sources/base-system/systemd/src/test/test-vpick.c`
- **Purpose:** Comprehensive tests for versioned artifact picking (`*.v` directories), including architecture, tries metadata, filters, symlink resolution, and comparison ordering.
- **Important symbols/config:** `path_pick`, `path_uses_vpick`, `pick_filter_image_any/raw/dir`, `PickFilter`, `PickResult`, `pick_result_compare`, flags `PICK_ARCHITECTURE`, `PICK_TRIES`, `PICK_RESOLVE`.
- **Dependencies:** Temp filesystem setup, architecture detection (`native_architecture`), file and symlink operations.
- **Integration role:** Validates image/version selection logic used for machine images/artifacts with naming conventions.
- **Risks:** Architecture-conditional expectations may vary by host; ordering semantics (tries/version/arch/path precedence) are subtle and easy to regress.
- **Study notes:** The `pick_result_compare` section effectively documents priority rules; use it as canonical behavior reference.

## `sources/base-system/systemd/src/test/test-watch-pid.c`
- **Purpose:** Verifies manager PID watch bookkeeping across multiple units watching/unwatching same process.
- **Important symbols/config:** `unit_watch_pidref`, `unit_unwatch_pidref`, `manager_get_unit_by_pidref`, `m->watch_pids`, forked child via `pidref_safe_fork`.
- **Dependencies:** Requires root and cgroup support in intro; manager basic startup; unit creation.
- **Integration role:** Guards process-to-unit association logic used for runtime tracking and event attribution.
- **Risks:** Selection among multiple watchers is intentionally non-deterministic (asserts membership set, not exact unit), so policy changes in tie-breaking may be invisible.
- **Study notes:** Good model for idempotent watch/unwatch behavior and multi-owner semantics.

## `sources/base-system/systemd/src/test/test-watchdog.c`
- **Purpose:** Runtime ping loop smoke test for watchdog setup/wait/ping/close API.
- **Important symbols/config:** `watchdog_setup`, `watchdog_runtime_wait`, `watchdog_ping`, `watchdog_close`, slow-test mode adjusts timeout/count.
- **Dependencies:** System watchdog device/config availability; timing sleeps.
- **Integration role:** Ensures watchdog API calls are operational and sequencing is sane under test.
- **Risks:** Soft-fail behavior (warnings on failures) means it is not a strict pass/fail guard for environments without watchdog support.
- **Study notes:** More integration smoke than unit assertion test; useful for manual runtime verification.

## `sources/base-system/systemd/src/test/test-web-util.c`
- **Purpose:** Validates accepted URL schemes/formats for documentation links.
- **Important symbols/config:** `documentation_url_is_valid`; positive cases include `https`, `file:`, `man:`, `info:`.
- **Dependencies:** Pure parser/validator utility, no external network calls.
- **Integration role:** Protects metadata validation for `Documentation=` style references in unit/system docs.
- **Risks:** Simple whitelist-style coverage; edge-case URI grammar may still slip through.
- **Study notes:** Includes dead historical URL as still syntactically valid, clarifying this checks format, not reachability.

## `sources/base-system/systemd/src/test/test-xattr-util.c`
- **Purpose:** Tests xattr helpers across path/dirfd/fd modes, absent-xattr semantics, symlink handling, listing/removal, and creation-time helpers.
- **Important symbols/config:** `getxattr_at_malloc`, `xsetxattr[_full]`, `xremovexattr`, `listxattr_at_malloc`, `fd_getcrtime`, `fd_setcrtime`, `ERRNO_IS_NEG_XATTR_ABSENT`, `AT_EMPTY_PATH`, `AT_SYMLINK_FOLLOW`.
- **Dependencies:** Filesystem xattr support (and privileged `trusted.*` namespace for symlink tests), temp dirs/files, kernel behavior around ENODATA/ENOENT.
- **Integration role:** Critical for subsystems relying on metadata attributes (including robust “missing path == xattr absent” interpretation).
- **Risks:** Environment variance: FS may lack xattrs, privilege may be insufficient, crtime ioctls may be unsupported; tests skip accordingly.
- **Study notes:** In-code comment about treating missing path as xattr-absent is a key semantic contract for callers (e.g., teardown races).

## `sources/base-system/systemd/src/test/test-xml.c`
- **Purpose:** Tokenizer-level tests for lightweight XML parser.
- **Important symbols/config:** `xml_tokenize` exercised through `test_one(...)` vararg expected-token matcher; covers open/close tags, attributes, empty tags, comments/PIs, and text nodes.
- **Dependencies:** `xml.h` tokenizer API and test assertion framework.
- **Integration role:** Ensures parser token stream behavior expected by consumers of systemd’s minimal XML handling.
- **Risks:** Small corpus; does not probe malformed/hostile XML deeply.
- **Study notes:** The expected sequence in `test_one` is a compact spec for parser output categories and whitespace handling.

