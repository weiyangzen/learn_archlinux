# Research: sources/graphics/xserver/hw/xfree86/exa/examodule.c

Source group: `group-022384-ea41f15faeaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xfree86/exa/examodule.c`

**Purpose**
- Xorg EXA module glue for DDX integration: parses EXA runtime options, wires screen lifecycle hooks, and exposes module version metadata.
- Bridges generic EXA core (`exa_priv.h`/`ExaScreenPriv`) with xf86 screen/driver callbacks.

**Important symbols and configuration**
- `ExaXorgScreenPrivRec`: per-screen private state storing original hooks and copied option table.
- `exaXorgScreenPrivateKeyRec` / `dixRegisterPrivateKey` / `dixSetPrivate`: registers and attaches screen private data.
- `EXAOptions[]` + enum `EXAOpts`: supported options:
  - `MigrationHeuristic` (`greedy|always|smart`)
  - `EXANoComposite`
  - `EXANoUploadToScreen`
  - `EXANoDownloadFromScreen`
  - `EXAOptimizeMigration`
- `exaDDXDriverInit(ScreenPtr)`: main init entry called from `exaDriverInit`; installs hooks and applies options.
- Hook wrappers:
  - `exaXorgEnableDisableFBAccess`: orders EXA FB access toggling before/after saved DDX callback depending on enable/disable path.
  - `exaXorgCloseScreen`: restores original hooks and frees EXA module private allocations.
- Module export/version:
  - `exaVersRec` (`XF86ModuleVersionInfo`)
  - `_X_EXPORT XF86ModuleData exaModuleData`

**Dependencies**
- Xorg server internals: `ScreenPtr`, `ScrnInfoPtr`, devPrivates API, xf86 options API, module ABI/version macros.
- EXA internals: `ExaScreenPriv`, migration strategy symbols (`ExaMigrationGreedy/Always/Smart`), EXA info flags and function pointers.

**Integration role**
- Runs at DDX init to configure EXA behavior per `xorg.conf` options.
- Mutates `pExaScr->info` acceleration callbacks to disable selected paths.
- Ensures EXA state is synchronized with VT/FB access transitions via wrapped `EnableDisableFBAccess`.

**Risks / edge cases**
- Option-driven nulling of callbacks (`CheckComposite`, `PrepareComposite`, `UploadToScreen`, `DownloadFromScreen`) can silently reduce acceleration and change performance/behavior.
- Unknown `MigrationHeuristic` only logs warning; fallback behavior depends on prior defaults.
- Lifetime correctness depends on `CloseScreen` chain always executing; leaks would occur if close hook bypassed.
- Hook ordering in `exaXorgEnableDisableFBAccess` is subtle; regressions here could cause access-state mismatches.

**Study notes**
- Track where `exaDDXDriverInit` is invoked and how `pExaScr->migration` defaults are set before option overrides.
- Compare with EXA core migration code to understand practical impact of `optimize_migration` and heuristic choices.
- Validate expected behavior when `EXA_OFFSCREEN_PIXMAPS`/`EXA_HANDLES_PIXMAPS` flags vary.

---

## `sources/graphics/xserver/hw/xfree86/exa/meson.build`

**Purpose**
- Build/install definition for EXA as an Xorg loadable module plus its man page.

**Important symbols and configuration**
- `shared_module('exa', 'examodule.c', ...)`:
  - includes: `[inc, xorg_inc]`
  - deps: `common_dep`
  - link targets: `[libxserver_exa, xorg_server]`
  - compile args: `xorg_c_args`
  - install location: `module_dir`
- Man page install:
  - configures `man/exa.man` to `exa.4` via `configure_file(...)`
  - installs with `install_man(...)`

**Dependencies**
- Internal build targets: `libxserver_exa`, `xorg_server`.
- Shared build variables: `inc`, `xorg_inc`, `common_dep`, `xorg_c_args`, `module_dir`, `manpage_config`.

**Integration role**
- Produces runtime-loadable EXA module consumed by Xorg video stack.
- Ensures user-facing module documentation (`exa(4)`) is generated and installed with build-time substitutions.

**Risks / edge cases**
- ABI/link breakage if `examodule.c` expects symbols not exported by linked targets.
- Misconfigured `module_dir` or manpage config can install artifacts to unexpected paths.
- Build only includes `examodule.c`; any future source split requires meson update to avoid missing objects.

**Study notes**
- Confirm where `libxserver_exa` is defined to map symbol provenance.
- Check packaging/install layout to see how module discovery path and `exa.4` destination are consumed downstream.

