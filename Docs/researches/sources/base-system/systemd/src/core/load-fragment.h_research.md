# Research: sources/base-system/systemd/src/core/load-fragment.h

Source group: `group-008614-f87a1c16e9c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/core/load-fragment.c`

**Purpose**
- Core unit-fragment loader and parser callback hub for systemd unit files.
- Converts textual directives into typed `Unit`/`ExecContext`/`CGroupContext`/`Service`/`Socket`/`Timer` state and attaches dependencies.
- Contains `unit_load_fragment()` flow that finds/open/parses unit fragments, handles masking, SELinux context caching, and alias/name merging.

**Important symbols/configuration**
- Parsing helpers: `parse_socket_protocol()`, `parse_crash_chvt()`, `parse_confirm_spawn()`.
- Template recursion guard: `contains_instance_specifier_superset()` and `unit_is_likely_recursive_template_dependency()`; used in `config_parse_unit_deps()` to drop likely infinite recursive template deps.
- Massive `config_parse_*` callback family handles most unit directives (`Exec*`, `Listen*`, cgroup limits, namespace/security knobs, credentials, mount images, OOM policy, logging, etc.).
- Macro-generated parsers (`DEFINE_CONFIG_PARSE*`) map enums/strings/pointers into common parser callbacks.
- `unit_dump_config_items()` emits known config keys and expected RHS type labels using gperf-backed `load_fragment_gperf_*`.
- `unit_load_fragment()`:
  - rebuilds unit name map,
  - resolves fragment path + aliases,
  - detects masks via empty/null file,
  - parses via `config_parse(...)`,
  - final alias merge via `merge_by_names()`.

**Dependencies**
- Heavy dependence on parser/util subsystems: `conf-parser`, `parse-util`, `extract-word`, `specifier`, `unit-printf`, `path-util`, `strv`, `set/hashmap`, `calendar`, `seccomp`, `cgroup`, `bpf`, `mount/dissect-image`, `json-like iovec/limits helpers`, `selinux`, etc.
- Integrates with manager/unit graph functions: `unit_add_dependency_by_name`, `manager_load_unit`, `unit_set_slice`, `unit_file_find_fragment`, `unit_merge*`.

**Integration role**
- This is the main translation layer from unit file text to runtime model objects.
- Sits between low-level parsing (`config_parse`) and high-level unit lifecycle/graph setup.
- Enforces compatibility behavior (legacy aliases, obsolete values), safety checks, and selective fatal errors (`-ENOEXEC`) for critical directives.

**Risks**
- High central complexity: many directive-specific edge cases and reset semantics (`empty assignment resets`) can regress easily.
- Mixed error policy (warning-and-ignore vs fatal) is subtle; wrong choice changes boot/runtime behavior.
- Security-sensitive directives (credentials, namespaces, capabilities, seccomp, filesystem/network restrictions) rely on strict parsing; small parser bugs can silently weaken isolation.
- Recursive-template detection is heuristic-based; false negatives could still permit recursion loops.

**Study notes**
- Best read by clusters: dependency parsing, exec parsing, I/O/logging, cgroup/resource control, sandboxing/security, mount/credential handling.
- Track patterns: `unit_*_printf` expansion, `path_simplify_and_warn`, reset-on-empty, `log_syntax` severity/fatality.
- `unit_load_fragment()` + `unit_dump_config_items()` are key entry points for loader behavior and directive surface discovery.

---

## FILE: `sources/base-system/systemd/src/core/load-fragment.h`

**Purpose**
- Public/internal declaration surface for fragment loading and parser callbacks in `load-fragment.c`.
- Exposes selected helpers to unit tests.

**Important symbols/configuration**
- Test-visible helpers: `contains_instance_specifier_superset()`, `unit_is_likely_recursive_template_dependency()`.
- Loader APIs: `unit_load_fragment()`, `unit_dump_config_items()`.
- Very large `CONFIG_PARSER_PROTOTYPE(...)` list defines the callback interface used by gperf/config parser mapping.
- gperf exports: `load_fragment_gperf_lookup`, `load_fragment_gperf_nulstr`.

