# Research: sources/virtualization-containers/qemu/scripts/simplebench/img_bench_templater.py

Source group: `group-036640-f787263c7325`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/scripts/simplebench/bench-backup.py`
- **Purpose**: CLI benchmark driver for QEMU block copy jobs (`blockdev-backup` or `blockdev-mirror`) across multiple binaries, storage backends, and cache/compression settings.
- **Important symbols/config**:
  - `bench_func(env, case)` delegates one matrix cell to `bench_block_copy`.
  - `--env`: `(LABEL:PATH|LABEL|PATH)[,max-workers=N][,use-copy-range=(on|off)][,mirror]`.
  - `--dir`: label-to-directory mapping (`label:/path`), used for `test-source`/`test-target` files.
  - `--test`: `src_label:dst_label`; supports special `nbd` label when `--nbd` is provided.
  - `--compressed`, `--qcow2-sources`, `--target-cache`, `--count`, `--initial-run`, `--drop-caches`.
  - `ExtendAction` allows repeated multi-value flags to append.
- **Dependencies**: `simplebench`, `results_to_text`, `bench_block_job` helpers (`bench_block_copy`, `drv_file`, `drv_nbd`, `drv_qcow2`), `argparse/json`.
- **Integration role**: Main practical orchestrator for backup/mirror perf comparison; emits `results.json` and human-readable table.
- **Risks/quirks**:
  - Path parsing is colon-based and explicitly does not support `:` inside paths.
  - A first `binaries` parse block is computed but never used (dead code / maintenance confusion).
  - Mutability from downstream helpers (shared dict updates) can couple runs if reused carelessly.
- **Study notes**: This is the best entry point to understand real-world usage of the local `simplebench` framework.

---

### `sources/virtualization-containers/qemu/scripts/simplebench/bench-example.py`
- **Purpose**: Minimal example showing how to define test rows (`test_cases`) and columns (`test_envs`) for `simplebench`.
- **Important symbols/config**:
  - Placeholder variables for SSD/HDD/NBD paths and QEMU binaries.
  - `bench_func` calls `bench_block_copy` with empty command options.
- **Dependencies**: `simplebench`, `results_to_text`, `bench_block_job` helper drivers.
- **Integration role**: Documentation-by-example; template for custom benchmarks.
- **Risks/quirks**:
  - Not runnable without replacing placeholder paths/addresses.
  - Uses key `qemu_binary` (underscore), unlike `bench-backup.py` (`qemu-binary`); intentional per local env dict but easy to mix up.
- **Study notes**: Good for understanding expected `test_func(env, case)` contract quickly.

---

### `sources/virtualization-containers/qemu/scripts/simplebench/bench_block_job.py`
- **Purpose**: Core execution helper for QMP block jobs and shared blockdev node constructors.
- **Important symbols/config**:
  - `bench_block_job(cmd, cmd_args, qemu_args)`: launches VM, runs QMP command, waits for job events, returns `{'seconds': ...}` or `{'error': ...}`.
  - `bench_block_copy(...)`: prepares source/target blockdev nodes, optional qcow2 target recreation, job args (`job-id`, `device`, `target`, `sync=full`).
  - Driver builders: `drv_file`, `drv_nbd`, `drv_qcow2`.
  - `get_image_size` via `qemu-img info --out=json`.
- **Dependencies**: `qemu.machine.QEMUMachine`, `qemu.qmp.ConnectError`, `subprocess`, `socket`, `json`, local filesystem.
- **Integration role**: Shared low-level engine used by higher-level benchmark scripts.
- **Risks/quirks**:
  - `source`, `target`, and `cmd_options` are mutated in-place (`node-name`, job fields), so caller object reuse can leak state.
  - Treats `BLOCK_JOB_READY` as completion timing point; may not represent full finalize cost.
  - External tool dependence (`qemu-img`) and QMP module import failure path.
- **Study notes**: Event flow and timestamp extraction are key to interpreting timing semantics.

---

### `sources/virtualization-containers/qemu/scripts/simplebench/bench_prealloc.py`
- **Purpose**: Compares `qemu-img bench` performance with and without the `preallocate` filter for qcow2.
- **Important symbols/config**:
  - `qemu_img_bench(args)`: runs command, parses `Run completed in X seconds.`.
  - `bench_func`: recreates `prealloc-test.qcow2` (16G), runs bench with either normal qcow2 or `--image-opts driver=qcow2,file.driver=preallocate,...`.
  - `auto_count_bench_func`: scales `count` until runtime is meaningful, then computes `iops`.
  - Two envs: `no-prealloc` and `prealloc`.
- **Dependencies**: `simplebench`, `results_to_text`, `subprocess`, `re`, filesystem.
- **Integration role**: Specialized benchmark scenario layered on common framework.
- **Risks/quirks**:
  - In case construction, “unaligned sequential 64k” labels use `'block-size': '16k'` (likely mismatch/bug).
  - Heavy disk churn from repeated create/delete on fixed filename.
- **Study notes**: Demonstrates dynamic calibration (auto count) and returning `iops` instead of `seconds`.

---

### `sources/virtualization-containers/qemu/scripts/simplebench/bench_write_req.py`
- **Purpose**: Benchmarks qcow2 write-request patterns, intended to compare two `qemu-img` binaries.
- **Important symbols/config**:
  - `bench_write_req(...)`: creates qcow2 with given `cluster_size`, runs `qemu-img bench` with configurable block size/offset/step, parses seconds.
  - Fixed test cases cover front/middle/cross-cluster and 64K-cluster scenarios.
  - `test_envs` compare binary1 vs binary2 with shared image path.
- **Dependencies**: `simplebench`, `results_to_text`, `subprocess`, filesystem.
- **Integration role**: Targeted regression/perf comparison harness for qcow2 behavior.
- **Risks/quirks**:
  - `sys.exit(1)` on missing paths happens inside helper, terminating whole run instead of returning structured error.
  - Parses output via token search for `seconds.`; brittle to output format changes.
  - Deletes image unconditionally after bench; concurrent runs with same path would conflict.
- **Study notes**: Useful example of shaping synthetic IO patterns through `qemu-img bench` options.

---

### `sources/virtualization-containers/qemu/scripts/simplebench/img_bench_templater.py`
- **Purpose**: Generates benchmark matrix from a template language and executes each generated shell test command.
- **Important symbols/config**:
  - Reads template from `stdin`; uses `{...|...}` for columns and `[...]` for rows.
  - `bench_func` materializes command via `templater.gen(...)`, runs with `shell=True`, parses qemu-img runtime text.
  - Stores `results.json` and prints formatted table.
- **Dependencies**: `table_templater.Templater`, `simplebench`, `results_to_text`, `subprocess`, `re`, `json`.
- **Integration role**: Flexible meta-runner for rapid test matrix creation without writing Python per scenario.
- **Risks/quirks**:
  - `shell=True` executes template text directly; unsafe for untrusted input.
  - Parsing depends on exact `qemu-img bench` output phrase.
- **Study notes**: This is the highest-leverage entry for ad hoc experiments once templating syntax is understood.

---

### `sources/virtualization-containers/qemu/scripts/simplebench/results_to_text.py`
- **Purpose**: Converts `simplebench` structured results into readable comparison tables with stdev and percentage deltas.
- **Important symbols/config**:
  - `format_value`, `result_to_text` for cell rendering.
  - `results_dimension` enforces single metric across table (`seconds` or `iops`).
  - `results_to_text` adds optional A/B/C column aliases and per-row inter-column diff lines.
- **Dependencies**: `tabulate`, `math`.
- **Integration role**: Shared reporting layer used by benchmark scripts.
- **Risks/quirks**:
  - Assertions can abort on malformed/inconsistent result structures.
  - If all cells fail and no `dimension` appears, dimension assertion path is fragile.
- **Study notes**: Diff-row logic compares each column against all previous columns, not just baseline column A.

---

### `sources/virtualization-containers/qemu/scripts/simplebench/simplebench.py`
- **Purpose**: Core mini-framework to run benchmark matrices and compute summary statistics.
- **Important symbols/config**:
  - `bench_one`: repeated runs, optional warmup (`initial_run`), slow-run cutoff, average/stdev, failed-run count.
  - `bench`: iterates env×case matrix and builds nested result table.
  - Contract: `test_func` should return `{'seconds':...}` or `{'iops':...}` or `{'error':...}`.
- **Dependencies**: `statistics`, `subprocess`, `time`.
- **Integration role**: Foundation library consumed by all scripts in this directory.
- **Risks/quirks**:
  - `drop_caches` parameter is effectively ignored in `bench_one`; `do_drop_caches()` is always called before runs (and warmup), requiring privileges and potentially surprising behavior.
  - Uses `shell=True` for cache drop command.
- **Study notes**: Metric precedence favors `iops` when both present; mixed success/failure runs still produce averages from successful subset.

---

### `sources/virtualization-containers/qemu/scripts/simplebench/table_templater.py`
- **Purpose**: Parses and expands row/column switch syntax for template-driven benchmark command generation.
- **Important symbols/config**:
  - Lark grammar:
    - Column switch: `{a|b|...}`
    - Row switch: `[x|y|...]`
    - Text excludes metacharacters.
  - `Templater.columns`/`rows`: Cartesian products of all column/row switches.
  - `Templater.gen(column, row)`: reconstructs template with selected variants.
- **Dependencies**: `lark`, `itertools`.
- **Integration role**: Parser backend for `img_bench_templater.py`.
- **Risks/quirks**:
  - No escaping mechanism for literal `{`, `}`, `[`, `]`, `|` in text.
  - Parse failures are not wrapped with custom error handling.
- **Study notes**: The expansion model is deterministic and product-based; complexity grows multiplicatively with each switch.

