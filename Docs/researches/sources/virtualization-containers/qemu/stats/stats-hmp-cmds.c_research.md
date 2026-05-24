# Research: sources/virtualization-containers/qemu/stats/stats-hmp-cmds.c

Source group: `group-036646-d66e92d8d5af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/stats/meson.build`
- **Purpose:** Registers stats command sources into QEMU system build.
- **Important symbols/configuration:** `system_ss.add(files('stats-hmp-cmds.c', 'stats-qmp-cmds.c'))` wires both HMP and QMP stats command implementations into the `system_ss` source set.
- **Dependencies:** Relies on Meson `system_ss` object being defined by the parent build logic.
- **Integration role:** This is the build-time link between runtime stats APIs and the system binary; removing either file here would silently drop command support.
- **Risks:** Minimal runtime risk, but high integration risk if paths/names drift (build failure or missing commands).
- **Study notes:** Track where `system_ss` is declared to understand target scope (system-only vs shared binaries).

## `sources/virtualization-containers/qemu/stats/stats-hmp-cmds.c`
- **Purpose:** Implements HMP (`info stats`) command flow: parse CLI args, query schemas/stats through QMP-layer functions, and render human-readable output.
- **Important symbols/configuration:**
  - `hmp_info_stats`: main entry; parses `target`, optional `provider`, optional `names`.
  - `stats_filter`: builds `StatsFilter` (target, optional vCPU path, provider/name requests).
  - `print_stats_results` + `print_stats_schema_value`: format output with unit/prefix logic (`si_prefix`, `iec_binary_prefix`), booleans, scalars, list values, histogram bucket size.
  - `find_schema_value_list`: maps `(provider,target)` to schema entries.
- **Dependencies:**
  - QAPI enums/types and RPCs: `qmp_query_stats_schemas`, `qmp_query_stats`, `Stats*` structs.
  - Monitor/HMP stack: `Monitor`, `QDict`, `monitor_printf`, `monitor_get_cpu_index`.
  - CPU/QOM helpers for vCPU target path: `qemu_get_cpu`, `object_get_canonical_path`.
  - GLib/QEMU utilities: `g_autoptr`, `g_str_equal`, list helpers.
- **Integration role:** User-facing CLI adapter over the generic stats backend; translates monitor command semantics into typed `StatsFilter` requests and readable display.
- **Risks:**
  - `STATS_TARGET_VCPU`: no explicit null-check after `qemu_get_cpu(cpu_index)` before `OBJECT(cpu)`; invalid CPU selection could crash if upstream guarantees fail.
  - Schema/result alignment depends on matching stat names; mismatch prints failure and aborts rendering for that entry.
  - Prefix formatting only supports constrained exponent/base ranges; unusual schema metadata falls back to exponential text, which may surprise users.
- **Study notes:**
  - Verify ownership/free semantics of strings produced by `object_get_canonical_path` when wrapped in `strList`.
  - Check HMP command definition table for accepted `target/provider/names` grammar and validation behavior.

## `sources/virtualization-containers/qemu/stats/stats-qmp-cmds.c`
- **Purpose:** Provides core QMP stats query plumbing and provider callback registry.
- **Important symbols/configuration:**
  - `StatsCallbacks` + `stats_callbacks` (`QTAILQ`): provider registry for stats and schema retrieval callbacks.
  - `add_stats_callbacks`: provider registration API.
  - `qmp_query_stats`: iterates providers, applies optional provider/name filters, invokes provider callbacks.
  - `qmp_query_stats_schemas`: gathers schemas for one/all providers.
  - Helpers: `add_stats_entry`, `add_stats_schema`, `apply_str_list_filter`.
- **Dependencies:**
  - `system/stats.h` callback typedefs (`StatRetrieveFunc`, `SchemaRetrieveFunc`).
  - QAPI-generated stats types/lists and free functions.
  - Queue infra (`qemu/queue.h`) and GLib allocation/string helpers.
- **Integration role:** Central dispatch layer between QMP command handlers and concrete provider implementations (CPU/device/subsystem stats modules).
- **Risks:**
  - Global callback queue has no duplicate protection/removal path; repeated registration could duplicate results.
  - On callback error, `invoke_stats_cb` frees accumulated results and returns failure, discarding partial successful data.
  - `qmp_query_stats` uses nested iteration (`providers x requests`), potentially invoking many no-op provider checks for broad filters.
  - No visible synchronization around global callback list; assumes single-threaded init/usage discipline.
- **Study notes:**
  - Inspect provider registration call sites to confirm registration order/uniqueness assumptions.
  - Confirm QAPI list prepend ordering effects (results are reverse insertion order) are acceptable for client consumers.

