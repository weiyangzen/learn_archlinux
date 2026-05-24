# Research: sources/virtualization-containers/libvirt/build-aux/Makefile.nonreentrant

Source group: `group-029527-b19cbda5f7a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/build-aux/Makefile.in`
- **Purpose**: Template makefile used only for syntax-check execution in Meson builds; it injects tool paths and directory roots at configure time.
- **Important symbols/config**: `top_srcdir`, `top_builddir`, `FLAKE8`, `BLACK`, `RUNUTF8`, `PYTHON`, `PERL`, `GREP`, `SED`, `AWK`; then `include $(top_srcdir)/build-aux/syntax-check.mk`.
- **Dependencies**: Requires configured substitutions from Meson (`configure_file`) and the referenced `syntax-check.mk`.
- **Integration role**: Acts as the bridge between Meson’s tool discovery and GNU Make-based `sc_*` checks.
- **Risks**: If substitutions are empty/wrong (missing tools, incorrect paths), many `sc_*` targets silently skip or fail unexpectedly.
- **Study notes**: This file is intentionally minimal; behavior lives almost entirely in `syntax-check.mk`.

### `sources/virtualization-containers/libvirt/build-aux/Makefile.nonreentrant`
- **Purpose**: Canonical list of libc/network APIs considered non-reentrant/thread-unsafe, used to build a regex for lint checks.
- **Important symbols/config**: `NON_REENTRANT` list; `space` trick; `NON_REENTRANT_RE=$(subst $(space),|,$(NON_REENTRANT))`.
- **Dependencies**: Included by `syntax-check.mk` (`sc_prohibit_nonreentrant`).
- **Integration role**: Central policy source for banning unsafe calls across C code.
- **Risks**: List drift versus modern libc behavior; false positives/negatives if a function is platform-safe or wrapper-safe; broad regex can catch comments/edge text unless excluded.
- **Study notes**: Header comments document how list was generated and why inet* was manually appended.

### `sources/virtualization-containers/libvirt/build-aux/check-spacing.pl`
- **Purpose**: Perl style checker focused on C spacing/syntax conventions beyond simple grep checks.
- **Important symbols/config**: `$ret` global failure status; `$incomment` multi-line comment state; sequential regex checks for function-call spacing, keyword spacing, `;`/`,` placement, `=` spacing, typedef `)(` spacing.
- **Dependencies**: Perl runtime; invoked by `sc_spacing-check` in `syntax-check.mk`.
- **Integration role**: Enforces formatting invariants that are hard to express in one grep rule.
- **Risks**: Regex parser is approximate (string/comment handling is heuristic), so complex macros or unusual C constructs may trigger false positives/false negatives.
- **Study notes**: It intentionally strips quoted strings and comment regions before matching, but does not fully parse C grammar.

### `sources/virtualization-containers/libvirt/build-aux/meson.build`
- **Purpose**: Meson-side orchestration for syntax-check tests when building from a git checkout.
- **Important symbols/config**: `flake8_path`, `black_path`; OS-conditional selection of `gmake/gsed/ggrep` on FreeBSD/macOS; `syntax_check_conf`; dynamic extraction of `sc_*` targets via `sed`; `test(... suite: 'syntax-check')`.
- **Dependencies**: Meson, git checkout, make, sed/grep/awk, Python/Perl, optional flake8/black.
- **Integration role**: Converts legacy Make `sc_*` targets into Meson tests and ensures each rule is individually runnable in CI.
- **Risks**: Fragile target discovery if `syntax-check.mk` target format changes; reliance on GNU userland names on non-Linux; skipped entirely outside git repos.
- **Study notes**: This is a compatibility harness, not the policy source.

### `sources/virtualization-containers/libvirt/build-aux/syntax-check.mk`
- **Purpose**: Main policy engine for repository-wide style, safety, portability, i18n, and architectural constraints, derived from gnulib `maint.mk` patterns and heavily customized for libvirt.
- **Important symbols/config**:  
  - `VC_LIST` / `VC_LIST_EXCEPT` file selection pipeline from git tree.  
  - `_sc_search_regexp` macro implementing reusable prohibit/require logic with filters and halting messages.  
  - Large `sc_*` target set (API bans, formatting, include layering, translation checks, portability checks, tooling checks like flake8/black/cppi/custom scripts).  
  - `exclude_file_name_regexp--<rule>` exception matrix per rule.
- **Dependencies**: GNU make shelling to `grep/sed/awk/perl/find/xargs/git`, optional `cppi`, Python helper scripts under `scripts/`, included `Makefile.nonreentrant`.
- **Integration role**: Authoritative static-policy gate for `meson test` syntax-check suite; codifies project coding standards and migration constraints.
- **Risks**:  
  - High regex complexity can create maintenance burden and accidental overmatching.  
  - Heavy dependency on GNU tool semantics and shell quoting correctness.  
  - Exception list growth can mask real regressions if not pruned.  
  - Performance cost on large trees due to many full-repo grep passes.
- **Study notes**: Start from `_sc_search_regexp`, then study representative rules (`sc_prohibit_*`, `sc_require_*`), then exceptions; this gives the mental model for adding/modifying checks safely.

