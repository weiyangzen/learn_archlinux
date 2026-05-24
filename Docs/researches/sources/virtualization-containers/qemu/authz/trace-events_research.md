# Research: sources/virtualization-containers/qemu/authz/trace-events

Source group: `group-036071-9c9efb03d468`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/authz/base.c`
- **Purpose:** Defines the abstract `QAuthZ` base behavior and common authorization entrypoints.
- **Important symbols/config:** `qauthz_is_allowed()` (virtual dispatch + trace), `qauthz_is_allowed_by_id()` (lookup by QOM object ID), `TypeInfo authz_info` (`TYPE_QAUTHZ`, abstract).
- **Dependencies:** QOM/object model (`object_get_objects_root`, `object_resolve_path_component`, `object_dynamic_cast`), error API, trace backend, module type registration.
- **Integration role:** Central adapter used by concrete authz drivers (`simple`, `list`, `listfile`, `pam`) and any caller that references an authz object by ID.
- **Risks:** Runtime failure if object ID missing or wrong type; no null guard for `cls->is_allowed` here, so subclass contract must always set it.
- **Study notes:** Read with `authz/*.h` to see class layout/macros and where `qauthz_is_allowed_by_id()` is invoked from command-line/QMP paths.

### FILE: `sources/virtualization-containers/qemu/authz/list.c`
- **Purpose:** Implements in-memory ACL-based authorization with ordered rules and default policy fallback.
- **Important symbols/config:** `qauthz_list_is_allowed()` (first-match semantics), rule formats `EXACT`/`GLOB`, properties `policy` + `rules`, mutators `append/insert/delete_rule`, `TYPE_QAUTHZ_LIST`.
- **Dependencies:** GLib string/pattern APIs, QAPI visitor types (`QAuthZListRuleList`), QOM properties, `TYPE_USER_CREATABLE`.
- **Integration role:** Reusable authz backend for explicit ACL config; also used indirectly by file-backed driver (`listfile`) after JSON load.
- **Risks:** `errp` args in append/insert are unused (API suggests validation but none); large rule lists imply linear scan; unknown format returns deny; tracing argument naming appears potentially swapped vs `trace-events` field names (observability confusion).
- **Study notes:** Verify rule ordering guarantees and whether management interfaces expose atomic replacement vs incremental mutation.

### FILE: `sources/virtualization-containers/qemu/authz/listfile.c`
- **Purpose:** Loads ACL authz rules from a JSON file and optionally auto-refreshes them via file monitoring.
- **Important symbols/config:** `qauthz_list_file_load()` (parse JSON -> `QAuthZList` via `user_creatable_add_type`), `refresh`/`filename` properties, `qauthz_list_file_event()` reload handler, `TYPE_QAUTHZ_LIST_FILE`.
- **Dependencies:** GLib file I/O/path APIs, QEMU file monitor, QAPI QObject visitor/parsing (`qobject_from_json`, `qobject_input_visitor_new`), `error_report`.
- **Integration role:** Bridges static file-based policy management into QAuthZ runtime checks; delegates actual match logic to embedded `QAuthZList`.
- **Risks:** Reload failure leaves `list` null -> deny-all behavior; potential null/unref safety concern in event path if repeated failures occur; requires absolute path for monitor setup; hot-reload race/consistency behavior depends on file monitor semantics.
- **Study notes:** Check file monitor backends per platform and whether partial file writes can cause transient parse failures.

### FILE: `sources/virtualization-containers/qemu/authz/meson.build`
- **Purpose:** Build wiring for authz module sources.
- **Important symbols/config:** Adds `base.c`, `list.c`, `listfile.c`, `simple.c`; conditionally adds `pamacct.c` when `pam` option is enabled.
- **Dependencies:** Meson feature toggle `pam`; generated headers via `genh`.
- **Integration role:** Controls which authz backends are compiled into the QEMU build.
- **Risks:** PAM backend silently unavailable when `pam` disabled; feature-dependent behavior can differ across distributions.
- **Study notes:** Cross-check top-level Meson options/docs to map `pam` feature defaults and packaging implications.

### FILE: `sources/virtualization-containers/qemu/authz/pamacct.c`
- **Purpose:** Implements PAM account-management-based authorization (`pam_acct_mgmt`) for identity checks.
- **Important symbols/config:** `qauthz_pam_is_allowed()`, required `service` property, `qauthz_pam_complete()` validation, `TYPE_QAUTHZ_PAM`.
- **Dependencies:** System PAM (`security/pam_appl.h`), QOM user-creatable interface, tracing.
- **Integration role:** OS-integrated authz backend using host PAM policy/service definitions.
- **Risks:** Correctness/security depends on host PAM config; potential handle-lifetime concern because `pam_strerror(pamh, ret)` is called after `pam_end`; no interactive conversation function (intentional for account checks, but limits auth methods).
- **Study notes:** Validate expected PAM service files and failure modes in deployment environment.

### FILE: `sources/virtualization-containers/qemu/authz/simple.c`
- **Purpose:** Minimal authz backend allowing exactly one configured identity.
- **Important symbols/config:** `identity` property, `qauthz_simple_is_allowed()` (`g_str_equal`), `qauthz_simple_complete()` requires identity, `TYPE_QAUTHZ_SIMPLE`.
- **Dependencies:** GLib strings, QOM properties, user-creatable interface, tracing.
- **Integration role:** Simple/static allowlist primitive useful for tests or single-user cases.
- **Risks:** Exact string match only (no normalization/canonicalization); unsuitable for multi-identity or pattern-based policy.
- **Study notes:** Good reference implementation for QAuthZ subclass lifecycle (property set/get, complete, finalize, class init).

### FILE: `sources/virtualization-containers/qemu/authz/trace-events`
- **Purpose:** Declares tracepoints for all authz drivers.
- **Important symbols/config:** Events for base decisions, simple match, list rule/default checks, listfile load/refresh, PAM checks.
- **Dependencies:** QEMU tracing infrastructure and generated trace headers.
- **Integration role:** Provides runtime observability for authorization decisions and reload behavior.
- **Risks:** Trace argument naming/order mismatch can mislead debugging if call sites do not align with declared labels.
- **Study notes:** Compare generated trace stubs with call sites to confirm parameter ordering and log readability.

### FILE: `sources/virtualization-containers/qemu/authz/trace.h`
- **Purpose:** Local trace include shim for authz sources.
- **Important symbols/config:** Includes generated header `trace/trace-authz.h`.
- **Dependencies:** Trace code generation pipeline.
- **Integration role:** Keeps per-directory trace include consistent with QEMU trace conventions.
- **Risks:** Build breaks if trace generation step or event naming changes.
- **Study notes:** Useful anchor when locating how `trace-events` becomes callable `trace_qauthz_*` functions.

