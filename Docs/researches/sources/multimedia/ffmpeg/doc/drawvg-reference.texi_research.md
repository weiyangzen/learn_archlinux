# Research: sources/multimedia/ffmpeg/doc/drawvg-reference.texi

Source group: `group-023279-2132ce08f4ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/doc/codecs.texi`

- **Purpose**: Canonical Texinfo reference for libavcodec global codec options (decode/encode), plus links to encoder/decoder-specific docs.
- **Important symbols/configuration**:
  - Generic options: `b`, `ab`, `bt`, `g`, `ar`, `ac`, `profile`, `level`, `threads`, `thread_type`, `flags`, `flags2`, `strict`, `err_detect`, color metadata (`color_primaries`, `color_trc`, `colorspace`, `color_range`, `chroma_sample_location`), etc.
  - Side-data export controls: `export_side_data` (`mvs`, `prft`, `venc_params`, `film_grain`, `enhancements`).
  - Performance/behavior knobs: skip/discard (`skip_frame`, `skip_idct`, `skip_loop_filter`), motion estimation compare families (`cmp`, `subcmp`, `mbcmp`, etc.).
  - Conditional includes: `@include decoders.texi` / `encoders.texi` guarded by `config-writeonly` and `config-readonly`.
- **Dependencies**: FFmpeg CLI option parser; `AVCodecContext`; `libavutil/opt.h`; related docs (`ffmpeg-utils`, examples like `doc/examples/export_mvs.c`).
- **Integration role**: Shared contract between user-facing CLI/API behavior and codec implementation capabilities; feeds manpage generation.
- **Risks**:
  - Very large option surface with mixed scope (audio/video/subtitles, decode vs encode) can cause misuse.
  - Some options are legacy/deprecated in practice; docs must track implementation to avoid drift.
  - Security-sensitive toggles (`strict=experimental`, error-ignoring paths) can be misapplied.
- **Study notes**:
  - Map each documented option to `AVOption` definitions in source for trustworthiness checks.
  - Pay special attention to defaults and aliases (`sar`/`aspect`, `mpeg`/`limited`, etc.).
  - Trace side-data options end-to-end through frame/packet metadata consumers.

---

## `sources/multimedia/ffmpeg/doc/community.texi`

- **Purpose**: Governance and conduct spec for FFmpeg community operations.
- **Important symbols/configuration**:
  - Bodies: General Assembly (GA), Technical Committee (TC), Community Committee (CC).
  - Membership rules: active contributors threshold (20+ patches in 36 months), update dates (Jan 1 / Jul 1, 00:00 UTC).
  - Voting model: ranked voting, majority >50% of expressed ballots.
  - TC process details: RFC format constraints, response length limits, 96-hour decision windows.
- **Dependencies**: Mailing list workflows, voting infra (`https://vote.ffmpeg.org/`), helper script `tools/general_assembly.pl`, Code of Conduct enforcement.
- **Integration role**: Non-code policy baseline for decision-making, conflict arbitration, and contributor behavior.
- **Risks**:
  - Process details can age quickly (URLs, script assumptions, election cadence).
  - Ambiguity between “technical arbitration” vs “steering” can create interpretation conflicts.
- **Study notes**:
  - Cross-check with MAINTAINERS and devel-list practices for real-world adherence.
  - Compare TC/CC escalation language with current incident handling norms.

---

## `sources/multimedia/ffmpeg/doc/decoders.texi`

- **Purpose**: Decoder documentation for FFmpeg, including build-time enablement and decoder-specific options.
- **Important symbols/configuration**:
  - Build controls: `--list-decoders`, `--disable-decoders`, `--enable-decoder=...`.
  - Key decoder sections/options:
    - `av1` (`operating_point`)
    - `hevc` MV-HEVC view selection (`view_ids`, `view_ids_available`, `view_pos_available`)
    - `libdav1d` (`max_frame_delay`, deprecated `filmgrain`, `oppoint`, `alllayers`)
    - QSV common options (`async_depth`, `gpu_copy`)
    - Audio decoder knobs (e.g., AC-3 `drc_scale`, FLAC `-use_buggy_lpc`)
    - Subtitle decoders (`libaribcaption`, `dvbsub`, `dvdsub`, `libzvbi-teletext`) with rich rendering/format options.
