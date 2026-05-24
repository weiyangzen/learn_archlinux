# Research: sources/base-system/dbus/bus/session.conf.in

Source group: `group-001411-532cc2f39f53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/dbus/bus/services.h`
- **Purpose:** Service-name ownership/queue management API for the bus (`BusRegistry`, `BusService`, `BusOwner` lifecycle and operations).
- **Important symbols:** `bus_registry_acquire_service()`, `bus_registry_release_service()`, `bus_registry_ensure()`, `bus_service_add_owner()/swap/remove`, `bus_service_get_primary_owners_connection()`.
- **Dependencies:** `dbus-string`, `dbus-hash`, internal `connection.h`, `bus.h`, transactions (`BusTransaction`) and error flow (`DBusError`).
- **Integration role:** Central contract used by dispatch/driver/signal matching to resolve “who owns name X” and enforce queueing/replacement semantics.
- **Risks:** Ownership semantics depend on flags/transaction correctness; misuse can cause stale owner state or inconsistent notifications.
- **Study notes:** Read with implementation of name-acquire/release paths and service context table usage to understand policy + activation interaction.

## `sources/base-system/dbus/bus/session.conf.in`
- **Purpose:** Template config for per-user session bus.
- **Important configuration:** permissive default policy (`allow send/receive/own *`), `standard_session_servicedirs`, include chain (`session.d`, system config dir, `session-local.conf`), high resource limits.
- **Dependencies:** Build-time substitutions (`@...@`), optional SELinux contexts include.
- **Integration role:** Defines runtime auth/listen/policy/limits for user bus instances.
- **Risks:** Very open defaults rely on local overrides; high limits reduce DoS protection (intentional for user session scope).
- **Study notes:** Compare with `system.conf.in` to see security model split (session permissive vs system restrictive).

## `sources/base-system/dbus/bus/signals.c`
- **Purpose:** Full match-rule engine: parse rule text, store rules, match messages, compute recipient set.
- **Important symbols/logic:**
  - `BusMatchRule` fields + refcount, flags, arg match storage.
  - Parser pipeline: `tokenize_rule()` → `bus_match_rule_parse_arg_match()` → `bus_match_rule_parse()`.
  - Match engine: `match_rule_matches()` (type/interface/member/sender/destination/path/path_namespace/argN/argXpath/arg0namespace/eavesdrop).
  - Indexing: `BusMatchmaker` buckets by message type + interface for faster lookup.
  - Recipient selection: `bus_matchmaker_get_recipients()` with connection stamp dedupe.
- **Dependencies:** `signals.h`, `services.h` (name-owner checks), `connection.h`, DBus internal string/hash/list/message iterator helpers.
- **Integration role:** Core path for `AddMatch`/`RemoveMatch` behavior and signal/monitor distribution correctness.
- **Risks:**
  - Subtle semantics around destination + eavesdropping can cause surprising delivery behavior if misunderstood.
  - `MAX_RULE_TOKENS` fixed cap (16) makes parser behavior for oversized token lists important to audit.
  - Disconnect cleanup is O(total rules) (`FIXME` noted), potential scalability issue.
  - Path-style arg matching has tricky edge cases; review empty-string handling carefully.
- **Study notes:** Embedded tests at bottom are effectively executable spec; use them to validate interpretation of namespace/path semantics.

## `sources/base-system/dbus/bus/signals.h`
- **Purpose:** Public internal header for match-rule and matchmaker APIs.
- **Important symbols:** `BusMatchFlags`, rule setters/getters/parse, matchmaker add/remove/disconnect/get_recipients, two-phase remove-by-value API.
- **Dependencies:** `dbus.h`, `dbus-string.h`, `connection.h`.
- **Integration role:** Contract used by driver/dispatch/connections to manage match subscriptions.
- **Risks:** Callers must respect object lifetimes and “rule immutable after add” expectation implied by implementation.
- **Study notes:** Read comments around eavesdropping and remove-by-value lifetime (same main-loop iteration).

## `sources/base-system/dbus/bus/stats.c`
- **Purpose:** Implements debug/statistics DBus methods (compiled under `DBUS_ENABLE_STATS`).
- **Important symbols:**
  - `bus_stats_handle_get_stats()` (global/list pool/connection aggregate counters).
  - `bus_stats_handle_get_connection_stats()` (per-connection bus + transport stats).
  - `bus_stats_handle_get_all_match_rules()` (dump match rules keyed by unique name).
