# Research: sources/multimedia/ffmpeg/doc/bitstream_filters.texi

Source group: `group-023278-20ad14e00cd0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/doc/Doxyfile`
- **Purpose**: Doxygen configuration for FFmpeg API docs generation (output under `doc/doxy/html` via wrapper/build rules).
- **Important configuration**:
  - Project/output: `PROJECT_NAME=FFmpeg`, `OUTPUT_DIRECTORY=doc/doxy`, `GENERATE_HTML=YES`, most non-HTML outputs disabled.
  - Parsing model: C-oriented (`OPTIMIZE_OUTPUT_FOR_C=YES`), preprocessing enabled with macro expansion (`ENABLE_PREPROCESSING=YES`, `MACRO_EXPANSION=YES`, `EXPAND_ONLY_PREDEF=YES`).
  - Visibility policy: aggressive extraction (`EXTRACT_ALL=YES`, `EXTRACT_PRIVATE=YES`, `EXTRACT_STATIC=YES`).
  - Input discovery: `RECURSIVE=YES`, excludes `*.git` and `*.d`; `INPUT` left empty (expects caller/wrapper to provide scope).
  - Source UX: `SOURCE_BROWSER=YES`, `REFERENCED_BY_RELATION=YES`, `REFERENCES_RELATION=NO`.
  - Graphviz disabled (`HAVE_DOT=NO`) so graph-related tags are effectively inactive.
  - `PREDEFINED` includes FFmpeg-specific macro shims (`__attribute__`, `DECLARE_ALIGNED`, `FF_PAD_STRUCTURE`, etc.) to keep parser stable.
- **Dependencies**: Doxygen runtime, plus wrapper-provided inputs and FFmpeg-generated config (`ffbuild/config.mak` in build flow).
- **Integration role**: Consumed by `doc/Makefile` `apidoc` target (`doc/doxy/html`) through `doc/doxy-wrapper.sh`; acts as central parser/format policy for generated API docs.
- **Risks**:
  - `EXTRACT_ALL=YES` can hide missing-doc quality signals.
  - Manual `PREDEFINED` drift can break parsing fidelity as macros evolve.
  - `INPUT` empty means behavior depends heavily on caller correctness.
- **Study notes**:
  - Treat this as a parser-compatibility file as much as a presentation file.
  - Check wrapper + `DOXY_INPUT` when diagnosing missing/extra API pages.

## `sources/multimedia/ffmpeg/doc/Makefile`
- **Purpose**: Orchestrates FFmpeg documentation build/install/clean for HTML, POD, manpages, txt, and API docs.
- **Important symbols/configuration**:
  - Feature-gated page sets via `CONFIG_*` (`HTMLPAGES`, `PODPAGES`, `MANPAGES`, `TXTPAGES`).
  - Dynamic page lists derive from enabled libs/components (`LIBRARIES-*`, `COMPONENTS-*`, `AVPROGS-yes`).
  - Conversion pipeline:
    - `.texi -> .html` (`makeinfo` or `texi2html` fallback),
    - `.texi -> .pod` (`texi2pod.pl`),
    - `.pod -> .1/.3` (`pod2man`),
    - `.texi -> .txt` (`makeinfo --no-headers`).
  - Generated texi fragments: `doc/avoptions_*.texi` from `doc/print_options`.
  - Dependency generation helper: `TEXIDEP` (`texidep.pl`) and auto-include of `%.d`.
  - API docs target: `doc/doxy/html` using `doc/Doxyfile` + `doc/doxy-wrapper.sh`.
- **Dependencies**: `perl`, `makeinfo` or `texi2html`, `pod2man`, Doxygen, host tool `print_options`, FFmpeg config artifacts.
- **Integration role**: Bridge between core build config and distributable docs; also controls install/uninstall paths (`DOCDIR`, `MANDIR`).
- **Risks**:
  - Toolchain variability (GNU Texinfo vs `texi2html`) can change output.
  - Generated dependency/include files can become stale if partial cleans happen.
  - Conditional page inclusion means packaged docs differ by build config.
- **Study notes**:
  - Start from `documentation` and `apidoc` targets to map full doc surface.
  - For missing docs, verify relevant `CONFIG_*` and generated `avoptions_*.texi`.

