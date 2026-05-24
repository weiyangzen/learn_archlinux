# Research: sources/base-system/glibc/benchtests/scripts/benchout_strings.schema.json

Source group: `group-002255-6a62a8fcab65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/benchtests/scripts/bench.py`
- **Purpose**: Generates C benchmark driver source for a target function from `<func>-inputs` metadata/data files, then relies on `bench-skeleton.c` for execution/reporting.
- **Important symbols/config**:
  - Templates: `DEFINES_TEMPLATE`, `STRUCT_TEMPLATE`, `ARGS_TEMPLATE`, `VARIANTS_TEMPLATE`, `EPILOGUE`.
  - Core flow: `main -> parse_file -> gen_source`, with `_print_arg_data` for argument-bearing functions.
  - Directive keys: `name`, `args`, `includes`, `include-sources`, `ret`, `init`.
  - Special argument syntax: `<...*>` marks output-pointer arguments and emits static `outN` storage.
- **Dependencies**: Python stdlib (`sys`, `os`, `itertools`) and external C include `bench-skeleton.c`; requires per-function input file `<func>-inputs`.
- **Integration role**: Build-time codegen bridge from declarative benchmark input format to executable C microbench harness code.
- **Risks**:
  - Minimal directive validation (`directives[d_name] = ...`) can accept unexpected directive names.
  - Division-by-zero/typing assumptions are deferred to generated C and runtime behavior.
  - Comment notes potential return-type/latency-arg incompatibility (`latarg` trick).
- **Study notes**:
  - Variant partitioning is first-class (`name`-scoped input sets).
  - `ret` handling deliberately prevents optimization by using volatile/global state.
  - Error exits use BSD-style `os.EX_*`.

### `sources/base-system/glibc/benchtests/scripts/benchout.schema.json`
- **Purpose**: JSON schema for generic benchmark output validation.
- **Important symbols/config**:
  - Required top-level keys: `timing_type`, `functions`.
  - Function name pattern: `^[_a-zA-Z][_a-zA-Z0-9]+$`.
  - Variant key pattern: `^[_a-zA-Z0-9,=.-]*$`.
  - Required per-variant fields: `duration`, `iterations`; optional stats/timing arrays.
  - Strictness: `additionalProperties: false` at multiple levels.
- **Dependencies**: Consumed by `jsonschema` via `import_bench.parse_bench` and CLI scripts.
- **Integration role**: Contract for benchmark producers/consumers (`compare_bench.py`, `validate_benchout.py`).
- **Risks**:
  - Numeric fields all `number`; no minimum/semantic constraints (e.g., negative timings not schema-rejected).
  - Regex for variant names may reject unexpected real-world naming conventions.
- **Study notes**: Good baseline schema for machine comparison workflows; strict property closure helps catch format drift early.

### `sources/base-system/glibc/benchtests/scripts/benchout_strings.schema.json`
- **Purpose**: JSON schema for string-benchmark-specific output structure.
- **Important symbols/config**:
  - Top-level required: `timing_type`, `functions`.
  - Per-function required structure effectively includes `bench-variant`, `ifuncs`, `results` (though not in explicit `required` list).
  - `results[*]` requires at least `timings` plus one other property (`minProperties: 2` + `additionalProperties` typed as number/string).
- **Dependencies**: Used by `compare_strings.py` and `plot_strings.py` through `jsonschema`.
- **Integration role**: Defines expected multi-ifunc, multi-attribute result model for string routine benchmarks.
- **Risks**:
  - Missing explicit `required` array under function object means absent `bench-variant`/`ifuncs`/`results` may pass schema unexpectedly.
  - Flexible `additionalProperties` in result items can hide typoed attribute names.
- **Study notes**: Designed for extensible parameter metadata while preserving mandatory timing vector.

### `sources/base-system/glibc/benchtests/scripts/compare_bench.py`
- **Purpose**: Compares two generic benchmark result files; emits threshold-based regressions/improvements and optional scatter plots.
- **Important symbols/config**:
  - Core comparison: `compare_runs`, `do_compare`.
  - Preprocessing: `bench.parse_bench`, per-variant timing sort, then `bench.compress_timings`.
  - CLI options: `--schema`, `--threshold` (default `10.0`), `--stats` (default `"min mean"`).
  - Plot output: per function/variant PNG (`plot_graphs`).
- **Dependencies**: `import_bench`, `jsonschema` (indirect), `matplotlib/pylab`, argparse/stdlib.
- **Integration role**: Post-processing tool for regression triage between two runs.
- **Risks**:
  - Assumes identical function/variant topology between files; no guard for missing keys.
  - Percentage calculations divide by baseline values; zero values silently skipped.
  - Uses `pylab` directly (legacy style), and always generates plots in `main`.
