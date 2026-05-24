# Research: sources/security/gnutls/doc/doxygen/Doxyfile.orig

Source group: `group-026532-450db98a1c98`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/security/gnutls/doc/doxygen/Doxyfile.in](/home/sansha/Github/learn_archlinux/sources/security/gnutls/doc/doxygen/Doxyfile.in)

- **Purpose**: Project-specific Doxygen template used by build tooling; `@PACKAGE@` and `@VERSION@` indicate configure-time substitution into a generated `Doxyfile`.
- **Important configuration**:
  - Metadata: `PROJECT_NAME=@PACKAGE@`, `PROJECT_NUMBER=@VERSION@`.
  - Scope: `INPUT=../../`, `RECURSIVE=YES`, large `EXCLUDE_PATTERNS` blacklist to skip generated/config/test/C++ wrapper/OpenSSL-related paths.
  - Extraction: `EXTRACT_ALL=YES`, `EXTRACT_LOCAL_CLASSES=YES`, C-oriented output via `OPTIMIZE_OUTPUT_FOR_C=YES`.
  - Browsing: `SOURCE_BROWSER=YES`, `FILTER_SOURCE_FILES=YES`.
  - Output: `GENERATE_HTML=YES`, `GENERATE_LATEX=YES`, most other formats off; `HAVE_DOT=NO` disables graphviz graph generation despite graph flags being set.
- **Dependencies**: Doxygen (config format from 1.5.6 era), Autotools/configure substitution pipeline, optional Perl path (`/usr/bin/perl`) and optional Graphviz (`dot`, currently disabled).
- **Integration role**: Central doc-generation policy for GnuTLS docs build; tunes extraction to C codebase and trims noisy/unwanted trees while still scanning most repo sources.
- **Risks**:
  - `EXTRACT_ALL=YES` can publish undocumented/internal APIs by default.
  - `FULL_PATH_NAMES=YES` may leak full build path layout into generated docs.
  - Broad `INPUT=../../` makes output sensitive to tree layout changes; exclusion list can silently miss new directories/files.
  - Old Doxygen-version assumptions may drift with modern Doxygen behavior.
- **Study notes**: Compare against generated runtime `Doxyfile` in build artifacts to verify substitutions and final include/exclude set; this file contains the real project intent, unlike stock defaults.

---

### [sources/security/gnutls/doc/doxygen/Doxyfile.orig](/home/sansha/Github/learn_archlinux/sources/security/gnutls/doc/doxygen/Doxyfile.orig)

- **Purpose**: Near-stock baseline Doxygen config (template output) kept for reference; mostly defaults, not tuned to GnuTLS.
- **Important configuration**:
  - Empty project metadata (`PROJECT_NAME`, `PROJECT_NUMBER`) and empty `INPUT`.
  - Conservative extraction defaults (`EXTRACT_ALL=NO`), non-recursive (`RECURSIVE=NO`).
  - Source browsing disabled (`SOURCE_BROWSER=NO`, `FILTER_SOURCE_FILES=NO`).
  - `OPTIMIZE_OUTPUT_FOR_C=NO` (generic language mode).
- **Dependencies**: Doxygen only; minimal project/build integration because key inputs are unset.
- **Integration role**: Acts as a canonical “before customization” reference to see what was changed in `Doxyfile.in`.
- **Risks**:
  - If used directly, docs are likely incomplete or empty (`INPUT` unset).
  - Easy to misread as active config; could cause regressions if accidentally restored over `Doxyfile.in`.
- **Study notes**: Treat as diff anchor for auditing customization choices (notably `EXTRACT_ALL`, recursive scan, C optimization, source browser, and exclusion policy).