## `sources/multimedia/ffmpeg/doc/authors.texi`
- **Purpose**: Minimal authorship chapter for FFmpeg docs.
- **Important symbols/content**:
  - States authorship is “FFmpeg developers”.
  - Points to Git history and `MAINTAINERS` file for component ownership.
- **Dependencies**: Included by texi doc build; references external git URL and in-tree `MAINTAINERS`.
- **Integration role**: Policy/documentation pointer rather than a maintained static contributor list.
- **Risks**: Low; depends on external URL stability and reader access to repository history.
- **Study notes**: This file intentionally avoids duplication of contributor metadata.

## `sources/multimedia/ffmpeg/doc/bitstream_filters.texi`
- **Purpose**: Canonical user-facing reference for FFmpeg bitstream filters (BSFs), options, and examples.
- **Important symbols/configuration**:
  - Build-time controls documented: `--list-bsfs`, `--disable-bsfs`, `--enable-bsf`, `--disable-bsf`.
  - CLI contract: per-stream `-bsf[:spec]` with comma-separated filters and `key=value` params.
  - Covers many BSFs across codecs/containers (metadata rewrite, annexb conversion, core extraction, packet mutation/testing, subtitle/data conversions, timestamp manipulation).
  - Explicitly notes auto-insert behavior for some muxers (e.g., `h264_mp4toannexb`, `hevc_mp4toannexb`, `aac_adtstoasc` contexts).
- **Dependencies**:
  - Depends on actual BSF implementations and option parsers in libavcodec/ff* tools.
  - Built into multiple output formats via doc Makefile pipeline.
- **Integration role**: Functional contract between implementation and operators/users; source for manpage/html/pod sections.
- **Risks**:
  - High drift risk: defaults, supported values, or auto-insert behavior can desync from code.
  - Example commands may age as muxer/codec behavior evolves.
- **Study notes**:
  - Use as entry map, then verify each filter’s current `AVOption` set in code for exact runtime truth.
  - Good taxonomy: conversion BSFs, metadata BSFs, debugging/fuzzing BSFs, subtitle/data bridging BSFs.

## `sources/multimedia/ffmpeg/doc/bootstrap.min.css`
- **Purpose**: Vendored minified frontend stylesheet (Bootstrap v3.2.0 + normalize) used by FFmpeg HTML docs.
- **Important symbols/configuration**:
  - Header identifies version/license (Bootstrap 3.2.0, MIT).
  - Includes full Bootstrap CSS utility/component stack and glyphicons font-face declarations.
- **Dependencies**:
  - Expected companion font assets (`../fonts/glyphicons-halflings-regular.*`) for icon rendering.
  - Listed directly in `HTMLPAGES` in `doc/Makefile`, so copied/installed with docs.
- **Integration role**: Provides baseline layout/theme for generated static HTML documentation.
- **Risks**:
  - Vendored/minified third-party asset is hard to diff/audit locally.
  - Old framework version may carry long-term maintenance/security debt if interactive components are used with untrusted markup.
  - Font path assumptions can break icons in relocated deployments.
- **Study notes**:
  - Treat as upstream artifact; prefer replacement/upgrade as a whole rather than patching minified content.
  - Check whether `style.min.css`/`default.css` override key Bootstrap defaults in FFmpeg docs.

## `sources/multimedia/ffmpeg/doc/build_system.txt`
- **Purpose**: Human-readable quick guide to FFmpeg’s custom build system features for developers.
- **Important symbols/configuration**:
  - Make variables documented: `V` (verbose), `DESTDIR` (staged install), `GEN=1` (generate missing/mismatched references).
  - Key targets: `all`, `fate*`, `install`, `examples`, `checkheaders`, `alltools`, `config`, and fuzzing targets (`tools/target_dec_*_fuzzer`, `tools/target_bsf_*_fuzzer`).
  - Useful make usage notes: `make -t`, `make -j<num>`, `make -k`.
- **Dependencies**: Assumes configured FFmpeg tree and external tooling for tests/fuzzers where applicable.
- **Integration role**: Onboarding/reference doc that explains practical build/test entry points not obvious from raw Makefiles.
- **Risks**:
  - Can become stale relative to evolving targets/options.
  - Some guidance is operationally terse (e.g., caveats of `make -t`, `make -k`) and may be misused by newcomers.
- **Study notes**:
  - Use this as a navigation index, then confirm exact behavior in top-level `Makefile`/`configure`.
  - Fuzzer target patterns are especially useful for security-focused workflows.

