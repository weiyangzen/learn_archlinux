# Research: sources/base-system/lvm2/libdaemon/Makefile.in

Source group: `group-003836-a7f5ec3df670`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/lvm2/libdaemon/Makefile.in`

### Purpose
Build-orchestration fragment for the `libdaemon` subtree in LVM2. It selects which subdirectories (`client`, optionally `server`) participate in recursive builds and sets an ordering constraint (`server` depends on `client`).

### Important symbols / configuration
- `srcdir`, `top_srcdir`, `top_builddir`: Autoconf-substituted path variables (`@...@`) used by templated make logic.
- `.PHONY: client server`: Declares these as phony targets.
- `SUBDIRS += client`: Always includes client-side daemon library code.
- `ifeq (@BUILD_LVMPOLLD@,yes) ...`: Conditionally adds `server` and defines `server: client`.
- `ifeq ($(MAKECMDGOALS),distclean) SUBDIRS = client server`: Forces both subdirs during `distclean`, regardless of feature toggles.
- `include $(top_builddir)/make.tmpl`: Pulls shared recursive build rules/patterns from top-level build templates.

### Dependencies
- Relies on Autoconf substitution for `@BUILD_LVMPOLLD@` and path vars.
- Relies on `make.tmpl` for actual rule implementations over `SUBDIRS`.
- Assumes `client/` and `server/` subdirectories exist and are make-compatible.

### Integration role
Acts as a feature gate and recursion controller between global configure-time options and subcomponent builds in `libdaemon`. It ensures:
- baseline `client` build always happens,
- `server` is only built when lvmpolld support is enabled,
- cleanup remains complete (`distclean` always visits both).

### Risks / caveats
- If `@BUILD_LVMPOLLD@` is not substituted correctly, conditional logic may silently misbehave.
- `server: client` only enforces target order when `server` is active; cross-dir dependencies beyond this are delegated to included templates.
- `distclean` forcing both dirs can fail if one directory is missing in partial/source-pruned trees.

### Study notes
- To understand real execution flow, inspect `$(top_builddir)/make.tmpl` (how `SUBDIRS` is traversed).
- Cross-check where `BUILD_LVMPOLLD` is defined in configure scripts to map feature toggling from configure flags to build graph behavior.


