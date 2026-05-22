# Research: sources/base-system/bash/doc/Makefile.in

## Purpose
Autoconf-substituted make template for building, converting, cleaning, and installing Bash documentation artifacts (man/info/html/dvi/pdf/postscript/text) and FAQ packaging variants.

## Important Symbols and Config
- Autoconf placeholders: `@PACKAGE_*@`, `@srcdir@`, `@top_srcdir@`, `@BUILD_DIR@`, `@prefix@`, `@mandir@`, `@infodir@`, `@docdir@`, `@htmldir@`, `@INSTALL_DATA@`.
- Toolchain variables: `MAKEINFO`, `TEXI2DVI`, `TEXI2PDF`, `DVIPS`, `GROFF`, `NROFF`, optional `DVIPDF`/`PSPDF`, local helper `MAN2HTML` and `htmlpost.sh`.
- Core targets:
  - Build aggregations: `all`, `everything`, `ps`, `dvi`, `info`, `text`, `html`, `pdf`
  - Installation: `install`, `install_builtins`, `install_everything`, `install-html`
  - Cleanup: `mostlyclean`, `clean`, `distclean`, `maintainer-clean`, `maybe-clean`
  - Special generation: `faq*`, `inst`, `posix`, `rbash`, `xdist`
- Key artifact sets: `CREATED_PS`, `DVIFILES`, `INFOFILES`, `MAN0FILES`, `HTMLFILES`, `CREATED_PDF`, `PDFFILES`, `OTHER_DOCS`.

## Dependencies
- Reads docs from `doc/` and Readline docs via `$(topdir)/lib/readline/doc`.
- Uses support scripts/programs in `support/` (`texi2dvi`, `texi2html`, `man2html`, `mkdirs`, `mkinstalldirs`) and doc-local scripts (`htmlpost.sh`, `mkfaqvers`, `mkinstall`, `mkposix`, `mkrbash`).
- Depends on external tool availability (`groff`, `dvips`, TeX tooling, Ghostscript for optional conversions).

## Integration Role
- Build-system bridge between configured source tree and distributable/installable documentation.
- Encodes packaging behavior (`DESTDIR`, optional html install, `install-info` registration).
- Supports release engineering tasks (`xdist`, derived INSTALL/POSIX/RBASH documents).

## Risks
- Toolchain fragility: optional converters may be missing; experimental PDF path comments indicate variability.
- `maybe-clean` path-comparison logic can leave/generated artifacts depending on in-tree vs out-of-tree build context.
- Install behavior for builtins manpage is partly commented/manual, increasing packaging divergence risk.

## Study Notes
- This file is operationally central for doc packaging and should be read with the configure output `Makefile` in build dirs.
- Distinguish generated artifacts from maintained sources when auditing doc diffs.
- `faq` targets show how publication headers/version wrappers are assembled from templates.
