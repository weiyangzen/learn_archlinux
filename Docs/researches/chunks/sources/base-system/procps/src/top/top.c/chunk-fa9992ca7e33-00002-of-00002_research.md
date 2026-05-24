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
