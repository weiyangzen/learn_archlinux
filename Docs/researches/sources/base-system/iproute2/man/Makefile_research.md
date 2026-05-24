# Research: sources/base-system/iproute2/man/Makefile

Source group: `group-003343-c843dd0023ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/iproute2/man/Makefile`

### Purpose
Top-level orchestrator Makefile for building, cleaning, installing, and validating iproute2 manpages across documentation subdirectories (`man3`, `man7`, `man8`).

### Important Symbols / Configuration
- `INSTALL`, `INSTALLDIR`, `INSTALLMAN`: standard install command aliases with fixed modes (`0755` dirs, `0644` man files).
- `MAN_CHECK`: defines strict man-page validation invocation (UTF-8 locale, width 100, Debian/Lintian-like warning settings, local-file mode, utf8 troff device).
- `MAN_REDIRECT`: shell pipeline to suppress normal output, mirror stderr, and count warning/error lines via `wc -l`.
- `SUBDIRS = man3 man7 man8`: explicit traversal targets.
- Targets `all clean install check`: loop over `SUBDIRS` and delegate same target into each via `$(MAKE) -C`.
- `distclean: clean`: no extra state beyond regular clean.
- `.EXPORT_ALL_VARIABLES`: exports all Make variables to recursive makes.

### Dependencies
- Build/runtime tools: `make`, `install`, `man`, `tee`, `wc`, shell redirection behavior compatible with POSIX-ish shells.
- Locale availability: expects `en_US.UTF-8`.
- Subdirectory Makefiles in `man3/`, `man7/`, `man8/` must implement delegated targets.

### Integration Role
Acts as the aggregation layer for documentation lifecycle in iproute2: one command at this level fans out consistently to each man section directory, keeping doc build/check/install behavior uniform.

### Risks / Fragility
- Hardcoded locale (`en_US.UTF-8`) can fail in minimal environments.
- `MAN_REDIRECT` uses `/dev/fd/2`; not portable to all systems/shell setups.
- `.EXPORT_ALL_VARIABLES` may cause unintended variable leakage into sub-makes.
- Delegation fails fast on first subdir error (`|| exit $$?`), which is good for CI signal but prevents full error collection across all subdirs.

### Study Notes
- Check subdir Makefiles to confirm how `MAN_CHECK` and `MAN_REDIRECT` are consumed; they are defined here but not directly used in this file.
- If porting to non-Debian or constrained environments, validate locale and `/dev/fd/*` assumptions first.
- For CI hardening, consider whether aggregated error reporting across all subdirs is preferable to immediate exit.

