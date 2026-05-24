# Research: sources/base-system/lvm2/daemons/Makefile.in

Source group: `group-003778-4bfb386833b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/lvm2/daemons/Makefile.in`

### Purpose
Top-level daemon build orchestrator for LVM2’s `daemons/` subtree. It conditionally selects which daemon subdirectories are built and wires daemon-specific helper targets into the broader build.

### Important Symbols / Configuration
- `@BUILD_CMIRRORD@`, `@BUILD_DMEVENTD@`, `@BUILD_LVMPOLLD@`, `@BUILD_LVMLOCKD@`, `@BUILD_LVMDBUSD@`  
  Autoconf-substituted feature flags controlling whether each daemon subdir is included in `SUBDIRS`.
- `SUBDIRS`  
  Primary make variable listing child directories to recurse into.
- `MAKECMDGOALS == distclean` override  
  Forces `SUBDIRS` to all known daemon dirs so cleanup runs even for daemons not enabled in current config.
- `CFLOW_CMD` gate and `daemons.cflow: dmeventd.cflow`  
  Optional call-graph generation hook, only when dmeventd is enabled and cflow tooling exists.
- `include $(top_builddir)/make.tmpl`  
  Pulls in shared build rules/templates used across the project.
- `device-mapper: dmeventd.device-mapper`  
  Adds dmeventd-specific integration target under the `device-mapper` umbrella when enabled.

### Dependencies
- Build-system inputs from Autoconf (`@...@` substitutions).
- Shared template `make.tmpl`.
- Subdir-local make logic in `cmirrord/`, `dmeventd/`, `lvmpolld/`, `lvmlockd/`, `lvmdbusd/`.
- Optional external tool signaled by `CFLOW_CMD`.

### Integration Role
Acts as the policy layer between configure-time options and recursive daemon builds. It ensures:
- only requested daemons are built,
- distclean remains complete across optional components,
- dmeventd contributes extra project-level targets when present.

### Risks / Gotchas
- Conditional inclusion can hide breakage in disabled daemon dirs until flags change.
- `distclean` hardcoded list must stay in sync with actual daemon dirs; missing entries leave artifacts.
- `daemons.cflow` depends on dmeventd-specific target naming; refactors there can silently break call-graph generation.
- `device-mapper` augmentation exists only with dmeventd enabled, so target behavior differs by configuration.

### Study Notes
- Trace where each `@BUILD_*@` is defined in `configure.ac` to understand feature dependency graph.
- Inspect `make.tmpl` for recursion mechanics and standard target contracts.
- Compare this pattern with sibling top-level `Makefile.in` files to confirm consistency of `distclean` strategy.


