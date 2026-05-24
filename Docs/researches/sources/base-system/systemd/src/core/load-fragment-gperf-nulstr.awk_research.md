# Research: sources/base-system/systemd/src/core/load-fragment-gperf-nulstr.awk

Source group: `group-008613-60800d38a2b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/core/job.c`
- **Purpose:** Implements PID1 job engine lifecycle: create/install/merge/run/finish/GC/serialize jobs tied to units.
- **Important symbols/config:**
  - Allocation/lifecycle: `job_new_raw()`, `job_new()`, `job_install()`, `job_uninstall()`, `job_free()`.
  - Merge logic: `job_merging_table`, `job_type_lookup_merge()`, `job_type_merge_and_collapse()`, `jobs_may_late_merge()`.
  - Execution path: `job_run_and_invalidate()` → `job_perform_on_unit()` → `job_finish_and_invalidate()`.
  - Ordering/graph behavior: `job_is_runnable()`, `job_compare()`, `job_get_before()/job_get_after()`.
  - Timeout/logging: `job_start_timer()`, `job_dispatch_timer()`, `job_emit_start_message()`, `job_emit_done_message()`.
  - Persistence: `job_serialize()`, `job_deserialize()`, `job_coldplug()`.
- **Dependencies:** Heavy coupling to `Manager`, `Unit`, dependency atoms, event loop (`sd_event`), D-Bus/varlink signaling, activation details, and priority/list/hash utilities.
- **Integration role:** Central scheduler bridge between unit state machine, transaction resolver, IPC notification surfaces, and startup/shutdown orchestration.
- **Risks:** Subtle state/merge races (running-job merge, restart patching), error-code-to-result mapping correctness, condition/verify-active edge semantics, GC conservatism around private bus refs.
- **Study notes:** Trace a single job through `install → run → finish` with and without merge; separately inspect `JOB_RESTART` two-phase behavior and timeout paths.

### FILE: `sources/base-system/systemd/src/core/job.h`
- **Purpose:** Defines job model (types/states/results), job/dependency structs, and public job API.
- **Important symbols/config:**
  - `enum JobType` ordering is semantically significant (`_JOB_TYPE_MAX_MERGING`, transaction-only vs collapsed types).
  - `Job`, `JobDependency` field layout (queues, timer, bus tracking, flags like `ignore_order`, `refuse_late_merge`).
  - Inline helpers: `job_type_is_mergeable/conflicting/superset`, `restart_kill_signal`-style logic equivalent for jobs via collapse helpers.
- **Dependencies:** `core-forward.h`, list macros, enum/string-table infrastructure.
- **Integration role:** Contract consumed across transaction builder, unit loader/executor, D-Bus layer, and serialization.
- **Risks:** Enum/table drift with `job.c` merge table and string tables; bitfield semantics can break behavior if reordered casually.
- **Study notes:** Keep `JobType` comments aligned with merge/collapse code; verify any new type against lookup/collapse/redundancy functions.

### FILE: `sources/base-system/systemd/src/core/kill.c`
- **Purpose:** Initializes/dumps kill policy context and defines string mappings for kill enums.
- **Important symbols/config:**
  - `kill_context_init()` defaults: `SIGTERM`, fallback restart signal, `SIGKILL`, `SIGABRT`, `send_sigkill=true`.
  - `kill_context_dump()` reporting of effective restart signal via `restart_kill_signal()`.
  - `kill_mode_table`, `kill_whom_table` + `DEFINE_STRING_TABLE_LOOKUP`.
- **Dependencies:** signal/string utilities and `kill.h` definitions.
- **Integration role:** Shared utility used by unit types that apply process termination policy.
- **Risks:** Default signal policy impacts shutdown/restart semantics globally if changed.
- **Study notes:** Cross-check parser entries for `KillMode=`/`KillSignal=` in fragment parser template.

### FILE: `sources/base-system/systemd/src/core/kill.h`
- **Purpose:** Declares kill policy types and API.
- **Important symbols/config:**
  - `KillMode` (unit-level policy) and `KillWhom` (operation-level target scope).
  - `KillContext` fields for base/restart/final/watchdog signals and SIGKILL/SIGHUP toggles.
  - Inline `restart_kill_signal()` fallback behavior.
- **Dependencies:** `core-forward.h` and errno-backed invalid sentinels.
- **Integration role:** Parsed from unit config, then consumed by runtime stop/restart logic.
- **Risks:** Ambiguity between `kill_signal` and `restart_kill_signal` if callers bypass helper.
- **Study notes:** Track all callsites that choose “whom” vs “mode” to avoid policy misreads.

### FILE: `sources/base-system/systemd/src/core/kmod-setup.c`
- **Purpose:** Early boot kernel module preloading for features needed before udev/autoload timing is sufficient.
- **Important symbols/config:**
  - `kmod_setup()` iterates `kmod_table[]` (`module`, `path`, warning behavior, optional `condition_fn`).
  - Virtualization detection helpers (`has_virtio_*`, `in_qemu/vmware/hyperv`) gate module attempts.
  - Optional TPM entry under `#if HAVE_TPM2`; whole logic under `#if HAVE_KMOD`.
