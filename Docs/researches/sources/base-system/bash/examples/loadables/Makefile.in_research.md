# Research: sources/base-system/bash/examples/loadables/Makefile.in

## Purpose
Autoconf template for building and installing Bash sample loadable builtins as shared objects.

## Important Symbols/Config
- `ALLPROG` and `OTHERPROG` enumerate supported vs extra sample modules.
- Shared-object toolchain variables (`SHOBJ_CC`, `SHOBJ_LD`, `SHOBJ_*FLAGS`, `SHOBJ_LIBS`) are injected by `configure`/`support/shobj-conf`.
- `INC` collects include paths into source and build trees.
- Special `pushd` generation rule uses `mkbuiltins` from `builtins/pushd.def`.
- Install targets: `install-supported`, `install-dev`, and `Makefile.inc/Makefile.sample` deployment.

## Dependencies
- Bash build tree headers (`include`, `builtins`, generated `config.h`).
- `support/mkinstalldirs`, `mkbuiltins`, and GNU make conventions.

## Integration Role
Primary orchestrator for compiling loadables and packaging development artifacts used by third-party loadable authors.

## Risks
- Platform-dependent shared-object flags can fail silently if `shobj-conf` support is incomplete.
- Manual list maintenance in `ALLPROG`/object deps can drift from actual files.
- `pushd` build path is special-case and easier to break than direct `.c` targets.

## Study Notes
Use this file to understand canonical compiler/link settings for Bash modules and install layout for reusable loadable development assets.
