# Research: sources/graphics/xserver/hw/xfree86/utils/gtf/gtf.c

Source group: `group-022410-6c0bb6311a5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/xserver/hw/xfree86/utils/gtf/.gitignore`
- **Purpose**: Ignores the built `gtf` executable in this utility directory.
- **Important symbols/configuration**: Single entry `gtf`.
- **Dependencies**: Tied to local build artifact naming; assumes output binary is named exactly `gtf`.
- **Integration role**: Keeps generated binary out of version control during X server utility builds/development.
- **Risks**: If build output name changes, ignore rule may miss new artifacts.
- **Study notes**: Confirms this directory is intended to build a standalone CLI tool in-place.

### FILE: `sources/graphics/xserver/hw/xfree86/utils/gtf/gtf.c`
- **Purpose**: Standalone CLI utility implementing VESA GTF timing calculations from `(x, y, refresh)` and printing either Xorg Modeline or `fbset` mode.
- **Important symbols/configuration**:
  - GTF constants: `MARGIN_PERCENT`, `CELL_GRAN`, `V_SYNC_RQD`, `H_SYNC_PERCENT`, `MIN_VSYNC_PLUS_BP`, `M/C/K/J`, derived `C_PRIME`, `M_PRIME`.
  - Data structs: `mode` (timing outputs), `options` (CLI flags/inputs).
  - Core functions: `vert_refresh()` (math pipeline), `print_xf86_mode()`, `print_fb_mode()`, `parse_command_line()`.
  - Build/config hooks: optional `#include <xorg-config.h>` via `HAVE_XORG_CONFIG_H`; usage string references `__XSERVERNAME__`.
- **Dependencies**:
  - C stdlib/math: `stdio.h`, `stdlib.h`, `string.h`, `math.h`.
  - Requires math linkage (`-lm`) for `rint/lrint`.
  - No internal project headers besides optional Xorg config header.
- **Integration role**:
  - Utility under XFree86/Xorg tree for generating modelines externally from runtime server logic.
  - Output targets two ecosystems: X server configuration (`Modeline`) and Linux framebuffer (`fb.modes` timing semantics).
- **Risks / limitations**:
  - CLI parsing uses `atoi/atof` without validation; malformed input silently coerces.
  - Allocations (`malloc/calloc`) not checked for `NULL`.
  - `interlaced` and `margins` math exists but main path hardcodes both off (`vert_refresh(..., 0, 0)`).
  - `m->v_freq` stores requested `freq`, not computed `v_frame_rate`; printed refresh may not reflect computed actual.
  - Rounding/casting to `int` may hide fractional timing nuance; potential off-by-one style timing differences.
  - Uses global mutable state `global_verbose`.
- **Study notes**:
  - `vert_refresh()` is a direct staged transcription of the GTF spreadsheet algorithm, with numbered trace points (`print_value`) for verification.
  - Stage numbering in comments is partially reused/misaligned later (e.g., “17/18/36” in appended stage), indicating historical incremental edits.
  - `print_fb_mode()` explains fbset “margin” terminology mismatch vs. conventional porch/sync ordering; useful for avoiding interpretation mistakes.


