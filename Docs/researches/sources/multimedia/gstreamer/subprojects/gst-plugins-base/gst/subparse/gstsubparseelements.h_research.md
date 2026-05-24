# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/subparse/gstsubparseelements.h

Source group: `group-024811-a78d47359e8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `gstssaparse.c`
- **Purpose**: Implements `ssaparse`, a dedicated SSA/ASS subtitle parser element for *container-embedded* SSA streams (`application/x-ssa`, `application/x-ass`) and outputs `text/x-raw, format=pango-markup`.
- **Important symbols/config**:
  - Element/type registration: `G_DEFINE_TYPE(GstSsaParse, ...)`, `GST_ELEMENT_REGISTER_DEFINE_WITH_CODE(ssaparse, ...)`.
  - Pads/caps: `sink_templ` (SSA/ASS), `src_templ` (pango-markup text).
  - Core flow: `gst_ssa_parse_setcaps()`, `gst_ssa_parse_chain()`, `gst_ssa_parse_push_line()`.
  - State fields used: `framed`, `send_tags`, `ini`.
  - Fallback `my_memmem()` when libc `memmem` unavailable.
- **Dependencies**: GStreamer core pad/event/state APIs; GLib UTF-8 and markup escaping; shared `gstsubparseelements.h` for plugin init/debug category.
- **Integration role**: Handles SSA specifically, separate from generic `subparse`; emits subtitle codec tag (`SubStation Alpha`), performs light SSA cleanup (override code stripping), and timestamps output from incoming buffer metadata.
- **Risks/limitations**:
  - Explicitly rejects non-container/raw SSA (requires `codec_data` in CAPS).
  - “Super-primitive” parsing: ignores style/timing details beyond basic text extraction and fixed field skipping.
  - Hardcoded assumption of 8 comma-separated non-text fields in dialogue line.
  - Override code removal is simplistic and may mis-handle malformed braces/advanced ASS semantics.
- **Study notes**: Good entry point for minimal GStreamer subtitle parser pattern (caps parsing + chain + tag push + segment fallback on downstream flow errors).

## `gstssaparse.h`
- **Purpose**: Declares `GstSsaParse` final type and instance structure.
- **Important symbols/config**:
  - `GST_TYPE_SSA_PARSE`, `G_DECLARE_FINAL_TYPE(...)`.
  - Struct members: sink/src pads, `framed`, `send_tags`, `ini`.
- **Dependencies**: `<gst/gst.h>`.
- **Integration role**: Shared contract between SSA parser implementation and plugin registration path.
- **Risks/limitations**: Public struct layout means internal state assumptions are coupled to C file behavior.
- **Study notes**: Very small; confirms parser state machine is intentionally minimal.

## `gstsubparse.c`
- **Purpose**: Main generic subtitle parser element (`subparse`) for many text subtitle formats; handles detection, decoding, line buffering, per-format parsing, negotiation, and event/query behavior.
- **Important symbols/config**:
  - Properties: `subtitle-encoding` (`PROP_ENCODING`), `video-fps` (`PROP_VIDEOFPS`).
  - Parsing dispatch: `parse_line` callback + `ParserState`.
  - Format detection/negotiation: `gst_sub_parse_format_autodetect()`, `gst_sub_parse_negotiate()`.
  - Buffer pipeline: `feed_textbuf()` → `get_next_line()` → format parser → output buffer with timestamp/duration.
  - Markup/security handling: `subrip_unescape_formatting`, tag whitelist (`allowed_srt_tags`, `allowed_vtt_tags`), `subrip_fix_up_markup`, optional `strip_pango_markup`.
  - Seek/event logic: time seek handling with bytes fallback, stored segment + deferred segment push (`need_segment`).
- **Dependencies**:
  - Local parsers: `samiparse`, `tmplayerparse`, `mpl2parse`, `qttextparse`.
  - Shared helpers from `gstsubparseelement.c` (`*_detect_encoding`, `*_convert_to_utf8`, autodetect).
  - GStreamer adapter, pads/events/queries/segments/tags.
- **Integration role**: Central runtime engine for non-SSA subtitle files/streams; translates heterogeneous subtitle text formats into normalized `text/x-raw` (`pango-markup` or `utf8`).
- **Risks/limitations**:
  - Many hand-rolled parsers/state transitions; malformed input edge cases are numerous.
  - Format autodetect based on small prefix can misclassify ambiguous files.
  - Markup recovery is best-effort and could still produce invalid/inexact rendering.
  - Seek logic uses bytes reset fallback; behavior depends on upstream demux/index support.
- **Study notes**: Key file for understanding parser lifecycle in GStreamer: init/dispose, caps negotiation, event-driven segment control, and per-line parser plugins.

## `gstsubparse.h`
- **Purpose**: Declares `GstSubParse`, `ParserState`, and parser callback type used by all subtitle format handlers.
- **Important symbols/config**:
  - `ParserState` fields capture state machine, timing, segment pointer, format-specific user data, FPS, WebVTT cue settings, tag whitelist policy.
  - `GstSubParse` fields include adapter/text buffer, parser type, parse callback, seek/segment flags, encoding controls.
- **Dependencies**: GStreamer core + `gstadapter`; local enum/header `gstsubparseelements.h`.
- **Integration role**: Shared ABI between main element and format-specific parser modules.
- **Risks/limitations**: Broad mutable state object increases coupling; parser functions must follow implicit conventions.
- **Study notes**: Most useful map for understanding what each parser function is expected to set (`start_time`, `duration`, text return).

## `gstsubparseelement.c`
- **Purpose**: Shared utility module for format autodetection, encoding detection/conversion, and typefind registration.
- **Important symbols/config**:
  - Regex-based detection with one-time initialization: `gst_sub_parse_data_format_autodetect_regex_once()`, `g_once`.
  - Core detector: `gst_sub_parse_data_format_autodetect()`.
  - Encoding helpers: `gst_sub_parse_detect_encoding()`, `gst_sub_parse_gst_convert_to_utf8()`.
  - Typefind hook: `gst_sub_parse_type_find()` + `GST_TYPE_FIND_REGISTER_DEFINE`.
  - Init gate: `sub_parse_element_init()` performs one-time debug/typefind registration.
- **Dependencies**: GLib regex and conversion APIs; GStreamer typefind and caps APIs; optional Valgrind guard disables regex optimize.
- **Integration role**: Supplies common primitives used both by runtime parser (`subparse`) and plugin/typefind registration path.
- **Risks/limitations**:
  - Heuristic detection may produce false positives/negatives for short or noisy inputs.
  - Typefind only peeks a limited prefix; multi-encoding corner cases may slip through.
- **Study notes**: Important for startup behavior and why format/encoding outcomes differ before full parsing.

## `gstsubparseelements.h`
- **Purpose**: Shared internal declarations for subparse family (enum, helper prototypes, registration declarations, debug category).
- **Important symbols/config**:
  - `GstSubParseFormat` enum (UNKNOWN, MDVDSUB, SUBRIP, MPSUB, SAMI, TMPLAYER, MPL2, SUBVIEWER, DKS, QTTEXT, LRC, VTT).
  - Internal helper prototypes (`G_GNUC_INTERNAL`) and register declares.
- **Dependencies**: GStreamer core headers.
- **Integration role**: Central linkage contract across `subparse`, `ssaparse`, typefind, and utility code.
- **Risks/limitations**: Enum expansion requires synchronized handling in multiple switches.
- **Study notes**: Use this as canonical format list when tracing code paths.

## `gstsubparseplugin.c`
- **Purpose**: Plugin entry point; registers `subparse` and `ssaparse` elements with GStreamer.
- **Important symbols/config**:
  - `plugin_init()` with `GST_ELEMENT_REGISTER(subparse|ssaparse, plugin)`.
  - `GST_PLUGIN_DEFINE(..., "subparse", "Subtitle parsing", ...)`.
- **Dependencies**: `gstsubparseelements.h` for element register declarations.
- **Integration role**: Final binding layer that exposes both elements to the runtime plugin registry.
- **Risks/limitations**: Registration uses `ret |= ...` pattern (works with gboolean semantics but not short-circuit strictness).
- **Study notes**: Minimal file; mainly confirms plugin composition and metadata.

## `meson.build`
- **Purpose**: Build definition for `gstsubparse` shared library in gst-plugins-base.
- **Important symbols/config**:
  - Source list includes core + format parsers.
  - Feature gate: `if get_option('subparse').disabled() subdir_done()`.
  - Library target: `library('gstsubparse', ... dependencies: [gst_base_dep], install_dir: plugins_install_dir)`.
  - Populates `plugin_sources` docs mapping.
- **Dependencies**: Meson variables from parent build (`gst_plugins_base_args`, include dirs, plugin install path).
- **Integration role**: Controls compilation and install of this plugin module.
- **Risks/limitations**: Missing a source/header here silently drops parser support at build time.
- **Study notes**: First place to verify when parser files are added/removed.

## `mpl2parse.c`
- **Purpose**: Parser for MPL2 subtitles (`[start][end] text`), producing pango-markup-friendly text.
- **Important symbols/config**:
  - `mpl2_parse_line()` parses decisecond timestamps and line splits (`|`).
  - Leading `/` toggles italics for stanza; escaped text via `g_markup_escape_text`.
  - `parse_mpl2()` wrapper increments parser state counter.
- **Dependencies**: `ParserState` contract from `gstsubparse.h`; GLib string/markup.
- **Integration role**: Selected by autodetect in `gst_sub_parse_format_autodetect()` and called through `subparse` dispatcher.
- **Risks/limitations**:
  - Limited styling semantics (mostly italics).
  - Parsing strictness around bracket format; malformed lines dropped.
- **Study notes**: Simple example of stateless per-line parsing with timestamps embedded per cue line.

## `mpl2parse.h`
- **Purpose**: Declares `parse_mpl2(ParserState*, const gchar*)`.
- **Dependencies**: `gstsubparse.h`.
- **Integration role**: Interface for `gstsubparse.c`.
- **Risks/limitations**: None beyond parser contract correctness.
- **Study notes**: Minimal header.

## `qttextparse.c`
- **Purpose**: Parser for QuickTime text subtitle format with inline tags controlling style/colors/font/timing semantics.
- **Important symbols/config**:
  - Private context `GstQTTextContext` in `state->user_data`.
  - Lifecycle: `qttext_context_init()`, `qttext_context_deinit()`.
  - Tag parsing: `qttext_parse_tag()` handles `{font}`, `{size}`, `{textColor}`, `{backColor}`, `{bold|italic|plain}`, `{timescale}`, `{timestamps}`.
  - Timestamp parsing: `qttext_parse_timestamp()` supports with/without decimal.
  - Markup assembly: `<span ...>` attributes reflecting QTtext style state.
- **Dependencies**: GLib allocation/string; GStreamer time scaling helpers; shared `ParserState`.
- **Integration role**: Format-specific backend used when autodetect picks `QTTEXT`; emits styled pango-markup text and timing.
- **Risks/limitations**:
  - Parser uses many ad-hoc scans and case-sensitive tag matching.
  - Unknown/bad tags mostly warned and ignored; malformed sequences can degrade output.
  - Potential timing issues if unusual timescale/timestamp forms occur.
- **Study notes**: Richest format-specific state machine here; useful for understanding parser `user_data` usage.

## `qttextparse.h`
- **Purpose**: Declares QTtext parse function and context init/deinit hooks.
- **Dependencies**: `gstsubparse.h`.
- **Integration role**: Required for parser dispatch and cleanup in `gstsubparse.c`.
- **Risks/limitations**: None standalone.
- **Study notes**: Confirms QTtext parser needs explicit context lifecycle.

## `samiparse.c`
- **Purpose**: SAMI subtitle parser with custom lightweight HTML-like tokenizer/parser and conversion to pango-ish markup output.
- **Important symbols/config**:
  - Private `GstSamiContext` stored in `ParserState.user_data`.
  - Internal HTML parser scaffolding: `HtmlContext`, `HtmlParser`, `html_context_parse()`.
  - Entity handling: large HTML/XML entity maps + numeric entity support in `unescape_string()`.
  - Sync/timing handling via `<sync start=...>` and result buffering (`time1/time2`, `has_result`).
  - Style/tag state stack (`state` string) to auto-close broken/unbalanced tags.
- **Dependencies**: GLib strings/unicode helpers; shared parser state APIs.
- **Integration role**: Specialized parser for SAMI chosen by autodetect; robust against common malformed SAMI/HTML-ish input.
- **Risks/limitations**:
  - Handwritten markup parser is complex and easier to break with hostile/malformed content.
  - Depth capped at 64 to mitigate DoS; still many custom parsing branches.
  - Ruby/furigana handling is partial (notes indicate limited support pending pango capabilities).
- **Study notes**: Most complex parser module; key for resilience logic (state recovery, reset on parse failure, malformed tag handling).

## `samiparse.h`
- **Purpose**: Declares SAMI parse and context lifecycle/reset functions.
- **Dependencies**: `gstsubparse.h`.
- **Integration role**: Used by `gstsubparse.c` for init/reset/deinit and per-line parsing.
- **Risks/limitations**: None standalone.
- **Study notes**: Signals SAMI parser has persistent state and discontinuity reset behavior.

## `tmplayerparse.c`
- **Purpose**: Parser for TMPlayer subtitle variants (multiple timestamp syntaxes, optional multiline indexing, optional empty separators).
- **Important symbols/config**:
  - `tmplayer_parse_line()` accepts `hh:mm:ss:`, `hh:mm:ss=`, `hh:mm:ss,line=`.
  - `tmplayer_process_buffer()` converts `|` to newline and flushes accumulated text.
  - Duration inferred from next cue timestamp; empty line can flush with unknown duration.
  - `parse_tmplayer()` increments line counter state.
- **Dependencies**: Shared `ParserState`; GLib string utilities.
- **Integration role**: Chosen by autodetect; feeds generic pipeline that may clamp long inferred durations (`max_duration` set by caller).
- **Risks/limitations**:
  - Heuristic handling of malformed lines and missing separators can drop cues.
  - Duration inference depends on following lines; end-of-stream behavior requires explicit forced flush upstream.
- **Study notes**: Good example of parser where cue duration is not explicit and must be post-derived.

## `tmplayerparse.h`
- **Purpose**: Declares TMPlayer parse entrypoint.
- **Dependencies**: `gstsubparse.h`.
- **Integration role**: Parser dispatch linkage.
- **Risks/limitations**: None standalone.
- **Study notes**: Minimal header for one function.

