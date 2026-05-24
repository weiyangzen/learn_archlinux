# Research: sources/desktop/qtbase/src/3rdparty/freetype/docs/CUSTOMIZE

Source group: `group-013900-d4c0de42eac0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## sources/desktop/qtbase/src/3rdparty/freetype/docs/CHANGES
- **Purpose:** Long-form upstream FreeType release history (from early 2.0 era through 2.14.3), documenting API/ABI behavior changes, new features, performance work, and security fixes.
- **Important symbols/config:** Repeatedly references compile-time and runtime knobs, especially `FT_CONFIG_OPTION_*`, `TT_CONFIG_OPTION_*`, `AF_CONFIG_OPTION_*`, `CFF_CONFIG_OPTION_*`, load flags like `FT_LOAD_*`, and APIs like `FT_Property_Set`, `FT_Set_Var_Design_Coordinates`, `FT_Get_Kerning`, `FT_Render_Glyph`.
- **Dependencies/signals:** Shows major optional integrations and build-system coupling over time: HarfBuzz integration/dynamic loading (`FT_CONFIG_OPTION_USE_HARFBUZZ_DYNAMIC`), SVG hooks, PNG/WOFF/WOFF2/COLR support, and `cmake`/`meson`/autotools behaviors.
- **Integration role in repo:** Primary audit source for vendored FreeType behavior in Qt’s `3rdparty/freetype`; useful for mapping version bumps to expected rendering differences, security posture, and config deltas.
- **Risks:** Frequent “all users should update” security notices; multiple emergency regressions in minor releases; behavior/perf changes can alter glyph metrics/rendering even without API breakage.
- **Study notes:** For this snapshot, prioritize 2.13.x–2.14.x entries: GPOS kerning validation and correctness, LCD filtering changes, HarfBuzz dynamic mode, variation/font loading performance changes, and repeated security-fix advisories.

## sources/desktop/qtbase/src/3rdparty/freetype/docs/CUSTOMIZE
- **Purpose:** Build customization guide for selecting FreeType features/modules and overriding defaults without patching upstream files.
- **Important symbols/config:** `include/freetype/config/ftoption.h`, `modules.cfg`, `include/freetype/config/ftmodule.h`, `FT_CONFIG_OPTIONS_H`, `FT_CONFIG_MODULES_H`, `FTSYS_SRC`.
- **Dependencies:** Assumes GNU make flow for auto-generating `ftmodule.h`; non-GNU builds must maintain module list manually.
- **Integration role in repo:** Operational reference for tailoring the vendored FreeType build in Qt environments (feature trimming, custom system I/O/memory layer, custom config headers).
- **Risks:** Misaligned `ftoption.h`/`ftmodule.h` can silently change binary capabilities; module dependency mistakes can produce missing functionality or link/build failures.
- **Study notes:** The three override strategies are key: object-dir override, include-path precedence, and custom `ft2build.h` macro redirection.

## sources/desktop/qtbase/src/3rdparty/freetype/docs/DEBUG
- **Purpose:** Internal debugging/tracing handbook for FreeType builds.
- **Important symbols/config:** Compile-time macros `FT_DEBUG_LEVEL_ERROR`, `FT_DEBUG_LEVEL_TRACE`, `FT_DEBUG_MEMORY`, `FT_DEBUG_LOGGING`; runtime env vars `FT2_DEBUG`, `FT_LOGGING_FILE`, `FT2_DEBUG_MEMORY`, `FT2_ALLOC_TOTAL_MAX`, `FT2_ALLOC_COUNT_MAX`, `FT2_KEEP_ALIVE`; logging APIs in `<freetype/ftlogging.h>` such as `FT_Trace_Set_Level`.
- **Dependencies:** Trace component names must match `internal/fttrace.h`; trace hygiene can be checked with `src/tools/chktrcmp.py`.
- **Integration role in repo:** Practical playbook for diagnosing font parsing/rendering issues in Qt’s bundled FreeType, including component-level tracing and allocation-failure simulation.
- **Risks:** `FT_DEBUG_MEMORY` + keep-alive modes can consume large memory; high trace levels can produce heavy log volume and runtime overhead.
- **Study notes:** `FT2_DEBUG="any:N ..."` is the central runtime control; with `FT_DEBUG_LOGGING`, `-v` and `-t` add component/time metadata for actionable logs.

## sources/desktop/qtbase/src/3rdparty/freetype/docs/FTL.TXT
- **Purpose:** FreeType Project License text governing most source/doc/test/build files unless superseded by file-specific licenses.
- **Important terms:** No warranty; royalty-free use; source redistribution must keep `FTL.TXT`; binary redistribution must include attribution/disclaimer that software is based in part on FreeType Team work.
- **Dependencies:** Compliance depends on preserving notices and including required acknowledgement in distribution docs.
- **Integration role in repo:** Legal basis for vendoring FreeType in Qt; must be preserved in source redistributions and reflected in downstream binary notices.
- **Risks:** Packaging/compliance risk if attribution/disclaimer or preserved license text is omitted.
- **Study notes:** Preferred credit string is provided but not mandatory; section 2 redistribution conditions are the operational compliance core.