- **Dependencies**: External libs (`libdav1d`, `libuavs3d`, `libxevd`, `libgsm`, `libaribcaption`, etc.); configure flags; ffplay/ffmpeg tool behavior.
- **Integration role**: Interface layer between codec wrappers/native decoders and user configuration.
- **Risks**:
  - Option names/defaults differ across wrappers and native decoders; easy to misconfigure.
  - Deprecation notices (e.g., libdav1d `filmgrain`) require downstream migration.
  - Subtitle rendering options can be player-dependent (ASS rectangle handling, font availability).
- **Study notes**:
  - Validate option availability per build (`ffmpeg -decoders`, `-h decoder=...`).
  - Track wrapper docs against upstream external library changes.

---

## `sources/multimedia/ffmpeg/doc/default.css`

- **Purpose**: Default stylesheet for FFmpeg documentation web pages.
- **Important symbols/configuration**:
  - Structural IDs: `#banner`, `#container`, `#navbar`, `#navbar_secondary`, `#body`, `#footer`.
  - Typographic/visual rules for headings (`h1`–`h4`), links, tables (`#repos`), code blocks (`pre`).
  - Global theme: dark page background with white content container and green heading/nav accents.
- **Dependencies**: HTML templates/IDs/classes generated by doc toolchain.
- **Integration role**: Defines baseline documentation look-and-feel and readability.
- **Risks**:
  - Legacy styling assumptions (fixed margins, low-responsive behavior).
  - Potential accessibility concerns (color contrast in some states).
- **Study notes**:
  - Audit against generated HTML to identify dead selectors.
  - Check contrast/spacing with modern accessibility tooling.

---

## `sources/multimedia/ffmpeg/doc/demuxers.texi`

- **Purpose**: Demuxer documentation covering format-specific behavior, options, and examples.
- **Important symbols/configuration**:
  - Build controls: `--list-demuxers`, `--disable-demuxers`, `--enable-demuxer=...`.
  - High-impact sections:
    - `concat` script syntax/directives (`file`, `duration`, `inpoint`, `outpoint`, `stream_*`, `safe`, `auto_convert`).
    - Streaming demuxers (`dash`, `hls`) with decryption/network reload/HTTP options.
    - `mov/mp4/3gp` security-relevant toggles (`enable_drefs`, `use_absolute_path`) and timestamp/edit-list handling.
    - `dvdvideo` operational model and navigation options (`title`, `pgc`, `menu_*`, `preindex`, `trim`).
    - Raw/image demuxers requiring explicit format hints (`rawvideo`, `image2`).
- **Dependencies**: `libavformat`; optional libs (`libdvdnav`, `libdvdread`, etc.); protocol/network stack; ffmpeg CLI.
- **Integration role**: Primary operator reference for ingest behavior and edge-case handling across containers/protocols.
- **Risks**:
  - Multiple options directly affect security posture (external refs, absolute paths, key material).
  - Timestamp/seek semantics are complex; easy to produce subtle A/V sync artifacts.
  - Demuxers buffering entire files/scripts (`max_size` patterns) can create memory pressure.
- **Study notes**:
  - Prioritize studying `concat`, `mov/mp4`, `hls`, `mpegts`, and `dvdvideo` due to operational complexity.
  - Verify default values in code for options with large behavioral impact.

---

## `sources/multimedia/ffmpeg/doc/developer.texi`

- **Purpose**: Core contributor/developer policy document (coding rules, API/ABI policy, patch flow, release process, testing expectations).
- **Important symbols/configuration**:
  - Language constraints: ISO C11 codebase, public headers C99-compatible; disallow VLAs/complex.
  - Style/naming rules: lowercase underscore for functions/vars, CamelCase types, `ff_`/`avpriv_` namespacing.
  - Development policy pillars: correctness, thread-safety, robustness, memory allocation via `av_malloc` family, no direct stdio.
  - Public API lifecycle: add/deprecate/remove workflow, `FF_API_*` guards, major/minor/micro version bump guidance.
  - Submission and review checklists; FATE regression requirements; release branch criteria and checklist.
- **Dependencies**: Mailing lists, Forgejo PRs, FATE infra, version headers, MAINTAINERS, tooling (`patcheck`, `git send-email`).
- **Integration role**: Normative governance for technical quality and compatibility guarantees across the project.
- **Risks**:
  - Long policy doc can diverge from current tooling/workflows if not maintained.
  - Strict process requirements may be inconsistently applied across subsystems.
