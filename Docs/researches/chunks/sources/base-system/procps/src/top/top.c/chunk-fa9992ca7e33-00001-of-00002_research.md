### `sources/base-system/procps/src/top/top.c` (Chunk `00001/00002`)

**Purpose**
- Core implementation of `top` UI/runtime: terminal setup, signal lifecycle, libprocps data collection, task/cpu/memory formatting, interactive command handling, config load/save, and multi-window rendering.
- This chunk covers startup-to-render pipeline foundations plus most interactive subsystems; it ends mid-`task_show()` field rendering switch.

**Important symbols and configuration**
- Global runtime/state:
  - Terminal/capability state: `Tty_*`, `Cap_*`, `Cursor_state`, `Screen_cols/rows`, `Pseudo_screen`.
  - Config state: `Rc`, `Rc_virgin`, `Rc_name`, `Rc_questions`, `Rc_compatibilty`.
  - Window model: `Winstk[GROUPSMAX]`, `Curwin`, window flags/macros (`CHKw`, `TOGw`, etc. via headers).
  - Data backends: `Pids_ctx`, `Stat_ctx`, `Mem_ctx` and reap/select outputs (`Pids_reap`, `Stat_reap`, `Mem_stack`).
- Field model:
  - `Fieldstab[]` maps UI fields (`EU_*`) to `enum pids_item`, default width/alignment/scale.
  - Includes pseudo fields (`eu_CMDLINE`, `eu_TREE_*`, etc.) used for conditional data fetch/render.
- Compile-time behavior flags heavily alter logic:
  - Threading (`THREADED_CPU/MEM/TSK`), UTF-8 behavior, column header mode, forest mode variants, graph styles, scaling modes, legacy compatibility blocks, etc.

**Dependencies**
- System libs: `curses/term`, `termios`, `pthread/semaphore`, `signal`, `ioctl`, stdio/stdlib/string/time.
- procps-ng APIs: `pids.h`, `stat.h`, `meminfo.h`, plus helpers like `procps_hertz_get`, `procps_pids_reap/select/reset`, `procps_stat_reap`.
- Project headers: `top.h`, `top_nls.h`, `nls.h`, `signals.h`, `fileutils.h`, and macro-heavy window/field definitions.

**Integration role**
- Acts as orchestration layer between:
  - Kernel/proc data (`libprocps`) and
  - User-facing terminal UI (ncurses/terminfo), plus
  - Persistent user config (rc files), inspect pipelines, filters, and runtime key commands.
- `calibrate_fields()`, `build_headers()`, and `task_show()` are key integration points coupling selected metrics to visible columns and fetch sets.
- Threaded refresh workers (`cpus_refresh`, `memory_refresh`, `tasks_refresh`) feed frame rendering, synchronized by semaphores when enabled.

**Risks and sharp edges**
- Very high global-state coupling; behavior depends on many mutable globals and compile-time macros.
- Signal safety is mixed: some handlers call routines with non-async-signal-safe internals (acknowledged in comments).
- Many static shared buffers (`fmtmk`, format helpers) are non-reentrant and easy to misuse if call chains nest unexpectedly.
- Dynamic buffers often grow-only (`Pseudo_screen`, forest arrays), which is safe but can retain peak memory.
- `Inspect` pipe mode executes rc-configured shell commands (`popen`): useful but security-sensitive.
- Complex rc backward-compat transforms (`cfg_xform`, multi-version parsing) are fragile and hard to validate exhaustively.
- Filter comparisons may be lexical (string-based `<`/`>`) rather than numeric, depending on field and formatting path.

**Study notes**
- Read in this order for comprehension:
  1. Startup/control flow: `before` → `configs_reads`/`parse_args` → `signals_set`/`whack_terminal` → `wins_stage_*`.
  2. Data plane: `Fieldstab`, `calibrate_fields`, `*_refresh` workers.
  3. Render plane: `summary_show`, `do_cpus`, `do_memory`, `task_show`.
  4. Interaction plane: `do_key` + `keys_*` helpers.
  5. Advanced features: forest (`forest_*`), inspect (`insp_*`), other filters (`osel_*`).
- Chunk ends during `task_show()` case handling; remaining field render logic and main loop likely continue in chunk `00002/00002`.
