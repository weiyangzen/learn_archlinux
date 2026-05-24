# Research: sources/multimedia/sof/tools/CMakeLists.txt

Source group: `group-026134-c75a12df78cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/tools/CMakeLists.txt`

**Purpose**
- Top-level CMake entry for SOF host-side tools build.
- Enforces out-of-source builds and orchestrates tool/test subprojects.

**Important symbols/configuration**
- `cmake_minimum_required(VERSION 3.13)`: baseline CMake feature level.
- In-source build guard:
  - Compares `CMAKE_CURRENT_SOURCE_DIR` vs `CMAKE_CURRENT_BINARY_DIR`.
  - Fails with `message(FATAL_ERROR ...)` and cleanup guidance.
- `project(SOF_TOOLS C)`: declares C-only project scope.
- Build type defaulting:
  - If neither `CMAKE_BUILD_TYPE` nor multi-config `CMAKE_CONFIGURATION_TYPES` is set, forces `Debug`.
- `SOF_ROOT_SOURCE_DIRECTORY="${PROJECT_SOURCE_DIR}/.."`: shared root pointer for subprojects.
- Subdirectory order:
  - `topology` first (explicit note says it is very verbose, assuming `-j1`).
  - Then `test`, `probes`, `logger`, `ctl`.

**Dependencies**
- CMake >= 3.13.
- Build graph depends on each listed subdirectory having valid CMake definitions.

**Integration role**
- Aggregates all tool components into one build entrypoint for SOF tooling workflows (topology generation/testing, probes, logging, controls).

**Risks / caveats**
- Forced `Debug` can surprise users expecting optimized defaults.
- Hard failure on in-source builds is correct but can block newcomers if they ignore instructions.
- Ordering assumptions tied to verbosity and `-j1`; may be less meaningful for parallel builds.

**Study notes**
- Next inspection points: each subdir `CMakeLists.txt` for targets/install rules and any shared variables that consume `SOF_ROOT_SOURCE_DIRECTORY`.
- Check whether top-level install/export behavior is centralized or distributed across subprojects.

---

## FILE: `sources/multimedia/sof/tools/README.md`

**Purpose**
- User-facing overview and usage guide for SOF development/test/debug tools.
- Documents build flow and key utilities: `sof-logger`, `sof-coredump-reader`, tests, and host `testbench`.

**Important symbols/configuration**
- Build instructions:
  - `mkdir build_tools && cd build_tools && cmake .. && make && make install`.
- `sof-logger` data model:
  - Consumes firmware trace stream (`/sys/kernel/debug/sof/etrace` default).
  - Resolves log entries via `.ldc` file containing `snd_sof_logs_header` + `.static_log_entries`.
  - `.static_log_entries` originates from firmware ELF section.
- `sof-logger` notable options:
  - `-l` LDC file, `-i` input file, `-o` output file, `-t` alternate trace source, `-p` stdin, `-u` UART, `-c` timestamp clock MHz, `-e/-v` fw version checks, `-s` state snapshot.
- `sof-coredump-reader.py`:
  - Parses dump binary, can emit human-readable call stack and gdb-friendly addresses.
  - Supports `ARCH` selection (`LE64bit`, `LE32bit`), verbosity, stdin/stdout/file I/O.
- `sof-coredump-to-gdb.sh`:
  - Example pipeline into `xt-gdb`.
- Tests/testbench:
  - `make tests` for test config generation.
  - `rebuild-testbench.sh` and `host-testbench.sh` for host testbench build/run.
  - Declared limitations: simple volume topologies; input/output format must match.

**Dependencies**
- Toolchain: `cmake`, `make`.
- Runtime inputs: SOF firmware artifacts (`*.ldc`, firmware ELF), kernel debugfs trace/version nodes.
- Python runtime for `sof-coredump-reader.py`.
- External debugger workflow with `xt-gdb` for coredump symbolization.

**Integration role**
- Connects firmware build outputs and runtime trace/coredump artifacts to host-side debugging and validation.
- Serves as onboarding doc tying together logger/debug/testbench workflows around the tool build.

**Risks / caveats**
- README commands may drift from current CMake best practices (`make` vs `cmake --build`), depending on project evolution.
- Paths under `/sys/kernel/debug/sof/*` are environment/kernel-config dependent.
- Correctness of `sof-logger` output hinges on matching `.ldc` and firmware version/build.
- Testbench limitations narrow coverage; may not represent full topology behaviors.

**Study notes**
- Verify current scripts/options in actual tool sources to detect doc drift.
- Correlate README-described structs/sections with implementation files (`logger_convert.c`, trace parsing code) for exact parsing assumptions.
- Review testbench scripts to understand required host libs and reproducibility constraints.

