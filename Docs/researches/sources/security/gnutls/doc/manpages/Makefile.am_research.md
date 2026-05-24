# Research: sources/security/gnutls/doc/manpages/Makefile.am

Source group: `group-026536-4b0d3172c064`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/doc/manpages/Makefile.am`

**Purpose**
- Automake recipe for generating and packaging GnuTLS manpages:
  - CLI tool manpages (`*.1`) from JSON option specs via `cligen/cli-docgen.py`.
  - API manpages (`*.3`) from headers/C sources via `doc/scripts/getfuncs.pl` + `doc/scripts/gdoc`.

**Important Symbols / Configuration**
- `man_MANS`: install set; populated conditionally.
- `TOOLS_MANS`, `SRP_MANS`, `DANE_MANS`: CLI manpage groups.
- Feature gates:
  - `if ENABLE_TOOLS` enables tool manpages.
  - Nested `if ENABLE_SRP` / `if ENABLE_DANE` add optional tool pages.
  - `if ENABLE_DOC` adds `APIMANS` (`*.3` API docs) to install set.
- `APIMANS`: very large explicit list of API manpages; treated as authoritative static manifest.
- `EXTRA_DIST` and `MAINTAINERCLEANFILES`: include generated manpages/stamps in dist and maintainer-clean workflow.
- `CLIGEN_ARGS`: shared metadata (license/package/version/authors/copyright/bug email).
- `stamp_mans`: bulk generator target for API manpages; `$(APIMANS): stamp_mans`.

**Dependencies**
- Included make fragment: `-include $(top_srcdir)/doc/doc.mk` (likely defines `HEADER_FILES`, `C_SOURCE_FILES`, and common doc vars used later).
- Python toolchain: `$(PYTHON)` + `cligen/cli-docgen.py` with `PYTHONPATH=$(top_srcdir)/cligen`.
- Perl/shell tooling: `doc/scripts/getfuncs.pl`, `doc/scripts/gdoc`.
- Per-tool inputs: `src/*-options.json` and `doc/*-(see-also|examples|description|files).texi`.

**Integration Role**
- Sits at the boundary between source interfaces and shipped docs:
  - Converts CLI option schemas into installable man1 pages.
  - Converts exported C API surface into man3 pages.
- `compare-makefile` is a consistency check that diffs generated `APIMANS += ...` lines against current `Makefile.am`; intended to catch API/doc manifest drift before release.

**Risks**
- **Manifest drift risk:** `APIMANS` is manually enumerated; new/removed API symbols can desync unless `compare-makefile` is run.
- **Conditional install mismatch:** `EXTRA_DIST` always includes many manpages even if not installed under current feature flags; expected but easy to misread during packaging/debugging.
- **Toolchain fragility:** generation depends on Perl/Python scripts and doc.mk-provided vars; changes there can silently alter or break doc output.
- **Metadata staleness:** hardcoded `CLIGEN_ARGS` fields (e.g., copyright years/authors text) require manual upkeep.

**Study Notes**
- For CLI doc changes, inspect corresponding `src/*-options.json` and `.texi` include files; this Makefile mostly wires them together.
- For API doc coverage, treat `compare-makefile` as the key maintenance guardrail.
- `stamp_mans` regenerates all API manpages in one pass; failures likely originate from header parsing (`getfuncs.pl`) or `gdoc` extraction over `$(C_SOURCE_FILES)`.

