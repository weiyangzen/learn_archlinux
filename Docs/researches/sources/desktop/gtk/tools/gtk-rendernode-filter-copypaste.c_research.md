# Research: sources/desktop/gtk/tools/gtk-rendernode-filter-copypaste.c

Source group: `group-010808-8c4b449b2019`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/tools/fake-scope.c`
- **Purpose:** Implements `FakeScope`, a `GtkBuilderCScope` wrapper that records type lookups and callback names during GtkBuilder parsing.
- **Key symbols/config:** `FakeScope` struct (`types`, `callbacks`), interface overrides `create_closure`, `get_type_from_name`, `get_type_from_function`; dedupe via `g_ptr_array_sort` + custom `g_ptr_array_unique`.
- **Dependencies:** GTK builder scope APIs, GLib containers/strings, parent scope interface delegation.
- **Integration role:** Used by builder tooling (`enumerate`, `validate`) to introspect `.ui` references without invoking real app callbacks.
- **Risks:** Returns dummy closures only (safe for analysis, not real behavior); mutates/sorts internal arrays in getters; not thread-safe.
- **Study notes:** The “record then delegate” pattern is central to passive analysis of UI files.

## `sources/desktop/gtk/tools/fake-scope.h`
- **Purpose:** Public type/API declaration for `FakeScope`.
- **Key symbols/config:** `G_DECLARE_FINAL_TYPE`, constructors/getters for collected types/callbacks.
- **Dependencies:** `<gtk.h>`, GLib `GPtrArray`.
- **Integration role:** Shared contract for builder subcommands needing symbol collection.
- **Risks:** Getters expose internal arrays directly (callers can mutate unless disciplined).
- **Study notes:** Minimal header; behavior details live in `.c`.

## `sources/desktop/gtk/tools/generate-uac-manifest.py`
- **Purpose:** Generates Windows `.exe.manifest` and `.rc` files for UAC level embedding.
- **Key symbols/config:** CLI flags `--require-admin`, `--input-resource-file`, `--output-dir`; version normalization to 4-part assembly version.
- **Dependencies:** Python stdlib (`argparse`, `os`).
- **Integration role:** Build-time helper for Windows packaging of GTK executables.
- **Risks:** Manual file open/write without context managers; assumes output dir exists; simplistic version truncation if >4 segments.
- **Study notes:** Good reference for UAC manifest shape and resource linking line.

## `sources/desktop/gtk/tools/gtk-builder-tool-enumerate.c`
- **Purpose:** `gtk4-builder-tool enumerate` lists named objects from a `.ui`, optionally callbacks.
- **Key symbols/config:** `--callbacks`; `object_get_id`; uses `FakeScope` to collect callback names.
- **Dependencies:** GTK Builder APIs, GLib option parsing, `fake-scope`.
- **Integration role:** CLI subcommand for static inspection/debug of builder files.
- **Risks:** Exits immediately on first parse/load error; single-file only; skips IDs wrapped by `___...___`.
- **Study notes:** Demonstrates how callback names can be extracted without real signal handlers.

## `sources/desktop/gtk/tools/gtk-builder-tool-preview.c`
- **Purpose:** `preview` opens one object (or first previewable one) from `.ui` in a live window.
- **Key symbols/config:** `--id`, `--css`; `preview_file`; wraps non-window widgets in new `GtkWindow`.
- **Dependencies:** GTK display/builder/css/provider APIs.
- **Integration role:** Designer/developer rapid visual check tool.
- **Risks:** Assumes parent container removable via `gtk_box_remove` when detaching; process exits on non-widget target.
- **Study notes:** Manual main-loop (`while !done`) keeps command self-contained without `gtk_main()`.

## `sources/desktop/gtk/tools/gtk-builder-tool-screenshot.c`
- **Purpose:** Renders `.ui` object snapshots to `.png` or serialized `.node`.
- **Key symbols/config:** `--id`, `--css`, `--node`, `--force`; async-ish capture via `GtkWidgetPaintable` invalidate callback.
- **Dependencies:** GTK/GSK snapshot/render APIs, file I/O.
- **Integration role:** Headless-ish artifact generation for docs/tests/reftests.
- **Risks:** Capture waits on paint invalidation; mapping/timing edge cases can produce null texture; overwrite protection only via `--force`.
- **Study notes:** Stores original render node on texture (`source-render-node`) to support `.node` output.

## `sources/desktop/gtk/tools/gtk-builder-tool-simplify.c`
- **Purpose:** Parses GtkBuilder XML into custom tree, rewrites/simplifies nodes, optional GTK3→GTK4 conversion.
- **Key symbols/config:** `Element` AST, `simplify_element`, `rewrite_element_3to4`, many targeted rewrites (`GtkBox`, `GtkNotebook`, `GtkToolbar`, etc.), `--replace`, `--3to4`.
- **Dependencies:** GMarkup parser, GTK type/property introspection, GSK transforms for fixed layout rewrite.
- **Integration role:** Migration and normalization engine for `.ui` maintenance.
- **Risks:** Very rule-heavy and heuristic; behavior sensitive to class/property lookup; some assumptions are explicitly brittle (e.g., cell area class).
- **Study notes:** Most important file in builder tools; read rewrite passes in order to understand transformations and default-pruning logic.

## `sources/desktop/gtk/tools/gtk-builder-tool-validate.c`
- **Purpose:** Validates `.ui` files; optional deprecated-type reporting; handles template validation fallback.
- **Key symbols/config:** `--deprecations`; `make_fake_type`; `parse_template_error`; `validate_template`.
- **Dependencies:** GtkBuilder parsing, `FakeScope`, GTK debug flags.
- **Integration role:** Lint/CI-style correctness gate for builder XML.
- **Risks:** Template error parsing relies on message string patterns; fake type registration may hide certain runtime issues.
- **Study notes:** Nice pattern for recovering from “unhandled template tag” by creating synthetic GTypes.

## `sources/desktop/gtk/tools/gtk-builder-tool.c`
- **Purpose:** Main dispatcher for builder subcommands.
- **Key symbols/config:** `usage`, `log_writer_func`, command routing (`validate/simplify/enumerate/preview/render/screenshot`).
- **Dependencies:** GTK init/test type registration, GLib logging.
- **Integration role:** Entry point for all builder tool operations.
- **Risks:** Unknown command silently routes to usage/exit 0; global log writer affects message formatting.
- **Study notes:** `gtk_test_register_all_types()` improves builder resolution in tooling contexts.

## `sources/desktop/gtk/tools/gtk-builder-tool.h`
- **Purpose:** Declares builder subcommand entrypoints.
- **Key symbols/config:** `do_*` prototypes.
- **Dependencies:** None beyond C declarations.
- **Integration role:** Shared interface among builder tool source units.
- **Risks:** None notable.
- **Study notes:** Simple dispatch contract.

## `sources/desktop/gtk/tools/gtk-image-tool-compare.c`
- **Purpose:** Compares two images and optionally writes diff PNG.
- **Key symbols/config:** `--output`, `--quiet`; `reftest_compare_textures`.
- **Dependencies:** image loading helper (`load_image_file`), reftest comparator.
- **Integration role:** Visual regression check primitive for image assets.
- **Risks:** Exits `1` on differences (intended for CI but easy to misread as crash); typo in message (“witten”).
- **Study notes:** Mirrors rendernode compare behavior but texture-only.

## `sources/desktop/gtk/tools/gtk-image-tool-convert.c`
- **Purpose:** Converts image memory format and/or color state; also SVG reserialization.
- **Key symbols/config:** `--format`, `--color-state`, `--cicp`; output suffix chooses png/tiff/node.
- **Dependencies:** texture downloader/builder APIs, GTK SVG APIs, helper lookup/parsing functions.
- **Integration role:** Asset pipeline utility for format/color management.
- **Risks:** Minimal error handling for save calls; potential metadata/precision changes via decode/rebuild cycle.
- **Study notes:** Good reference for multi-plane download + `GdkMemoryTextureBuilder` reconstruction.

## `sources/desktop/gtk/tools/gtk-image-tool-info.c`
- **Purpose:** Prints image size, memory format, color-state details.
- **Key symbols/config:** `get_format_name`, color-state name/CICP extraction.
- **Dependencies:** image loader + helper color-state naming utilities.
- **Integration role:** Inspection/debug tool before conversions.
- **Risks:** Assumes enum lookup always succeeds.
- **Study notes:** Small but useful sanity-check command for pipelines.

## `sources/desktop/gtk/tools/gtk-image-tool-play.c`
- **Purpose:** Interactive SVG animation player with feature toggles, state stepping, restart/play controls.
- **Key symbols/config:** flags to disable SVG features, `--css`, keyboard shortcuts (Ctrl+P/Ctrl+R or media keys), click state cycling.
- **Dependencies:** GTK SVG runtime APIs, event controllers/shortcuts.
- **Integration role:** Developer tool for animated icon/debugging.
- **Risks:** Runs loaded SVG with optional external/system resources; user-controlled inputs can be expensive.
- **Study notes:** Strong example of combining `GtkSvg` playback, feature flags, and runtime error location reporting.

## `sources/desktop/gtk/tools/gtk-image-tool-relabel.c`
- **Purpose:** Rewrites image color-state metadata without pixel conversion semantics.
- **Key symbols/config:** `--color-state` / `--cicp`, preserve original texture format.
- **Dependencies:** texture downloader/builder, color-state lookup/parsing helpers.
- **Integration role:** Metadata correction tool for image workflows.
- **Risks:** “Relabel” can produce visually wrong interpretation if chosen color state doesn’t match actual encoded data.
- **Study notes:** Distinct from convert: keeps bytes/format path close to original.

## `sources/desktop/gtk/tools/gtk-image-tool-show.c`
- **Purpose:** Displays one or multiple images in a scrolled GTK window.
- **Key symbols/config:** `--undecorated`.
- **Dependencies:** image loader helper, GTK window/widgets.
- **Integration role:** Quick visual inspection command.
- **Risks:** No explicit per-image load error handling in this file (depends on helper behavior).
- **Study notes:** Minimal viewer implementation pattern.

## `sources/desktop/gtk/tools/gtk-image-tool.c`
- **Purpose:** Main dispatcher for image tool commands.
- **Key symbols/config:** `usage`, `log_writer_func`, routes to `compare/convert/info/relabel/show/play`.
- **Dependencies:** GTK init, subcommand implementations.
- **Integration role:** Unified CLI entrypoint.
- **Risks:** Same usage/exit semantics as sibling tools.
- **Study notes:** Consistent architecture across builder/path/rendernode tools.

## `sources/desktop/gtk/tools/gtk-image-tool.h`
- **Purpose:** Public prototypes for image-tool subcommands.
- **Key symbols/config:** `do_compare`, `do_convert`, etc.
- **Dependencies:** `<gdk/gdk.h>`.
- **Integration role:** Shared declarations for modular CLI implementation.
- **Risks:** None notable.
- **Study notes:** Straightforward interface header.

## `sources/desktop/gtk/tools/gtk-launch.c`
- **Purpose:** Launches desktop applications by desktop ID/name and optional URI args.
- **Key symbols/config:** `--version`; Unix path uses `GDesktopAppInfo`, optional DBus ping to app bus name.
- **Dependencies:** GLib/GIO/GTK init, desktop app info APIs (`HAVE_GIO_UNIX` guards).
- **Integration role:** User-facing launcher utility in GTK tools set.
- **Risks:** Non-Unix path reports unsupported behavior; DBus name derivation heuristic from app name.
- **Study notes:** Good cross-section of CLI i18n + app launching + optional startup synchronization.

## `sources/desktop/gtk/tools/gtk-path-tool-decompose.c`
- **Purpose:** Replays a path through `gsk_path_foreach` with allowed op constraints.
- **Key symbols/config:** `--allow-quad`, `--allow-cubic`, `--allow-conic`.
- **Dependencies:** GSK path builder/foreach.
- **Integration role:** Path normalization/testing command.
- **Risks:** Input parse failures exit immediately; no multi-path batching.
- **Study notes:** Shows direct op-by-op path reconstruction callback pattern.

## `sources/desktop/gtk/tools/gtk-path-tool-info.c`
- **Purpose:** Prints path metrics and operation statistics.
- **Key symbols/config:** `Statistics` struct; `gsk_path_measure_get_length`, bounds, op counts.
- **Dependencies:** GSK path measure + foreach.
- **Integration role:** Path inspection and debugging.
- **Risks:** Single-path only; no structured output mode.
- **Study notes:** Useful baseline for validating generated path complexity.

## `sources/desktop/gtk/tools/gtk-path-tool-render.c`
- **Purpose:** Renders path(s) to PNG with fill/stroke/options and optional diagnostic overlays.
- **Key symbols/config:** many style flags (`--fill-rule`, stroke settings, colors, zoom, points/controls/intersections, output).
- **Dependencies:** path utils helpers, GSK render nodes, renderer/surface creation.
- **Integration role:** Non-interactive path visualization for docs/tests.
- **Risks:** Requires display/renderer availability; option validation mostly exits hard on first error.
- **Study notes:** Richest path tool; combines analytic overlays and actual rendering pipeline.

## `sources/desktop/gtk/tools/gtk-path-tool-restrict.c`
- **Purpose:** Extracts a segment between start/end lengths from a path.
- **Key symbols/config:** `--start`, `--end`; `GskPathMeasure` + `gsk_path_builder_add_segment`.
- **Dependencies:** GSK measure/path builder.
- **Integration role:** Geometry manipulation utility.
- **Risks:** No explicit check for invalid length ordering/range beyond GSK behavior.
- **Study notes:** Simple but useful for splitting/reusing path fragments.

## `sources/desktop/gtk/tools/gtk-path-tool-reverse.c`
- **Purpose:** Produces reversed path direction.
- **Key symbols/config:** `gsk_path_builder_add_reverse_path`.
- **Dependencies:** GSK path builder.
- **Integration role:** Geometry transformation primitive.
- **Risks:** Direction-sensitive semantics (fill, path start) may change downstream behavior.
- **Study notes:** Minimal command wrapper around one core API.

## `sources/desktop/gtk/tools/gtk-path-tool-show.c`
- **Purpose:** Interactive path viewer window using custom `PathView`.
- **Key symbols/config:** fill/stroke/overlay options similar to `render`.
- **Dependencies:** GTK UI + `path-view.h` widget + path utils.
- **Integration role:** Live inspection counterpart to `render`.
- **Risks:** Depends on external `PathView` implementation for correctness/perf.
- **Study notes:** Command-line parsing and style setup mirrors render command for consistency.

## `sources/desktop/gtk/tools/gtk-path-tool-utils.c`
- **Purpose:** Shared helpers for path parsing, enum/color parsing, dash parsing, and overlay path generation.
- **Key symbols/config:** `get_path`, `get_enum_value`, `get_color`, `_gsk_stroke_set_dashes`, `collect_render_data`, `collect_intersections`.
- **Dependencies:** GTK/GSK, GIO (stdin handling on Unix).
- **Integration role:** Core utility layer reused by multiple path subcommands.
- **Risks:** Many helpers `exit(1)` directly on parse errors; not library-friendly.
- **Study notes:** Important for understanding how preview overlays and intersection visuals are computed.

## `sources/desktop/gtk/tools/gtk-path-tool.c`
- **Purpose:** Main dispatcher for path tool commands.
- **Key symbols/config:** routes `decompose/info/render/restrict/reverse/show`; shared log writer.
- **Dependencies:** GTK init + subcommands.
- **Integration role:** CLI root for path tooling.
- **Risks:** Same hard-exit style and usage semantics as sibling tools.
- **Study notes:** Standardized command framework reused across GTK tool binaries.

## `sources/desktop/gtk/tools/gtk-path-tool.h`
- **Purpose:** Declares path tool command APIs and shared utility function signatures.
- **Key symbols/config:** path command prototypes + utility APIs.
- **Dependencies:** `<gsk/gsk.h>`.
- **Integration role:** Header contract between path command files and utils.
- **Risks:** None notable.
- **Study notes:** Captures public surface of path-tool module.

## `sources/desktop/gtk/tools/gtk-query-settings.c`
- **Purpose:** Dumps GTK settings properties/values, optionally filtered by substring.
- **Key symbols/config:** optional `pattern` arg; marks deprecated properties with `!`.
- **Dependencies:** GTK settings object introspection, `GValue` formatting.
- **Integration role:** Runtime environment diagnostics tool.
- **Risks:** Deprecated `g_free(props)` should likely be `g_free` valid here since returned array; values may be backend-dependent.
- **Study notes:** Good example of property introspection and enum value pretty-printing.

## `sources/desktop/gtk/tools/gtk-rendernode-filter-copypaste.c`
- **Purpose:** Filter pass replacing copy/paste render nodes with concrete copies.
- **Key symbols/config:** `filter_copypaste`; includes private `gskcopypasteutils` implementation directly.
- **Dependencies:** GTK rendernode tool framework + internal/private GSK code.
- **Integration role:** One filter plugin for rendernode filter pipeline.
- **Risks:** Direct inclusion of private C source is fragile to internal API changes (“evil” comment acknowledges this).
- **Study notes:** Highlights tool’s willingness to use internal implementation shortcuts for debugging workflows.

## `sources/desktop/gtk/tools/gtk-rendernode-filter-cut.c`
- **Purpose:** Keeps only leaf nodes in index range `[start, end)` within render replay traversal.
- **Key symbols/config:** `CutData`, `cut_node`, CLI positional args `START [END]`.
- **Dependencies:** `GskRenderReplay`, render node child introspection.
- **Integration role:** Debug filter to isolate problematic parts of render trees.
- **Risks:** Indexing is leaf-order dependent; error text has copy/paste bug (“Invalid value for end” on start parse failure).
- **Study notes:** Useful for binary-search-style render regression isolation.

## `sources/desktop/gtk/tools/gtk-rendernode-filter-simplify.c`
- **Purpose:** Applies iterative structural simplifications to render node trees.
- **Key symbols/config:** simplifications table (`merge-containers`, `merge-transforms`, `remove-containers`, `remove-transforms`), `simplify_node`.
- **Dependencies:** `GskRenderReplay`, node-type-specific APIs.
- **Integration role:** Canonicalization pass before compare/debug/serialization.
- **Risks:** Aggressive simplification may affect debug interpretability; relies on identity checks via returned-node pointer/ref pattern.
- **Study notes:** Table-driven design makes it easy to add more rewrite passes.

## `sources/desktop/gtk/tools/gtk-rendernode-filter-strip.c`
- **Purpose:** Removes debug nodes from tree.
- **Key symbols/config:** `strip_node` handles `GSK_DEBUG_NODE` by descending into child.
- **Dependencies:** render replay filter pipeline.
- **Integration role:** Cleanup filter for cleaner serialized nodes/comparisons.
- **Risks:** Currently only strips debug nodes; “and others” description suggests potential divergence.
- **Study notes:** Minimal example of node-replacement filter callback.

## `sources/desktop/gtk/tools/gtk-rendernode-filter-texture.c`
- **Purpose:** Converts texture payloads inside render nodes to chosen format/color state.
- **Key symbols/config:** options `--format`, `--color-state`, `--cicp`; texture filter callback `convert_texture`.
- **Dependencies:** texture downloader/builder, helper lookup/parser funcs, render replay texture filter.
- **Integration role:** In-tree texture normalization without changing node structure.
- **Risks:** Re-encoding may alter performance/memory footprint; exits on first bad option.
- **Study notes:** Mirrors image-tool conversion logic but applies transitively through node tree.

## `sources/desktop/gtk/tools/gtk-rendernode-tool-benchmark.c`
- **Purpose:** Benchmarks `.node` rendering with selected renderers and run counts.
- **Key symbols/config:** `--renderer`, `--runs`, `--no-download`; default renderers `gl/vulkan/cairo`.
- **Dependencies:** renderer factory helper, texture download APIs, node loader.
- **Integration role:** Performance profiling utility for renderer backends.
- **Risks:** Timing includes texture creation (and optionally download), so numbers vary by GPU/driver and sync behavior.
- **Study notes:** `--no-download` trades realism for lower synchronization overhead.

## `sources/desktop/gtk/tools/gtk-rendernode-tool-compare.c`
- **Purpose:** Compares two `.node` or image files by rendering and diffing textures.
- **Key symbols/config:** `--renderer`, `--output`, `--quiet`; `.node` path rendered via chosen renderer.
- **Dependencies:** renderer helper, node loader, reftest compare utility.
- **Integration role:** Regression checker across serialized nodes and reference images.
- **Risks:** Backend differences can create false positives; exits `1` on diff by design.
- **Study notes:** Strong utility for cross-renderer image parity checks.

## `sources/desktop/gtk/tools/gtk-rendernode-tool-convert.c`
- **Purpose:** Converts symbolic SVG icon into serialized render node text, optionally recolored/resized.
- **Key symbols/config:** `--recolor`, symbolic color overrides (`--fg`, `--success`, `--warning`, `--error`), `--size`.
- **Dependencies:** icon paintable + symbolic snapshot APIs, node serialization.
- **Integration role:** Build/debug helper for symbolic icon pipelines.
- **Risks:** Emits serialized bytes directly to stdout; parse error messages reuse wrong variable name in some branches.
- **Study notes:** Demonstrates GTK symbolic painting API and color-role mapping.

## `sources/desktop/gtk/tools/gtk-rendernode-tool-extract.c`
- **Purpose:** Extracts embedded textures and fonts from render node trees to files.
- **Key symbols/config:** `--dir`, `--verbose`; texture/font replay filters; font dedupe via SHA-256 hash.
- **Dependencies:** `GskRenderReplay`, HarfBuzz through Pango font access, filesystem APIs.
- **Integration role:** Asset extraction for debugging/repro/minimization.
- **Risks:** Filename collision loop handles existing files but global counters are process-global; private font blob assumptions.
- **Study notes:** Good example of replay filters used for side-effect extraction rather than transform.

## `sources/desktop/gtk/tools/gtk-rendernode-tool-filter.c`
- **Purpose:** Pipeline runner for chained rendernode filters and optional final serialization.
- **Key symbols/config:** filter registry (`copypaste`, `cut`, `save`, `simplify`, `strip`, `texture`), `--list`, `filter_argv` segmentation.
- **Dependencies:** node loader, individual filter implementations.
- **Integration role:** Composable command framework for rendernode transformations.
- **Risks:** Argument partitioning is name-based; unknown filter names fail mid-pipeline; `save` suppresses final print by design.
- **Study notes:** Central orchestration point for rendernode filter ecosystem; registry pattern is clear and extensible.

