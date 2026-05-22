# Research: `sources/base-system/bash/support/texi2html`

## Purpose
Legacy Perl converter (`texi2html 1.64`) transforming Texinfo into HTML, with optional `latex2html`-based rendering for `@math`/`@tex` fragments and extensive customizable layout hooks.

## Important Symbols / Config
- Embedded initialization/config system (`texi2html.init`) plus optional runtime init files:
- `/usr/local/etc/texi2htmlrc`, `~/.texi2htmlrc`, custom `-init_file`, and `texi2html.ext`.
- Option parsing via embedded `Getopt::MySimple` wrapper over `Getopt::Long`.
- Core document pipeline is multi-pass:
- Pass 1: parse commands/macros/sections and build structural maps.
- Pass 2/3: style/menu/index/xref substitutions.
- Pass 4: footnotes/final cleanup.
- Pass 5: emit split/monolithic HTML files plus Toc/Overview/About/frames.
- Key structures:
- section/node maps (`%node2href`, `%node2next`, `%sec2node`, `%sec2number`),
- index model (`$index_properties`, `EnterIndexEntry`, `PrintIndex`),
- style/format maps (`%style_map`, `%format_map`, `$complex_format_map`).
- Optional l2h subsystem (`l2h_*` functions): generates temporary LaTeX, runs `latex2html`, caches extracted fragments in `l2h_cache.pm`.

## Dependencies
- Perl 5, `Getopt::Long`, `Exporter`; dynamic `require` for local init/extensions.
- Optional external `latex2html` and TeX tools when `-l2h` is enabled.
- File-system write access for many output artifacts.

## Integration Role
Provides a highly configurable historical Texinfo-to-HTML pipeline, including navigation panel generation, split-page topology, index/glossary linking, and themed output hooks.

## Risks
- Very old code style: no strict enforcement, heavy globals, dynamic `eval` and runtime `require`.
- Complex regex/string parsing of Texinfo can be brittle on edge cases.
- Security posture is weak for untrusted inputs/configs (exec/require/eval surfaces).

## Study Notes
- Script embeds both default config and helper module code directly, making it self-contained but large.
- Layout is intentionally override-friendly through `T2H_DEFAULT_*` function-pointer variables.
