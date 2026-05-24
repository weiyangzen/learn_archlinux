# Research: sources/base-system/glibc/benchtests/acospif-inputs

Source group: `group-002210-34f101ae5075`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/base-system/glibc/benchtests/Makefile](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/benchtests/Makefile)
- **Purpose:** Central build/run orchestration for glibc microbenchmarks (`make bench`), including function benches, benchsets, malloc/thread variants, locale setup, and JSON output generation.
- **Important symbols/configuration:** `bench-math`, `bench-pthread`, `bench-resolv`, `bench-string`, `*-benchset`, `BENCHSET` filtering/validation, `BENCH_DURATION` default `1`, `USE_CLOCK_GETTIME`, `USE_RDTSCP`, `STATIC-BENCHTESTS`, `.NOTPARALLEL`, `bench-func` JSON pipeline (`bench.out`, schema validation).
- **Dependencies:** `../Makeconfig`, `../Rules`, `../gen-locales.mk`, `scripts/bench.py`, `scripts/validate_benchout.py`, `scripts/benchout.schema.json`, `json-lib.o`, libc/libm/thread libs (static or shared mode).
- **Integration role:** Converts `%-inputs` files into generated `bench-%.c`, links executables, runs all selected benches, and normalizes output contract (`bench.out` JSON + per-bench `.out` files).
- **Risks:** Documentation drift risk is visible (this Makefile defaults to 1s and replaces `bench.out`, while README text says 10s and append behavior). `BENCHSET` name filtering is strict; typoed set names fail hard. Cross-builds skip locale-dependent generation paths.
- **Study notes:** Read this first for execution semantics, then read README for intent, then inspect `scripts/bench.py` and schema for exact generated code/output structure.

## FILE: [sources/base-system/glibc/benchtests/README](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/benchtests/README)
- **Purpose:** User/developer guide for running benchtests, selecting subsets, cross-target workflows, static builds, and adding new function/benchset inputs.
- **Important symbols/configuration:** `make bench`, `bench-clean`, `BENCH_DURATION`, `USE_CLOCK_GETTIME`, `USE_RDTSCP`, `STATIC-BENCHTESTS=yes`, `BENCHSET`, input directives (`## args`, `## ret`, `## includes`, `## include-sources`, `## init`, `## name`), workload naming convention `workload-<name>`.
- **Dependencies:** Assumes glibc build deps and Python; references `benchtests/scripts/compare_strings.py`.
- **Integration role:** Defines the contract that input files and Makefile-driven generation follow; explains why some files carry multiple named workloads.
- **Risks:** Contains likely stale statements versus current Makefile behavior (duration/output handling). Also mentions Python 2.7+ wording, which may be outdated for modern toolchains.
- **Study notes:** Treat as conceptual spec, but verify operational details against Makefile/scripts before changing automation.

## FILE: [sources/base-system/glibc/benchtests/acos-inputs](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/benchtests/acos-inputs)
- **Purpose:** Fixed input corpus for `acos(double)` microbenchmark generation.
- **Important symbols/configuration:** `## args: double`, `## ret: double`, `## includes: math.h`; then a very large list of hex-float literals in the valid `acos` domain.
- **Dependencies:** Consumed by `scripts/bench.py` via Makefile rule `bench-%.c: %-inputs`.
- **Integration role:** Supplies deterministic workload data for one generated benchmark function unit (no explicit `## name`, so single workload stream).
- **Risks:** Coverage appears random-heavy; edge-case representativeness (NaN/Inf/exact boundary probes) depends on whether dedicated cases are present elsewhere. Large static lists are hard to review and easy to corrupt by formatting edits.
- **Study notes:** Use as baseline corpus for regression/perf comparability; if extending, preserve directive format and literal style.

