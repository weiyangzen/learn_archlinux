# Research: sources/base-system/systemd/src/oom/org.freedesktop.oom1.service

Source group: `group-008759-4da8f50cd899`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/oom/meson.build`
- **Purpose:** Build wiring for `systemd-oomd`, `oomctl`, and `test-oomd-util` when `ENABLE_OOMD=1`.
- **Important symbols/config:** `systemd_oomd_sources`, `systemd_oomd_extract_sources`, `libexec_template`, `executable_template`, `test_template`, optional sample install via `install_sysconfdir_samples`.
- **Dependencies:** Links `libatomic`; installs D-Bus policy/service metadata.
- **Integration role:** Declares artifacts, test object reuse (`objects: ['systemd-oomd']`), and runtime bus files needed for activation/permissions.
- **Risks:** Feature gating can silently omit oomd; wrong install dirs break D-Bus discovery.
- **Study notes:** Verify how `extract` is used in this tree and why `oomd-util.c` is split.

## `sources/base-system/systemd/src/oom/oomctl.c`
- **Purpose:** CLI client to inspect oomd state; currently exposes `dump`.
- **Important symbols/config:** `verb_dump_state`, `DumpByFileDescriptor` D-Bus call, `dispatch_verb`, pager flags (`--no-pager`).
- **Dependencies:** `sd-bus`, bus helper wrappers, verbs/options/table formatting.
- **Integration role:** User-facing introspection tool for `org.freedesktop.oom1.Manager`.
- **Risks:** Hard dependency on system bus and manager method availability; minimal verb surface.
- **Study notes:** Map `bus_oom_mgr` locator and output format path through `bus_message_dump_fd`.

## `sources/base-system/systemd/src/oom/oomd-conf.c`
- **Purpose:** Parse global `oomd.conf` and `.oomrule` rulesets; enforce validation and defaults.
- **Important symbols/config:** `manager_set_defaults`, `manager_parse_config_file`, `ruleset_load_one`, `OomdAction` string table, `RULESET_DIRS`, `DefaultMemoryPressureDurationSec`, `SwapUsedLimit`, `PrekillHookTimeoutSec`.
- **Dependencies:** config parser stack, hashmap/strv utilities, percent/time parsing.
- **Integration role:** Supplies runtime policy (`Manager.rulesets`, default thresholds) consumed by monitoring/evaluation loops.
- **Risks:** Misconfigured rules are dropped with warnings; enumeration errors keep old rules (safer, but can hide stale policy); `LastingSec=infinity` or 100% thresholds intentionally no-op.
- **Study notes:** Good example of TOCTOU-avoidant config loading (open+fstat+parse same inode).

## `sources/base-system/systemd/src/oom/oomd-conf.h`
- **Purpose:** Public config/ruleset interface for manager and other oomd units.
- **Important symbols/config:** `manager_set_defaults`, `manager_parse_config_file`, `oomd_ruleset_free`, `DECLARE_STRING_TABLE_LOOKUP(oomd_action, ...)`.
- **Dependencies:** forward declarations and string-table API.
- **Integration role:** Boundary header between config parsing implementation and manager logic.
- **Risks:** Tight coupling via forward types; misuse of action lookup on invalid sentinel values.
- **Study notes:** Keep in sync with `OomdAction` enum evolution in `oomd-manager.h`.

## `sources/base-system/systemd/src/oom/oomd-manager-bus.c`
- **Purpose:** D-Bus object implementation for oomd manager interface.
- **Important symbols/config:** `DumpByFileDescriptor` method, `Killed` signal, `manager_object`.
- **Dependencies:** `sd-bus`, memfd helpers, `manager_get_dump_string`.
- **Integration role:** Exposes daemon state and kill notifications to tools/clients (`oomctl`, observers).
- **Risks:** Dump construction failures propagate to method call; signal schema stability matters for clients.
- **Study notes:** Confirm expected security behavior via policy file (`org.freedesktop.oom1.conf`).

## `sources/base-system/systemd/src/oom/oomd-manager-bus.h`
- **Purpose:** Exports bus object descriptor.
- **Important symbols/config:** `extern const BusObjectImplementation manager_object`.
- **Dependencies:** shared forward bus type.
- **Integration role:** Consumed by daemon startup and introspection path.
- **Risks:** Minimal; mainly ABI/header consistency.
- **Study notes:** Trace into `bus_add_implementation` in manager startup.

## `sources/base-system/systemd/src/oom/oomd-manager.c`
- **Purpose:** Core daemon orchestration: subscriptions, monitoring timers, candidate selection, rules evaluation, kill marking, reload handling, bus/varlink setup.
- **Important symbols/config:** `process_managed_oom_message`, `monitor_*_contexts_handler`, `ruleset_check_conditions`, `ruleset_execute_action`, `POST_ACTION_DELAY_USEC`, `RECLAIM_DURATION_USEC`, `Manager` lifecycle methods.
- **Dependencies:** `sd-event`, `sd-bus`, `sd-varlink`, cgroup helpers, oomd util/config modules.
- **Integration role:** Central state machine joining unit-reported managed OOM intents with sampled kernel/cgroup metrics to trigger actions.
- **Risks:** Complex timing/state interactions (post-action delays, candidate refresh, stale start_times); partial-error-tolerant loops can mask persistent issues; behavior depends on cgroup churn and kernel metric lag.
- **Study notes:** Key path to understand end-to-end behavior: varlink subscription update -> monitored hashmaps -> periodic handler -> selector -> `oomd_cgroup_kill_mark`.

## `sources/base-system/systemd/src/oom/oomd-manager.h`
- **Purpose:** Core types/constants for oomd manager and rulesets.
- **Important symbols/config:** intervals (`SWAP_INTERVAL_USEC`, `MEM_PRESSURE_INTERVAL_USEC`, `RULESETS_INTERVAL_USEC`), defaults, `OomdAction`, `OomdRuleset`, `Manager` fields.
- **Dependencies:** config forward defs, shared types, oomd util types.
- **Integration role:** Defines runtime model used across manager, util, and config code.
- **Risks:** Constant tuning directly changes aggressiveness/CPU cost; struct field changes have broad impact.
- **Study notes:** Useful quick map for all mutable daemon state and control knobs.

## `sources/base-system/systemd/src/oom/oomd-util.c`
- **Purpose:** Metric acquisition, cgroup context lifecycle/update, kill execution and prekill hooks, candidate sorting/selection, state dump helpers.
- **Important symbols/config:** `oomd_cgroup_context_acquire`, `oomd_system_context_acquire`, `oomd_insert_cgroup_context`, `oomd_select_by_pgscan_rate`, `oomd_select_by_swap_usage`, `oomd_cgroup_kill_mark`, prekill varlink flow.
- **Dependencies:** cgroup/procfs/xattr helpers, varlink, sd-bus signal emission, hashmap/set utilities.
- **Integration role:** Shared engine functions called by manager loops; encapsulates kernel/cgroup IO and kill mechanics.
- **Risks:** Heavy reliance on best-effort error handling can degrade silently; async prekill hook coordination adds complexity; xattr and capability differences affect behavior.
- **Study notes:** Selection functions do dry-run viability check via `cg_kill_recursive(..., sig=0)` before real kill-marking.

## `sources/base-system/systemd/src/oom/oomd-util.h`
- **Purpose:** API and data-model contract for oomd utility layer.
- **Important symbols/config:** `OomdCGroupContext`, `OomdSystemContext`, compare helpers, function declarations for pressure checks, selection, context acquisition/update, dumps.
- **Dependencies:** cgroup/shared/psi headers.
- **Integration role:** Shared interface between manager and utility implementation.
- **Risks:** Inline comparators encode prioritization policy; preference ordering semantics are easy to misuse.
- **Study notes:** Comments clearly document return conventions and hashmap shape assumptions.

## `sources/base-system/systemd/src/oom/oomd.c`
- **Purpose:** Daemon entrypoint: argument parsing, capability checks, manager startup, event loop.
- **Important symbols/config:** `--dry-run`, `--bus-introspect`, PSI support check, memory controller check, `manager_start`.
- **Dependencies:** sd-event and multiple systemd utility modules.
- **Integration role:** Bootstraps the oomd runtime and publishes readiness notifications.
- **Risks:** Startup hard-fails on unsupported PSI/memory controller; warning-only path for no swap means degraded behavior, not exit.
- **Study notes:** Useful for understanding required platform prerequisites.

## `sources/base-system/systemd/src/oom/oomd.conf`
- **Purpose:** Sample/default main config with commented defaults.
- **Important symbols/config:** `[OOM]` keys `SwapUsedLimit`, `DefaultMemoryPressureLimit`, `DefaultMemoryPressureDurationSec`.
- **Dependencies:** Parsed by `manager_parse_config_file`.
- **Integration role:** Base policy file overridden by drop-ins.
- **Risks:** Misleading if assumed active defaults without considering drop-ins.
- **Study notes:** Pair with `systemd-analyze cat-config systemd/oomd.conf` behavior in comments.

## `sources/base-system/systemd/src/oom/org.freedesktop.oom1.conf`
- **Purpose:** D-Bus policy for `org.freedesktop.oom1`.
- **Important symbols/config:** owner privileges for `systemd-oom`, root send allowance, default-deny with explicit allowlist for introspection/properties and `DumpByFileDescriptor`.
- **Dependencies:** D-Bus daemon policy loading.
- **Integration role:** Enforces who may call/query oomd over D-Bus.
- **Risks:** Policy drift can overexpose or block diagnostics.
- **Study notes:** Confirms `DumpByFileDescriptor` is intentionally accessible from default context.

## `sources/base-system/systemd/src/oom/org.freedesktop.oom1.service`
- **Purpose:** D-Bus service activation mapping to systemd unit.
- **Important symbols/config:** `Name=org.freedesktop.oom1`, `SystemdService=dbus-org.freedesktop.oom1.service`, `Exec=/bin/false`.
- **Dependencies:** D-Bus activation + systemd service aliasing.
- **Integration role:** Ensures bus name resolves to systemd-managed service, not standalone exec.
- **Risks:** Misconfigured service alias breaks activation path.
- **Study notes:** `Exec=/bin/false` is intentional for systemd-mediated activation.

## `sources/base-system/systemd/src/oom/test-oomd-util.c`
- **Purpose:** Unit/integration-style tests for kill behavior, bus signals, context acquisition/update, parsing helpers, sorting, preferences.
- **Important symbols/config:** tests for `oomd_cgroup_kill`, signal reason propagation, `oomd_system_context_acquire`, `oomd_pressure_above`, `oomd_sort_cgroup_contexts`, `oomd_fetch_cgroup_oom_preference`.
- **Dependencies:** cgroup test helpers, local socketpair bus setup, filesystem/xattr capabilities.
- **Integration role:** Regression coverage for core util semantics and edge cases.
- **Risks:** Environment-sensitive (PSI support, cgroup controller, xattr permissions) leading to skips; timing-dependent loops may still be flaky on loaded systems.
- **Study notes:** Good executable spec for expected return values and state propagation across hashmap refreshes.