- **Study notes**:
  - Treat as authoritative for contribution standards and API stability.
  - Cross-reference with current CI/review practice before enforcing process details.

---

## `sources/multimedia/ffmpeg/doc/devices.texi`

- **Purpose**: Introductory doc for libavdevice options and model (input device as demuxer, output device as muxer).
- **Important symbols/configuration**:
  - Option-setting pathways: CLI `-option value`, `AVFormatContext` options, `libavutil/opt.h`.
  - Delegation via conditional includes: `indevs.texi` and `outdevs.texi`.
- **Dependencies**: `libavdevice`, `libavformat` interface model, ffmpeg-formats manual.
- **Integration role**: Thin bridge chapter that frames device-specific docs and shared option semantics.
- **Risks**:
  - Minimal content; correctness depends heavily on included indev/outdev docs being synchronized.
- **Study notes**:
  - Read together with `indevs.texi`/`outdevs.texi`; this file is conceptual scaffolding.

---

## `sources/multimedia/ffmpeg/doc/doxy-wrapper.sh`

- **Purpose**: Shell wrapper to run Doxygen with FFmpeg-specific dynamic inputs (version and output settings).
- **Important symbols/configuration**:
  - Positional args: `OUT_DIR`, `SRC_DIR`, `DOXYFILE`, `DOXYGEN`, then extra `INPUT` paths (`$@`).
  - Version source: `VERSION` file if present; fallback to `git describe`.
  - Injected Doxygen config via stdin heredoc: `@INCLUDE`, `INPUT`, `HTML_TIMESTAMP=NO`, `PROJECT_NUMBER`, `OUTPUT_DIRECTORY`.
- **Dependencies**: POSIX shell, `git`, `cat`, Doxygen executable, repository layout.
- **Integration role**: Build helper ensuring generated docs carry repo-derived version metadata.
- **Risks**:
  - Unquoted variable expansions (`cd ${SRC_DIR}`, `INPUT = $@`) can break on spaces/special chars.
  - `git describe` fallback fails outside git checkout or with missing tags.
- **Study notes**:
  - Hardening opportunities: quote expansions, stricter error handling (`set -e`), validate required args/tools.

---

## `sources/multimedia/ffmpeg/doc/drawvg-reference.texi`

- **Purpose**: Full language reference for `drawvg` (vector graphics scripting for FFmpeg video overlays), including syntax, semantics, command catalog, and examples.
- **Important symbols/configuration**:
  - Grammar elements: commands/args, comments, expressions, blocks `{}`.
  - Core command families:
    - Path building (`M/L/C/Q/...`, `rect`, `circle`, `ellipse`, `roundedrect`)
    - Painting (`fill`, `eofill`, `stroke`, `preserve`)
    - Style/state (`setcolor`, `setrgba`, `sethsla`, gradients + `colorstop`, line cap/join/dash)
    - Transform/state stack (`translate`, `scale`, `rotate`, `resetmatrix`, `save`/`restore`)
    - Control flow/procedures (`if`, `repeat`, `break`, `proc`, `call`)
    - Metadata and debug (`getmetadata`, `print`)
  - Variables/functions:
    - Built-ins (`w`, `h`, `n`, `t`, `cx`, `cy`, etc.)
    - `p(x,y)`, `pathlen(n)`, `randomg(idx)` and detailed behavior differences from FFmpeg `random()`.
  - Extensive Cairo and SVG conceptual mapping with command aliases and implicit-command behavior.
- **Dependencies**: FFmpeg expression evaluator, frame metadata providers, Cairo graphics model, FFmpeg color syntax.
- **Integration role**: Primary spec for authoring/understanding drawvg scripts and interpreter behavior.
- **Risks**:
  - Parser edge cases (implicit commands vs variable names; comment parsing around `//`; expression/comment interaction).
  - State/matrix side effects can be non-obvious in complex scripts.
  - Numeric constraints (e.g., variable count limit noted as 20) may surprise advanced users.
- **Study notes**:
  - Best studied in layers: syntax → path/state model → control flow/procedures → expression functions.
  - Reproduce examples with `ffplay`/`ffmpeg -vf drawvg=...` to internalize runtime behavior.