## FILE: [sources/base-system/glibc/benchtests/acosf-inputs](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/benchtests/acosf-inputs)
- **Purpose:** Input corpus for `acosf(float)` benchmarking.
- **Important symbols/configuration:** `## args: float`, `## ret: float`, `## includes: math.h`, named workload `## name: workload-core-math1`, hex-float values (comment indicates random in `[-1,1]`).
- **Dependencies:** Parsed by bench input generator (`bench.py`), built/run via Makefile bench targets.
- **Integration role:** Float variant of acos workload; explicit workload name means output is tagged distinctly in bench JSON.
- **Risks:** Single named workload may hide behavior differences across subdomains unless more names are added; float-only data may underrepresent double-path edge complexity.
- **Study notes:** Compare with `acos-inputs` to study precision-dependent performance differences.

## FILE: [sources/base-system/glibc/benchtests/acosh-inputs](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/benchtests/acosh-inputs)
- **Purpose:** `acosh(double)` benchmark dataset.
- **Important symbols/configuration:** `## args: double`, `## ret: double`, `## includes: math.h`, `## name: workload-random`, comment indicates random range `[1.00, 21.00]`.
- **Dependencies:** Same bench generation pipeline (`bench.py` + Makefile).
- **Integration role:** Provides deterministic positive-domain inputs matching `acosh` valid region (x >= 1) for repeatable microbench runs.
- **Risks:** Focused mid-range random values may miss numerically sensitive zones near exactly `1.0` or very large magnitudes.
- **Study notes:** Good candidate for adding additional named workloads if precision-path bifurcations near boundaries need isolation.

## FILE: [sources/base-system/glibc/benchtests/acoshf-inputs](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/benchtests/acoshf-inputs)
- **Purpose:** `acoshf(float)` benchmark dataset.
- **Important symbols/configuration:** `## args: float`, `## ret: float`, `## includes: math.h`, `## name: workload-random-1-21`, random values targeting `[1,21]`.
- **Dependencies:** Consumed by generated bench source path like other `*-inputs`.
- **Integration role:** Float-domain sibling to `acosh-inputs`, enabling precision-specific benchmark comparisons under same nominal input interval.
- **Risks:** Named workload is single-bucket random; edge-focused or trace-focused behavior may not be visible without extra workloads.
- **Study notes:** Keep workload naming convention consistent with README guidance when adding alternate traces/ranges.

## FILE: [sources/base-system/glibc/benchtests/acospi-inputs](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/benchtests/acospi-inputs)
- **Purpose:** Input corpus for `acospi(double)` benchmark (angle scaled by π).
- **Important symbols/configuration:** `## args: double`, `## ret: double`, `## includes : math.h` (note spacing), `## name: workload-core-math1`, random domain comment `(-1,1)`, hex-float literals.
- **Dependencies:** Parsed by bench input parser; benchmark is only built when `acospi` exists in selected bench list/architecture support.
- **Integration role:** Exercises nonstandard/libm-extension path separately from plain `acos`, with its own workload label in output.
- **Risks:** Directive formatting (`includes :`) could be parser-sensitive if parser expects exact tokenization; worth confirming parser tolerance before edits.
- **Study notes:** Compare against `acos-inputs` and `acospif-inputs` to isolate overhead/implementation differences of π-scaled API.

## FILE: [sources/base-system/glibc/benchtests/acospif-inputs](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/benchtests/acospif-inputs)
- **Purpose:** Input corpus for `acospif(float)` benchmark.
- **Important symbols/configuration:** `## args: float`, `## ret: float`, `## includes: math.h`, named workload `## name: workload-random`, random values in `[-1,1]`.
- **Dependencies:** Same Makefile-driven generation and run pipeline.
- **Integration role:** Float π-scaled acos benchmark dataset; complements `acospi-inputs` for precision and ABI path comparisons.
- **Risks:** Large random-only corpus can obscure targeted worst-case behavior near `±1` unless separately named boundary workloads are added.
- **Study notes:** Use alongside `acosf-inputs` to separate effects from function semantics (`acos` vs `acospi`) from effects of precision (`float` vs `double`).

