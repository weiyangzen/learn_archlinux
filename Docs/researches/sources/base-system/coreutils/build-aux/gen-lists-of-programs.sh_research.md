# Research: sources/base-system/coreutils/build-aux/gen-lists-of-programs.sh

Source group: `group-001142-ee31a43ec77b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/build-aux/gen-lists-of-programs.sh`
- **Purpose**: Single source of truth for coreutils program classification, emitting different list formats for `configure.ac` (Autoconf), `src/local.mk` (Automake), or plain listing.
- **Important symbols/config**:
  - `disabled_by_default_progs`: install-disabled unless `--enable-install-program=...`.
  - `build_if_possible_progs`: feature-gated at configure time.
  - `build_if_appropriate_progs`: built for docs/manpage generation when meaningful.
  - `normal_progs`: default build/install set.
  - Modes: `--autoconf`, `--automake`, `--list-progs`.
- **Dependencies**: POSIX shell, `sed`, `echo`, and downstream gnulib/autotools macros (`gl_ADD_PROG`, `gl_INCLUDE_EXCLUDE_PROG`).
- **Integration role**: Prevents duplicated program lists across build metadata; drives both selection logic and make target lists.
- **Risks**:
  - Quoting/whitespace fragility when converting list text to comma-separated macro input.
  - Special handling of `[` (`@<:@`) is easy to break if refactored.
  - Any list drift directly affects packaging/install defaults.
- **Study notes**:
  - Verify consumers in `configure.ac` and `src/local.mk` match emitted variable names exactly.
  - Check behavior of enable/disable options against `no_install_progs_default`.

### `sources/base-system/coreutils/build-aux/gen-single-binary.sh`
- **Purpose**: Generates Automake rules for single-binary mode by transforming per-program build variables into `noinst_LIBRARIES` static archive targets (`libsinglebin_<cmd>.a`).
- **Important symbols/config**:
  - `LOCAL_MK`: input `src/local.mk`.
  - `GEN_LISTS_OF_PROGRAMS`: pulls canonical command set via `--list-progs`.
  - `ALL_PROGRAMS`: excludes `coreutils`, `libstdbuf.so`; remaps `[` to `_`.
  - Dynamic variables: `src_<cmd>_SOURCES`, `src_<cmd>_LDADD`, etc., loaded via `eval`.
  - `override_single from to`: reuses slimmer implementations (e.g., `dir -> ls`, `sha256sum -> cksum`).
- **Dependencies**: POSIX shell tools (`grep`, `tr`, `cut`, `sed`, `dirname`, `find` not used here), and generated list script.
- **Integration role**: Bridges normal multi-binary build metadata into single-binary link architecture without manually duplicating rules.
- **Risks**:
  - Heavy `eval` use on parsed `local.mk` content; correctness/safety depends on strict line patterns.
  - Parsing of make syntax is partial; complex/multiline assignments may be missed.
  - CFLAGS main-symbol rewrite (`-Dmain=...`) is brittle and sensitive to compiler/preprocessor behavior.
- **Study notes**:
  - Validate generated output against real `src/local.mk` edge cases (`+=`, quoting, variable indirection).
  - Confirm override mappings preserve semantics and dependencies for aliased utilities.

### `sources/base-system/coreutils/build-aux/git-log-fix`
- **Purpose**: Metadata instructions file for `gitlog-to-changelog --amend=FILE`, allowing per-commit log/metadata fixes through Perl-evaluable expressions.
- **Important symbols/config**: No concrete rules shown; only contract comment describing expected format and usage.
- **Dependencies**: `gitlog-to-changelog` toolchain and Perl-eval capable amendment processing.
- **Integration role**: Post-processing layer for changelog generation quality/control.
- **Risks**:
  - Perl-eval expressions can be powerful and error-prone.
  - Empty or stale amend rules can silently reduce changelog fidelity.
- **Study notes**:
  - Locate actual amendment entries (if any) in full file/history to assess active behavior.
  - Check CI/release scripts for invocation of `--amend=build-aux/git-log-fix`.

### `sources/base-system/coreutils/build-aux/makeinfo-wrapper.sh.in`
- **Purpose**: Wrapper around `@MAKEINFO@` that post-processes generated HTML anchors, replacing `_002d` escapes with `-` for option-related IDs.
- **Important symbols/config**:
  - `@MAKEINFO@`: substituted by configure.
  - `process_html()`: applies `sed` transform only on lines matching `_002doption` IDs.
  - HTML-mode gate: activates only when args contain `--html`.
  - Output detection supports `-o <path>` and `--output=<path>`.
- **Dependencies**: Shell, configured makeinfo, `sed`, `find`, `mv`.
- **Integration role**: Documentation build hygiene step, correcting anchor formatting from Texinfo output for `@optAnchor` usage.
- **Risks**:
  - Argument parsing is minimal; uncommon makeinfo output patterns may bypass processing.
  - `find` + line-based `read` avoids NUL safety; filenames with newlines are problematic.
  - Conditional rewrite tied to specific anchor pattern; broader escaping issues remain untouched.
- **Study notes**:
  - Verify generated HTML anchor compatibility with external links/tooling.
  - Confirm behavior for single-file output vs directory output in current doc build pipeline.