- **Dependencies:** `driver.h`, `services.h`, `signals.h`, `utils.h`, DBus ASV helpers and internal connection stats APIs.
- **Integration role:** Driver-side observability endpoint (`org.freedesktop.DBus.Debug.Stats`).
- **Risks:** Potential information disclosure if policy permits broad access; all handlers are OOM-sensitive and return DBus errors on allocation failure.
- **Study notes:** Cross-check with system policy: default system config denies this interface except privileged users.

## `sources/base-system/dbus/bus/stats.h`
- **Purpose:** Declarations for stats handlers and interface name macro.
- **Important symbols:** `BUS_INTERFACE_STATS`, three handler prototypes.
- **Dependencies:** `bus.h`.
- **Integration role:** Shared declaration for driver command dispatch.
- **Risks:** None in header itself; runtime exposure controlled elsewhere.
- **Study notes:** Trace where `BUS_INTERFACE_STATS` is matched in driver dispatch logic.

## `sources/base-system/dbus/bus/system.conf.in`
- **Purpose:** Template config for system-wide bus daemon.
- **Important configuration:**
  - Runs as dedicated user (`@DBUS_USER@`), forks, syslog, pidfile.
  - Auth/listen constrained to local socket + `EXTERNAL`.
  - Default policy denies name ownership and method calls unless service policies allow.
  - Explicit denies for sensitive methods/interfaces (including debug stats by default).
  - Include chain (`system.d`, system config dir, `system-local.conf`) and optional SELinux contexts.
- **Dependencies:** Build-time substitutions, service policy snippets in included dirs.
- **Integration role:** Primary security boundary for inter-process communication on system bus.
- **Risks:** Misconfiguration can severely weaken system isolation (comment explicitly warns).
- **Study notes:** Understand “default deny + service-specific holes” pattern before editing service policy files.

## `sources/base-system/dbus/bus/test.c`
- **Purpose:** Embedded test harness utilities for bus/client loop orchestration and test context creation.
- **Important symbols:** `bus_setup_debug_client()`, `bus_test_run_clients_loop()`, `bus_test_run_bus_loop()`, `bus_test_run_everything()`, `bus_context_new_test()`.
- **Dependencies:** Built only with `DBUS_ENABLE_EMBEDDED_TESTS`; uses low-level loop/watch/timeout APIs and optional SELinux init.
- **Integration role:** Shared infrastructure for multiple embedded unit/integration tests.
- **Risks:** Global mutable state (`clients`, `client_loop`) means tests rely on disciplined setup/teardown ordering.
- **Study notes:** This file explains how dbus test clients differ from production dispatch (manual message pulling for assertions).

## `sources/base-system/dbus/bus/test.h`
- **Purpose:** Header exposing embedded test entrypoints/helpers.
- **Important symbols:** Prototypes for activation, config parser, signals, FD passing, loop-driving helpers.
- **Dependencies:** Guarded by `DBUS_ENABLE_EMBEDDED_TESTS`; includes `connection.h`.
- **Integration role:** Common test API surface used across bus test units.
- **Risks:** None in header; compile-time gating avoids production exposure.
- **Study notes:** Useful map of available embedded test suites and helper capabilities.

## `sources/base-system/dbus/bus/utils.c`
- **Purpose:** Small utility implementations for dispatch and OOM behavior.
- **Important symbols:** `bus_no_memory_message`, `bus_connection_dispatch_all_messages()`, `bus_connection_dispatch_one_message()`.
- **Dependencies:** DBus dispatch API + `_dbus_wait_for_memory()`.
- **Integration role:** Central helper to run dispatch loops consistently and tolerate transient `DBUS_DISPATCH_NEED_MEMORY`.
- **Risks:** Repeated waiting on memory can stall progress under severe memory pressure.
- **Study notes:** Behavior is intentionally retry-based; check callers for timeout/forward-progress assumptions.

## `sources/base-system/dbus/bus/utils.h`
- **Purpose:** Utility declarations/macros used across bus code.
- **Important symbols:** `BUS_SET_OOM(error)` macro, dispatch helper prototypes.
- **Dependencies:** `dbus.h`.
- **Integration role:** Standardizes OOM error reporting text and dispatch helper access.
- **Risks:** Macro requires valid `DBusError*` discipline at call sites.
- **Study notes:** Grep for `BUS_SET_OOM` to map the project’s OOM propagation pattern.

