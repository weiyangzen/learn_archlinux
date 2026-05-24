# Research: sources/base-system/procps/src/top/top.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/procps/src/top/top.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/procps/src/top/top.c/chunk-fa9992ca7e33-00001-of-00002_research.md` |
| 2 | 262144-276943 | `Docs/researches/chunks/sources/base-system/procps/src/top/top.c/chunk-fa9992ca7e33-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-fa9992ca7e33-00001-of-00002`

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

### Chunk 2: `chunk-fa9992ca7e33-00002-of-00002`

## `sources/base-system/procps/src/top/top.c` (chunk `...00002-of-00002`) — Research Notes

### Purpose
This chunk is the display/update core for `top`:
- Finishes per-task row rendering in `task_show`.
- Ensures window start position (`begtask`) points to a visible task via `window_hlp`.
- Renders task rows per window in `window_show` (with sorting/filtering).
- Orchestrates a full frame refresh in `frame_make`.
- Runs the main event loop in `main`.

### Important symbols and configuration
- Field rendering switches on `EU_*` items (memory, I/O, CPU time, identity, command, cgroup/env, etc.) with type-specific formatters like `scale_mem`, `scale_num`, `scale_pcnt`, `scale_tics`, `make_str`, `make_str_utf8`.
- Visibility/filter controls use many window flags/macros: `CHKw`, `SETw/OFFw`, `Show_*` flags (`Show_FOREST`, `Show_IDLEPS`, `Show_CTIMES`, `Show_HIROWS`, `View_SCROLL`, `Show_TASKON`), and `NOPRINT_xxx`.
- Sorting path: `procps_pids_sort(Pids_ctx, q->ppt, PIDSmaxt, item, order)` with special remaps for `PIDS_CMDLINE` and `PIDS_TICS_ALL_C`.
- Frame/layout controls: `Rc.mode_altscr`, `rc.maxtasks`, `GROUPSMAX`, `Max_lines`, `SCREEN_ROWS`, `Msg_row`.
- Interactive/batch split: `Batch` toggles input handling and output clearing behavior.

### Dependencies
- Procps data/model APIs: `procps_pids_sort`, `PIDS*` symbols, per-field access macros/functions.
- Sampling backends: `tasks_refresh`, `cpus_refresh`, `memory_refresh`; optional threaded mode via semaphores (`THREADED_*`, `sem_post`).
- Terminal/capability layer: `putp`, `tgoto`-style helpers (`Cap_home`, `Cap_clr_eol`, `Cap_nl_clreos`, `Caps_endline`, `Cap_can_goto`), row coloring/highlighting.
- Input/signal loop: `ioa`, `iokey`, `do_key`, `Frames_signal`, `BREAK_*`, `pselect`.

### Integration role
This code is the runtime “glue” between sampled system/process data and terminal UI:
- Converts raw per-process fields into printable rows.
- Applies sort, forest mode, idle filtering, and user-selection filtering.
- Allocates screen space across windows and keeps viewport stable/valid.
- Executes a refresh loop that responds to delays, signals, and keyboard input.

### Risks and edge cases
- Rendering/highlight path mutates row buffers in place (`row[ofs] = '\0'`) and uses sentinel overwrite (`rbuf[0] = '!'`); correctness depends on careful buffer invariants.
- `window_hlp` uses directional scan plus `goto`; subtle regressions possible around `focus_pid` ranges and “no visible task” scenarios.
- `frame_make` has many stateful branches (batch/non-batch, alt screen, threaded/non-threaded), making refresh-order bugs likely.
- `timespec` nanoseconds derive from float math; precision/rounding issues are possible for unusual delay values.

### Study notes
- Best flow to trace: `main` -> `frame_make` -> `window_show` -> `task_show`.
- Verify how `mkVIZyes/mkVIZoff` and `begnext` interact with scrolling keys in adjacent code.
- Cross-check definitions of `rSv`, `wins_usrselect`, `forest_*`, and `AUTOX_*` earlier in file for buffer sizing and autosize behavior.
- Test scenarios worth reproducing: no tasks matched, `Show_IDLEPS` off, forest+focus mode, find/highlight with short/empty search strings, and batch mode output cleanup.
