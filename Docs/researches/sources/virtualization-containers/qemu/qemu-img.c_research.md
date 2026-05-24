# Research: sources/virtualization-containers/qemu/qemu-img.c

Source group: `group-036050-6fe89cbfb10b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/qemu-img.c`

**Purpose**
- Implements the full `qemu-img` CLI utility: argument parsing, command dispatch, and command handlers for image lifecycle operations (`create`, `check`, `convert`, `commit`, `rebase`, `resize`, `info`, `map`, `snapshot`, `bitmap`, `measure`, `bench`, `dd`, `amend`, `compare`).
- Acts as a thin-to-medium orchestration layer over QEMU block APIs (`bdrv_*`, `blk_*`, block jobs, QMP bitmap APIs), not a pure filesystem/image-format implementation itself.

**Important Symbols / Configuration**
- Core command registry:
  - `img_cmd_t`, `img_cmds[]`, `main()` dispatch by command name.
- Shared option/output helpers:
  - `parse_output_format()`, `accumulate_options()`, `img_open()/img_open_file()/img_open_opts()`, `cmd_help()`, `error_exit()`.
- Default behavior:
  - `BDRV_DEFAULT_CACHE = "writeback"` (explicitly optimized for utility speed over strict integrity).
  - `OutputFormat` (`human`/`json`) used across multiple commands.
- Convert pipeline internals:
  - `ImgConvertState` + coroutine worker model (`convert_co_do_copy`, `convert_do_copy`).
  - `MAX_COROUTINES=16`, `IO_BUF_SIZE=2 MiB`, sparse/compression/copy-range/salvage logic.
- Other key structs:
  - `BenchData` (`bench` async queue workload),
  - `ImgBitmapAction` (`bitmap` operation queue).

**Dependencies**
- QEMU platform/core: main loop, error/logging, tracing, module init.
- Block subsystem: `block_int.h`, `blockjob.h`, `dirty-bitmap.h`, block graph querying/status APIs.
- QAPI/QMP: object visitors + JSON output, bitmap QMP commands, graph/info data models.
- Coroutines + async I/O primitives for high-throughput convert/bench paths.
- Throttling subsystem for rate-limited convert.

**Integration Role**
- User-facing control plane for disk image workflows in the QEMU ecosystem.
- Bridges CLI semantics to block layer/QMP operations with consistent progress/error behavior.
- Uses graph read locks and explicit inactivation in multiple commands to align with block graph lifecycle and safe teardown expectations.

**Risks / Fragility Points**
- Large monolithic file with many command-specific parsers increases maintenance drift risk.
- Safety/perf tradeoff defaults (`writeback`, salvage zero-filling, `--force-share`) can surprise users if misunderstood.
- Complex convert state machine (sparse detection, compression alignment, copy offload fallback, ordered writes) is correctness-sensitive.
- Mixed locking/async patterns (`GRAPH_RDLOCK`, job locks, coroutine scheduling) are subtle and error-prone if modified.
- Error/cleanup control flow is mostly `goto`-based; resource-leak/regression risk is non-trivial when extending paths.
- Return codes differ by command (`check` uses specific status codes like `2`, `3`, `63`), so callers/scripts must not assume uniform semantics.

**Study Notes**
- Best entry points for comprehension:
  1. `main()` + `img_cmds[]` (command map)
  2. `img_open*()` helpers (common open semantics)
  3. `img_convert()` + `convert_*` coroutine path (most complex)
  4. `img_rebase()` and `img_commit()` (backing-chain semantics)
- For behavior audits, track:
  - `--image-opts` vs explicit `--format`,
  - cache mode parsing (`bdrv_parse_cache_mode`),
  - quiet/progress interactions,
  - bitmap QMP operations and persistent bitmap constraints.

