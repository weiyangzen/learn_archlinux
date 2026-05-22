# Research: `sources/base-system/bash/support/texi2dvi`

## Purpose
Comprehensive shell driver that compiles Texinfo/LaTeX inputs into DVI/PDF/PS/HTML/Info/Text outputs, iterating TeX toolchain passes until cross-references stabilize.

## Important Symbols / Config
- High-level actions/build modes: `compile`, `mostly-clean`; `local|tidy|clean`.
- Output controls: `--dvi`, `--pdf`, `--dvipdf`, `--ps`, `--html`, `--info`, `--text`, `-o`.
- Iteration and convergence:
- `max_iters`, `run_tex_suite`, `xref_files_changed`, `generated_files_get_*`.
- Tool orchestration functions:
- `make_tex_cmd`, `run_tex`, `run_bibtex`, `run_index`, `run_tex4ht`, `run_dvipdf`, `run_makeinfo`, `run_hevea`.
- Auxiliary-file detection strategy:
- via `-recorder` (`.fls`) or `\openout` log scanning, selected by `decide_aux_files_method` and `TEXI2DVI_USE_RECORDER`.
- Key env integrations: `TEX`, `PDFTEX`, `LATEX`, `MAKEINFO`, `BIBTEX`, `BIBER`, `DVIPS`, `DVIPDF`, `TEXINDEX`, `TEXINDY`, etc.

## Dependencies
- POSIX shell + core text tools (`sed`, `grep`, `tar`, `cmp`, `diff`, etc.).
- External TeX ecosystem binaries and optional HeVeA/TeX4HT stack.

## Integration Role
Primary documentation build orchestrator for legacy Texinfo workflows; handles preprocessing, include paths, auxiliary file lifecycle, and destination installation.

## Risks
- Heavy `eval`/string-assembled command paths are complex and sensitive to quoting/filename edge cases.
- Very broad compatibility logic raises maintenance burden across old tool versions.
- Multiple side-effect directories/files (`*.t2d`, backups, moved outputs) can be fragile under parallel/concurrent builds.

## Study Notes
- Script is function-heavy and deliberately portable to older shells.
- Contains robust logic for weird filenames and for avoiding stale aux-file contamination in tidy builds.