**Dependencies**
- Depends on `core-forward.h` for core type forward declarations and parser macro contracts.

**Integration role**
- Contract layer tying config parser tables to concrete callback implementations.
- Shared include used across core modules and tests to invoke/validate parsing behavior.

**Risks**
- Interface drift risk: missing prototype updates when adding/removing parser functions can break build-time linkage or parser table correctness.
- Large list is maintenance-heavy and easy to desync from `.c` implementations.

**Study notes**
- Use as a directive/parser index when navigating `load-fragment.c`.
- Cross-check this file against gperf config table and parser callbacks during refactors.

---

## FILE: `sources/base-system/systemd/src/core/luo.c`

**Purpose**
- Implements LUO (live update) fd-store persistence/restore path for manager/service units.
- Serializes service fd stores to JSON + fdset pre-shutdown; restores them from LUO session after restart/live-update.

**Important symbols/configuration**
- `manager_luo_restore_fd_stores(Manager *m)`:
  - skips in user manager,
  - opens `/dev/liveupdate`,
  - retrieves session `LUO_SESSION_NAME`,
  - reads mapping JSON (`luo_read_mapping()`),
  - for each unit entry restores either raw fd token (`type="fd"`) or nested LUO session (`type="luo_session"`),
  - dispatches via `manager_dispatch_external_fd_to_unit(..., "LUO")`.
- `manager_luo_serialize_fd_stores(Manager *m, FILE **ret_f, FDSet **ret_fds)`:
  - scans service units with preserve mode (`EXEC_PRESERVE_YES` / `EXEC_PRESERVE_ON_SUCCESS`) and `fd_store`,
  - duplicates fds into `FDSet`,
  - emits JSON mapping with `type/name/fd[/sessionName]`,
  - writes serialization file, clears CLOEXEC on file + fdset for handoff.
- Helpers:
  - `luo_read_mapping()` parses mapping object from special LUO mapping fd index.
  - `luo_session_finishp()` RAII cleanup wrapper ensuring session finish + close.

**Dependencies**
- LUO device/session utility API (`luo-util.h`), JSON parsing/building (`sd-json`, `json-util`), fd utilities/fdset, manager/service/unit APIs, serialization helpers.
- Uses `unit_name_is_valid`, `manager_dispatch_external_fd_to_unit`, `fd_get_luo_session_name`, `open_serialization_file`, `finish_serialization_file`.

**Integration role**
- Bridges runtime service fd preservation with live update mechanism outside normal in-memory manager state.
- Participates in shutdown/reexec/live-update continuity path so services can keep externally meaningful fds.

**Risks**
- Mapping/schema mismatch or malformed JSON can skip restores silently per-entry (warnings, continue).
- Token/session namespace constraints are critical (`LUO_MAPPING_INDEX` reserved, `LUO_SESSION_NAME` protected); misuse can corrupt restore semantics.
- Partial restore behavior: failures on individual entries do not abort whole process, so service behavior may degrade non-uniformly.
- CLOEXEC toggling is essential for handoff; failure breaks preservation pipeline.

**Study notes**
- Follow end-to-end: serialization JSON shape here must match `systemd-shutdown`/LUO consumer expectations.
- Good hotspot for resilience tests: invalid unit names, missing token/sessionName, unknown type, absent LUO device, mixed fd/session entries.

---

## FILE: `sources/base-system/systemd/src/core/luo.h`

**Purpose**
- Header exposing LUO fd-store lifecycle APIs for manager integration.

**Important symbols/configuration**
- `manager_luo_restore_fd_stores(Manager *m)`
- `manager_luo_serialize_fd_stores(Manager *m, FILE **ret_f, FDSet **ret_fds)`

**Dependencies**
- `core-forward.h` for `Manager`, `FDSet`, `FILE` related forward usage.

**Integration role**
- Thin contract for callers in manager lifecycle code to invoke LUO restore/serialize steps.

**Risks**
- Minimal by itself; primary risk is call-order misuse in manager lifecycle (outside this header).

**Study notes**
- Pair with `luo.c` and manager startup/shutdown paths to confirm invocation timing and error handling expectations.

