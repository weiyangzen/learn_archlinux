# Research: sources/multimedia/ffmpeg/libavfilter/tests/drawutils.c

Source group: `group-023540-e306870afcc7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavfilter/tests/.gitignore`

- **Purpose**: Ignores locally built test executables in `libavfilter/tests` so generated binaries do not pollute version control.
- **Important entries**: `drawutils`, `drawvg`, `filtfmts`, `formats`, `integral`, and several `dnn-layer-*` test binaries.
- **Dependencies/configuration**: Tied to test build output names; if binary names change, this file must be updated.
- **Integration role**: Supports clean developer/test workflow for FFmpeg’s filter test utilities.
- **Risks**: New test binaries not listed here may show up as untracked files; stale names may hide drift in test targets.
- **Study notes**: Use this list as a quick index of expected standalone test tools in this directory.

## `sources/multimedia/ffmpeg/libavfilter/tests/drawutils.c`

- **Purpose**: Smoke-test `ff_draw_init`/`ff_draw_color` behavior across all registered pixel formats.
- **Important symbols/configuration**:
  - Iteration: `for (f = 0; av_pix_fmt_desc_get(f); f++)`
  - Core API: `ff_draw_init(&draw, f, 0)`, `ff_draw_color(...)`
  - Fallback detection: checks whether serialized `FFDrawColor` bytes are all `128`.
- **Dependencies**: `libavutil/pixdesc.h`, `libavfilter/drawutils.h`, `av_err2str`.
- **Integration role**: Validates format coverage and basic color conversion path in draw utilities used by video filters.
- **Risks**:
  - Heuristic fallback check (`all bytes == 128`) is implementation-sensitive.
  - Prints diagnostics only; no per-format assert framework beyond process exit `0`.
- **Study notes**: Good entry point for understanding which pixel formats drawutils can initialize and how unsupported formats are reported.

## `sources/multimedia/ffmpeg/libavfilter/tests/drawvg.c`

- **Purpose**: Test harness for `vf_drawvg` parser/evaluator logic with mocked Cairo calls and log capture.
- **Important symbols/configuration**:
  - `#define CAIRO_WIN32_STATIC_BUILD` avoids Windows `dllimport` redeclaration warnings.
  - `#include "libavfilter/vf_drawvg.c"` directly pulls implementation into test TU.
  - Mock surface:
    - `_cairo` holds `current_point_x/y`.
    - `MOCK_FN_*` macros generate many Cairo wrappers printing call traces.
  - Validation helpers:
    - `check_sorted_cmds_array()` verifies `vgs_commands` sortedness and comparator contract.
    - `check_script(is_file, source)` parses, initializes state, seeds vars, evaluates script, prints parse/eval errors.
  - Main runs file-based scripts (`argv`) plus many negative/edge script cases.
- **Dependencies**: Cairo API types/functions, `libavutil/log.h`, `pixdesc.h`, drawvg internal parser/evaluator symbols (`vgs_*`, `VAR_COUNT`, `USER_VAR_COUNT`).
- **Integration role**: Regression-oriented behavioral test for drawvg DSL parsing, command dispatch assumptions (`bsearch` sorted table), variable/procedure limits, and expression handling.
- **Risks**:
  - Direct inclusion of production `.c` makes test tightly coupled to internals.
  - Mocked Cairo behavior may diverge from real Cairo semantics.
  - Output-based verification relies on human/CI diffing unless wrapped externally.
- **Study notes**: Useful to learn drawvg language error surfaces and command execution path without needing actual rendering backend.

## `sources/multimedia/ffmpeg/libavfilter/tests/filtfmts.c`

- **Purpose**: Probe a filter’s negotiated media formats/channel layouts by invoking its query-formats path in isolation.
- **Important symbols/configuration**:
  - CLI args: `filter_name` required, optional `filter_args`.
  - Internal format dump:
    - `print_formats_internal(...)` inspects `AVFilterFormatsConfig` via offset (`outcfg` for inputs, `incfg` for outputs).
    - Prints pixel/sample formats and channel layouts.
  - Query dispatch by `FFFilter.formats_state`:
    - `QUERY_FUNC`, `QUERY_FUNC2`, or fallback `ff_default_query_formats`.
  - Manual link allocation: `av_mallocz(sizeof(FilterLinkInternal))`, type set from pad media type.
- **Dependencies**: Public and internal filter headers: `avfilter.h`, `avfilter_internal.h`, `formats.h`, plus `channel_layout`, `pixdesc`, `samplefmt`, `framequeue`.
- **Integration role**: Developer diagnostic utility for format negotiation behavior of individual filters without building full graphs.
- **Risks**:
  - Relies on internal structs/offsets and `FFFilter`; brittle across refactors.
  - Minimal error cleanup in early returns (graph/filter context can leak in some failure branches before `fail` label).
- **Study notes**: Strong reference for how FFmpeg differentiates old/new format query callbacks and how link cfgs are wired.

## `sources/multimedia/ffmpeg/libavfilter/tests/formats.c`

- **Purpose**: Exercise channel layout description/parsing paths, including many legacy mask combinations.
- **Important symbols/configuration**:
  - `#include "libavfilter/formats.c"` to access internals like `ff_parse_channel_layout`.
  - `avfilter_all_channel_layouts[]`: large sentinel-terminated (`-1`) mask list.
  - `teststrings[]`: invalid/valid textual layout inputs (`"blah"`, `"5.1"`, `"stereo"`, `"0x3"`, etc.).
  - Main:
    - Converts masks to `AVChannelLayout`, prints description.
    - Calls `ff_parse_channel_layout` and prints parse status/mask/count.
- **Dependencies**: `libavutil/channel_layout.h`, `libavfilter/audio.h`, internal `formats.c`.
- **Integration role**: Regression/inspection test around channel layout canonicalization and parser acceptance rules.
- **Risks**:
  - Hardcoded legacy mask set may age as channel layout APIs evolve.
  - Direct inclusion of `formats.c` couples test to private implementation details.
- **Study notes**: Helpful for mapping textual layout syntax to native masks and spotting parse edge-case behavior.

## `sources/multimedia/ffmpeg/libavfilter/tests/integral.c`

- **Purpose**: Cross-check optimized vs unsafe SSD integral image computation used by NLMeans logic.
- **Important symbols/configuration**:
  - Includes `vf_nlmeans.c` directly; uses `compute_ssd_integral_image` and `compute_unsafe_ssd_integral_image`.
  - Test image: fixed 6x5 source with linesize 8; border extension `e=3`.
  - Integral buffers include explicit top/left zero padding and 4-aligned stride (`ii_lz_32`).
  - Sweeps offsets `xoff,yoff` across `[-e, e]` and compares full buffers with `memcmp`.
- **Dependencies**: `libavutil/mem.h`, NLMeans internal DSP/context (`NLMeansDSPContext`, `ff_nlmeans_init`).
- **Integration role**: Correctness guard that optimized integral-image path matches reference implementation for many displacement pairs.
- **Risks**:
  - Single fixed input sample may miss corner cases.
  - Uses full-buffer binary equality; any intentional representation change breaks test even if numerically equivalent semantics differ.
- **Study notes**: Good minimal reproduction for understanding NLMeans SSD integral setup, padding strategy, and offset-dependent behavior.