- **Dependencies:** capabilities (`CAP_SYS_MODULE`), libkmod wrappers (`module_setup_context`, `module_load_and_warn`), `/sys` probing, VM detection.
- **Integration role:** Boot-time system preparation step, enabling early entropy/console/vsock/virtiofs/firmware credential paths.
- **Risks:** Host probing cost (`recurse_dir_at`), environment mis-detection, module availability variance across kernels.
- **Study notes:** Validate current necessity of virtiofs workaround comment and module list against kernel/virtiofsd progress.

### FILE: `sources/base-system/systemd/src/core/kmod-setup.h`
- **Purpose:** Minimal public declaration for early module setup.
- **Important symbols/config:** `int kmod_setup(void);`
- **Dependencies:** None beyond consumers in core init path.
- **Integration role:** Entry point used during manager/bootstrap.
- **Risks:** None locally; behavior entirely in implementation.
- **Study notes:** Pair with call graph to see exact boot phase and failure handling.

### FILE: `sources/base-system/systemd/src/core/load-dropin.c`
- **Purpose:** Loads unit drop-ins: dependency drop-in dirs (`.wants/.requires/.upholds`) and config drop-ins (`.d/*.conf`).
- **Important symbols/config:**
  - `unit_find_dropin_paths()` wrapper around `unit_file_find_dropin_paths()`.
  - `process_deps()` validates symlinked dependency entries, checks unit-name compatibility, adds deps via `unit_add_dependency_by_name()`.
  - `unit_load_dropin()` runs dependency dirs then parses `.conf` via `config_parse()`, updating `u->dropin_mtime`.
- **Dependencies:** unit path cache, filesystem/symlink helpers, parser lookup (`config_item_perf_lookup`, `load_fragment_gperf_lookup`), unit dependency APIs.
- **Integration role:** Extends base unit definition with admin/vendor overrides and implicit dependency links.
- **Risks:** Symlink target/name mismatch confusion, masked/invalid drop-ins silently ignored with warnings, dependency surprises from alias/instance naming.
- **Study notes:** Distinguish parse-time failure tolerance (warn+continue) from hard errors (path discovery failures).

### FILE: `sources/base-system/systemd/src/core/load-dropin.h`
- **Purpose:** Declares drop-in discovery/loading API.
- **Important symbols/config:** `unit_find_dropin_paths()`, `unit_load_dropin()`.
- **Dependencies:** `core-forward.h`.
- **Integration role:** Called from unit loading pipeline after base fragment discovery.
- **Risks:** API consumers must manage ordering with fragment parse and cache invalidation.
- **Study notes:** Review callers to understand when `use_unit_path_cache` should be disabled.

### FILE: `sources/base-system/systemd/src/core/load-fragment-gperf-nulstr.awk`
- **Purpose:** AWK generator that emits `load_fragment_gperf_nulstr[]` from gperf input keyword list.
- **Important symbols/config:**
  - Switches collection after `%%`.
  - Emits first CSV field as NUL-terminated C string literals.
- **Dependencies:** Build tooling around gperf/Jinja-generated source.
- **Integration role:** Produces compact keyword blob likely used for parser keyword handling/completions/metadata.
- **Risks:** Assumes input structure (`FS=","`, keyword in column 1); format drift in gperf template can break output silently.
- **Study notes:** Keep generator assumptions synchronized with `load-fragment-gperf.gperf.in` formatting.

### FILE: `sources/base-system/systemd/src/core/load-fragment-gperf.gperf.in`
- **Purpose:** Canonical generated parser table mapping `Section.Directive` keys to parse callbacks, flags, and target offsets for unit file loading.
- **Important symbols/config:**
  - Jinja macros reduce duplication:
    - `EXEC_CONTEXT_CONFIG_ITEMS(type)`
    - `KILL_CONTEXT_CONFIG_ITEMS(type)`
    - `CGROUP_CONTEXT_CONFIG_ITEMS(type)`
  - gperf directives define hash/lookup (`load_fragment_gperf_hash`, `load_fragment_gperf_lookup`) and read-only table generation.
  - Extensive feature gating (`HAVE_SECCOMP`, `HAVE_PAM`, `HAVE_SELINUX`, etc.) and legacy compatibility aliases.
- **Dependencies:** `conf-parser` callback set, unit struct layouts (`offsetof`), compile-time feature macros, Jinja preprocessing and gperf codegen.
- **Integration role:** Core dispatch map for parsing almost all unit-file keys across unit types (Service/Socket/Mount/Timer/Path/Slice/Scope/etc.).
- **Risks:** High coupling to struct fields and parser function signatures; stale offsets/renamed fields can cause subtle misparse bugs; compatibility aliases increase maintenance complexity.
- **Study notes:** For any new directive, update macro/template entry, callback implementation, documentation, and tests together; verify generated C diff, not just template edits.

