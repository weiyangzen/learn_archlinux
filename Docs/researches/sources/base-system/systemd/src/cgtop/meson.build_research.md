# Research: sources/base-system/systemd/src/cgtop/meson.build

Source group: `group-008603-7884c1b9ffc1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/cgtop/cgtop.c`

**Purpose**
- Implements `systemd-cgtop`: an interactive/batch “top-like” monitor for cgroups.
- Collects and displays per-cgroup tasks/process counts, CPU, memory, and I/O usage with sorting and keyboard controls.

**Important symbols / configuration**
- `Group` struct: cached per-cgroup metrics plus validity flags and previous-sample state (`cpu_*`, `io_*`) for rate calculations.
- Global CLI/runtime knobs:
  - Traversal/display: `arg_depth`, `arg_order`, `arg_delay`, `arg_iterations`, `arg_batch`, `arg_raw`.
  - Scope: `arg_machine`, `arg_root`.
  - Counting mode: `arg_count` (`COUNT_PIDS`, `COUNT_ALL_PROCESSES`, `COUNT_USERSPACE_PROCESSES`), `arg_recursive`.
  - CPU display mode: `arg_cpu_type` (`CPU_PERCENTAGE` vs `CPU_TIME`).
- Key functions:
  - Sampling: `process_memory()`, `process_io()`, `process_cpu()`, `process()`, recursive `refresh()`.
  - Presentation: `group_compare()`, `display()`.
  - Control flow: `parse_argv()`, interactive `loop()`, `run()`.
- Root-cgroup special handling: `is_root_cgroup()` uses `detect_container()` + `empty_or_root()` to decide whether to read from `/proc` fallback instead of cgroup files.

**Dependencies**
- Heavy reuse of systemd internal helpers: cgroup APIs (`cg_*`), procfs utilities, parsing/formatting, terminal handling, hashmap/sort/memory utilities.
- Reads cgroup v2-style files (`memory.current`, `io.stat`, `cpu.stat:usage_usec`, `pids.current`) and `/proc` for root special cases.
- Uses monotonic time for CPU/IO rate derivation.

**Integration role**
- CLI binary entrypoint via `DEFINE_MAIN_FUNCTION(run)`.
- Participates in systemd tooling set for operational introspection of resource usage by control groups, including machine/root selection support.

**Risks / edge cases**
- Root-cgroup detection under cgroup namespaces is heuristic (container check); can misclassify niche setups.
- Missing controllers/files (`ENOENT`, `ENXIO`) silently degrade metrics; output may show `-` without hard failure.
- First iteration has no CPU/IO rate baseline; validity flags delay non-zero rate display.
- Recursive process summing applies only in process-count modes, not `COUNT_PIDS`; behavior differences can surprise users.
- Interactive loop depends on TTY behavior and timing; very small delays may increase overhead/noise.

**Study notes**
- Data lifecycle uses two hashmaps (`a`/`b`) swapped each iteration to retain prior samples for delta computations.
- Ordering enforces parent-before-child in most modes for tree readability.
- `--cpu` optional arg behavior: bare `--cpu` toggles to time mode.
- `run()` clamps counting mode based on available controllers (`cg_mask_supported`) and auto-selects iteration defaults for TTY vs non-TTY.

---

## FILE: `sources/base-system/systemd/src/cgtop/meson.build`

**Purpose**
- Build definition that registers `systemd-cgtop` executable.

**Important symbols / configuration**
- Adds one entry to `executables` using `executable_template`:
  - `'name': 'systemd-cgtop'`
  - `'public': true`
  - `'sources': files('cgtop.c')`

**Dependencies**
- Relies on project-wide Meson `executable_template` and build plumbing from parent build files.

**Integration role**
- Hooks `cgtop.c` into the systemd build so the `systemd-cgtop` binary is produced and exposed as a public executable.

**Risks / edge cases**
- Minimal file; primary risk is indirect (template changes upstream affecting flags/install behavior).

**Study notes**
- No extra local compile options or source splits here; all behavior is centralized in `cgtop.c` and global Meson templates.

