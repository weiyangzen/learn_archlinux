# Research: sources/virtualization-containers/qemu/tests/migration-stress/guestperf/comparison.py

Source group: `group-036865-47232df8b024`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/tests/migration-stress/guestperf/__init__.py`
- **Purpose:** Package marker for `guestperf`; file is empty.
- **Important symbols/configuration:** None.
- **Dependencies:** None directly.
- **Integration role:** Enables imports like `guestperf.engine`, `guestperf.scenario`, etc.
- **Risks:** None in this file.
- **Study notes:** No behavior to analyze here.

### FILE: `sources/virtualization-containers/qemu/tests/migration-stress/guestperf/comparison.py`
- **Purpose:** Defines named scenario groups for batch migration experiments.
- **Important symbols/configuration:** `Comparison` class (`_name`, `_scenarios`), global `COMPARISONS` list with experiment matrices (pause, post-copy, auto-converge, multifd, dirty-limit, compression variants).
- **Dependencies:** `Scenario` from `guestperf.scenario`.
- **Integration role:** `BatchShell` iterates `COMPARISONS` to run many reports and persist JSON outputs.
- **Risks:** `compr-xbzrle-cache-20` uses `compression_xbzrle_cache=10` (likely copy/paste error), which can invalidate that comparison axis.
- **Study notes:** Scenario names encode tunables; useful anchor for filtering (`--filter`) and post-run analysis.

### FILE: `sources/virtualization-containers/qemu/tests/migration-stress/guestperf/engine.py`
- **Purpose:** Core execution engine: launch source/destination QEMU, configure migration capabilities, monitor progress, collect CPU timing data, return a `Report`.
- **Important symbols/configuration:**  
  - `MULTIFD_CMP_ALGS = ("zlib", "zstd", "qpl", "uadk")` validation set.  
  - `_migrate()` orchestrates all migration tunables (`post_copy`, `auto_converge`, `compression_mt`, `xbzrle`, `multifd`, `dirty_limit`).  
  - `run()` chooses URI by transport (`tcp`, `rdma`, `unix`) and assembles QEMUMachine instances.
- **Dependencies:** `qemu.machine.QEMUMachine`; internal models `Progress/ProgressStats`, `TimingRecord/Timings`, `Report/ReportResult`; Linux `/proc` for timing.
- **Integration role:** Central bridge between CLI/config models and produced report artifacts consumed by plotting.
- **Risks:**  
  - `_get_common_args()` uses `argv_source` (undefined) when `prealloc_pages`/`locked_pages` are set -> runtime `NameError`.  
  - `run()` tries `os.remove(monaddr)` but `monaddr` is undefined (hidden by broad `except`).  
  - Pause scenario success logic: if migration completes after `stop`, `result` remains unsuccessful (`not paused` gate).  
  - `_huge_pages` path is unimplemented (`pass`).  
  - heavy reliance on private fields (`scenario._...`, `hardware._...`) increases fragility.
- **Study notes:** This file defines true behavioral semantics; treat it as source of truth over CLI labels/comments.

### FILE: `sources/virtualization-containers/qemu/tests/migration-stress/guestperf/hardware.py`
- **Purpose:** Data model for VM/hypervisor hardware and host binding options.
- **Important symbols/configuration:** `Hardware` fields: CPUs, RAM GiB, NUMA/cpuset bindings, page allocation flags, `dirty_ring_size`; `serialize()/deserialize()`.
- **Dependencies:** None external.
- **Integration role:** Created by shells, consumed by `Engine` for QEMU argument construction, embedded in `Report`.
- **Risks:** Defaults for bind lists are `None`; downstream code often assumes lists and may `",".join(...)`.
- **Study notes:** Pure DTO; safe place to evolve schema if done alongside report compatibility updates.

### FILE: `sources/virtualization-containers/qemu/tests/migration-stress/guestperf/plot.py`
- **Purpose:** Generates HTML/Plotly visualization and tabular report summaries from report JSON data.
- **Important symbols/configuration:** `Plot` class with chart toggles (`migration_iters`, `total_guest_cpu`, `split_guest_cpu`, `qemu_cpu`, `vcpu_cpu`), color palette, Plotly scatter generation.
- **Dependencies:** `plotly` runtime (`plotly.offline`, `plotly.graph_objs`), `Report` object structure.
- **Integration role:** Consumes persisted reports to create comparative visual analysis output.
- **Risks:**  
  - `_find_start_time()` returns `stasrtguest` typo -> `NameError` when guest starts before qemu metric branch.  
  - report table uses `",".join(hardware._src_cpu_bind)` etc.; crashes if those are `None`.  
  - CPU-util derivation depends on monotonic timestamps and nonzero deltas; sparse/irregular data can distort visuals.
- **Study notes:** Chart tooltip labels embed migration status/iteration, making this the main observability surface for scenario behavior.

### FILE: `sources/virtualization-containers/qemu/tests/migration-stress/guestperf/progress.py`
- **Purpose:** Schema for migration progress snapshots and RAM transfer stats.
- **Important symbols/configuration:** `ProgressStats` and `Progress` constructors plus `serialize()/deserialize()`.
- **Dependencies:** None external.
- **Integration role:** `Engine` populates from `query-migrate`; stored in `Report`; `Plot` reads these fields for annotations/labels.
- **Risks:** Uses positional constructor arguments heavily; schema drift can silently mis-map fields.
- **Study notes:** Includes dirty-limit-specific metrics, so this is where dirty-limit observability is preserved.

### FILE: `sources/virtualization-containers/qemu/tests/migration-stress/guestperf/report.py`
- **Purpose:** Serializable container for one benchmark run (config + progress + timings + result metadata).
- **Important symbols/configuration:** `ReportResult(success)` and `Report`; JSON helpers `to_json()`, `from_json()`, `from_json_file()`.
- **Dependencies:** `Hardware`, `Scenario`, `Progress`, `Timings`, `json`.
- **Integration role:** Contract between execution (`Engine`) and offline analysis (`Plot`, archival files).
- **Risks:** Correctness depends on `Scenario.deserialize`; current scenario deserialization omits dirty-limit fields, causing config loss on load.
- **Study notes:** This is the persistence boundary; backward compatibility decisions should be centralized here.

### FILE: `sources/virtualization-containers/qemu/tests/migration-stress/guestperf/scenario.py`
- **Purpose:** Parameter model for migration strategy/tunables.
- **Important symbols/configuration:** Fields for downtime/bandwidth/limits plus strategy flags (`pause`, `post_copy`, `auto_converge`, `compression_mt`, `compression_xbzrle`, `multifd`, `dirty_limit`).
- **Dependencies:** None external.
- **Integration role:** Built by shell/comparison definitions; directly drives `Engine` command sequence.
- **Risks:** `deserialize()` does not pass `dirty_limit`, `x_vcpu_dirty_limit_period`, `vcpu_dirty_limit`; serialized data cannot round-trip fully.
- **Study notes:** Most scenario exploration is encoded by toggling this model; maintain strict serialize/deserialize symmetry.

### FILE: `sources/virtualization-containers/qemu/tests/migration-stress/guestperf/shell.py`
- **Purpose:** CLI frontends for single run (`Shell`), batch run (`BatchShell`), and plotting (`PlotShell`).
- **Important symbols/configuration:**  
  - `BaseShell` common runtime/hardware args.  
  - `Shell.get_scenario()` maps CLI flags to `Scenario`.  
  - `BatchShell` iterates `COMPARISONS` with `--filter`.  
  - `PlotShell` validates chart flags and renders HTML.
- **Dependencies:** `argparse`, `fnmatch`, `logging`, `platform`, `guestperf` modules.
- **Integration role:** Main user/operator entrypoint wiring all components.
- **Risks:**  
  - `--prealloc-pages`, `--huge-pages`, `--locked-pages` are not `store_true`; parsing may be surprising and type-unsafe.  
  - `BatchShell.run()` does not consistently return explicit exit codes.
- **Study notes:** CLI shape reflects intended workflows: ad-hoc run, matrix run, then offline plotting.

### FILE: `sources/virtualization-containers/qemu/tests/migration-stress/guestperf/timings.py`
- **Purpose:** Generic timing record containers used for guest, qemu, and vCPU series.
- **Important symbols/configuration:** `TimingRecord(tid, timestamp, value)` and `Timings(records)` with serialization helpers.
- **Dependencies:** None external.
- **Integration role:** Normalized time-series payload embedded into `Report`, consumed by plot generation and metric derivation.
- **Risks:** No validation for ordering/units; upstream collectors must keep semantics consistent.
- **Study notes:** Minimal DTO layer; good candidate for adding lightweight validation if data-quality issues appear.