- **Study notes**: Compression before comparison changes granularity; useful for noise reduction but can mask outlier-level differences.

### `sources/base-system/glibc/benchtests/scripts/compare_strings.py`
- **Purpose**: Tabular comparator for string benchmark outputs across IFUNC implementations, with optional graphing and geometric means.
- **Important symbols/config**:
  - Validation/parser: `parse_file` (schema + benchmark JSON).
  - Reporting engine: `process_results`.
  - Graphing helper: `draw_graph`.
  - CLI: required `-a/-i/-s`; optional `-f`, `-b`, `-g`, `--no-diff`, `--no-header`, `--gmean`.
- **Dependencies**: `json`, `jsonschema`, `matplotlib/pylab`, `math`, argparse.
- **Integration role**: Human-readable comparison tool specialized for string benchmark dimensions/attributes.
- **Risks**:
  - Broad `except:` in `parse_file` obscures specific failure reasons (prints shallow traceback).
  - Assumes timing vectors align with selected ifunc indexing; malformed input can produce misleading output.
  - Geometric mean uses logs without explicit guard for non-positive timings.
- **Study notes**: Baseline selection logic (`-b` or first selected function) is central to interpreting percentage deltas.

### `sources/base-system/glibc/benchtests/scripts/import_bench.py`
- **Purpose**: Shared utilities for loading/validating benchmark JSON and compressing timing series.
- **Important symbols/config**:
  - `parse_bench`: schema validation entrypoint.
  - `do_for_all_timings`: iterator over function/variant timing arrays.
  - `compress_timings` + `split_list`: clusters sorted timing values into representative means.
  - `mean`: lightweight replacement for NumPy average.
- **Dependencies**: `json`, `jsonschema`.
- **Integration role**: Core shared library used by comparators/validators; centralizes schema validation and timing normalization.
- **Risks**:
  - `split_list` assumes timing lists are pre-sorted ascending for intended grouping behavior.
  - In-place mutation of benchmark dict may surprise callers expecting original raw timings.
- **Study notes**: The clustering rule (`avg > 0.75 * current_max`) is a heuristic to reduce noise while preserving shape tiers.

### `sources/base-system/glibc/benchtests/scripts/plot_strings.py`
- **Purpose**: Produces plots for string microbenchmark JSON in multiple modes (`time`, `rel`, `max`, `thru`) with recursive variant traversal.
- **Important symbols/config**:
  - Plot mode helpers: `plotTime`, `plotRelative`, `plotMax`, `plotThroughput`.
  - Shared rendering: `finishPlot`.
  - Recursive traversal: `plotRecursive` handles nested `"variants"` and leaf `"results"`.
  - CLI controls baseline/ifunc subset/key/axis scale/output format/resolution.
- **Dependencies**: `numpy`, `matplotlib`, `jsonschema`, stdlib.
- **Integration role**: Visualization endpoint for string benchmark datasets, including hierarchical benchmark configurations.
- **Risks**:
  - Heavy reliance on global `args`/`plt` inside helpers complicates reuse/testing.
  - `args.ifuncs` handling is subtle (`default="all"` string path vs explicit list).
  - Baseline lookup in `rel` mode can fail if requested name not present.
- **Study notes**:
  - Uses geometric mean across repeated measurements per parameter.
  - Automatically switches to log x-scale for variant names in `log_variants` (`"powers of 2"`).

### `sources/base-system/glibc/benchtests/scripts/validate_benchout.py`
- **Purpose**: CLI validator for benchmark output JSON against a schema, returning meaningful exit codes/messages.
- **Important symbols/config**:
  - Entry: `main(args)` expects exactly two args: benchmark file and schema file.
  - Uses `bench.parse_bench` and catches `ValidationError`, `SchemaError`, JSON decode, and I/O errors.
  - Graceful fallback: if `import_bench` import fails, exits success to avoid breaking benchmark target.
- **Dependencies**: `import_bench` (and thus `jsonschema`), stdlib `json/sys/os`.
- **Integration role**: CI/build gate utility for output format correctness, but intentionally non-fatal when validator stack is unavailable.
- **Risks**:
  - Import failure returns success, which can hide missing validation capability in environments lacking dependencies.
  - Only validates structure/schema, not semantic sanity of values.
- **Study notes**: Exit-code strategy is deliberately build-system friendly (`os.EX_*`), separating usage/data/schema/OS-file failures.

