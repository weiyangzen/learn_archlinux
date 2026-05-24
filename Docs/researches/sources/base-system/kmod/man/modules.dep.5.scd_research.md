# Research: sources/base-system/kmod/man/modules.dep.5.scd

Source group: `group-003482-5cd95ba47d8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/kmod/man/depmod.8.scd`
- Purpose: Documents `depmod`, which scans module trees and generates dependency/index artifacts (`modules.dep(.bin)`, `modules.symbols(.bin)`, `modules.devname`).
- Important symbols/configuration: Path placeholders `@MODULE_DIRECTORY@`, options controlling input/output roots (`-b`, `-m`, `-o`), and validation options (`-e` with `-F System.map` or `-E Module.symvers`, mutually exclusive).
- Dependencies: Kernel module files under `<moduledir>/<version>`, optional `depmod.d(5)` config, kernel symbol metadata (`System.map`/`Module.symvers`), and `uname -r` default version resolution.
- Integration role: Upstream metadata producer consumed by `modprobe`/libkmod and device-node workflows (`modules.devname` for boot-time node population tools).
- Risks: Wrong staging/root flags produce unusable indexes; stale metadata breaks autoload/dependency resolution; dangerous assumptions around unresolved symbols if `-e` checks are skipped.
- Study notes: Distinguish input root vs output root semantics (`-b` vs `-o`), and note relative-path behavior is explicitly defined.

### `sources/base-system/kmod/man/depmod.d.5.scd`
- Purpose: Defines `depmod` configuration file locations, precedence, and commands for module search/priority behavior.
- Important symbols/configuration: Commands `search`, `override`, `external`, `exclude`; special keywords `built-in` and `external`; wildcard/regex kernel version matching.
- Dependencies: Loaded by `depmod`; depends on directory precedence and lexicographic ordering rules across config roots.
- Integration role: Policy layer controlling which module copy wins when duplicates exist (kernel-provided vs external/updated modules).
- Risks: Misordered configs or broad wildcards can silently change selected module versions; filename shadowing across directories can mask intended settings.
- Study notes: Precedence is two-dimensional: directory priority first for same filename, lexicographic merge order across all loaded files.

### `sources/base-system/kmod/man/insmod.8.scd`
- Purpose: Documents minimal direct module insertion tool.
- Important symbols/configuration: Force flags (`-f`, `--force-vermagic`, `--force-modversion`), logging/verbosity (`-s`, `-v`).
- Dependencies: Relies on kernel-side module loader/linking; troubleshooting depends on `dmesg`.
- Integration role: Low-level primitive; `modprobe` is preferred for dependency-aware loading.
- Risks: Force options can bypass compatibility checks and cause corruption/crashes/data loss.
- Study notes: Error reporting is intentionally coarse in userspace; kernel logs are the real diagnostic source.

### `sources/base-system/kmod/man/kmod.8.scd`
- Purpose: Describes `kmod` as the multi-call frontend binary behind tools like `lsmod`, `insmod`, `modprobe`.
- Important symbols/configuration: Global options (`-V`, `-h`) and built-in commands (`help`, `list`, `static-nodes`).
- Dependencies: Shared binary dispatch model and kernel module state.
- Integration role: Umbrella entrypoint; often invoked indirectly via symlinked command names.
- Risks: Users may assume full parity with standalone tool CLIs when using `kmod` directly.
- Study notes: `static-nodes` ties to module-provided static device node metadata.

### `sources/base-system/kmod/man/lsmod.8.scd`
- Purpose: Documents `lsmod` as a formatter for loaded-module state.
- Important symbols/configuration: Reads `/proc/modules`; supports `-s`, `-v`, `-V`, `-h`.
- Dependencies: Procfs kernel interface.
- Integration role: Read-only observability tool in module lifecycle workflows.
- Risks: Output reflects runtime snapshot only; limited diagnostic depth compared with other tools/logs.
- Study notes: Utility is intentionally “trivial”; mostly presentation logic over `/proc/modules`.

### `sources/base-system/kmod/man/meson.build`
- Purpose: Build/install script generating man pages from `.scd` sources using `scdoc`.
- Important symbols/configuration: `_man_pages` list drives targets; placeholder substitution for `@SYSCONFDIR@`, `@DISTCONFDIR@`, `@MODULE_DIRECTORY@`; `_man_aliases` emits `.so` redirect pages.
- Dependencies: Meson, `scdoc`, `build_scdoc` helper, `trailer.scd`, install `mandir`.
- Integration role: Central documentation build pipeline ensuring environment-specific paths are rendered into installed man pages.
- Risks: Wrong configured dirs produce inaccurate docs; missing `scdoc`/helper breaks man generation; alias targets must track real page names.
- Study notes: Each page is built with `trailer.scd` appended via `input` list, so shared authors/bugs text is centralized.

### `sources/base-system/kmod/man/modinfo.8.scd`
- Purpose: Documents module metadata inspection tool.
- Important symbols/configuration: `-F/--field`, `-0` null-separated output for scripts, `-k` target kernel, `-b` base root, legacy shorthand flags (`-a/-d/-l/-p/-n`).
- Dependencies: Module files in `@MODULE_DIRECTORY@/<version>` and same search model used by `modprobe`.
- Integration role: Stable interface for querying module attributes without parsing internal dependency databases.
- Risks: Script parsing can break if using human-oriented default format instead of `-F`/`-0`.
- Study notes: Supports cross-architecture module formats and offline kernel trees (`-k` + optional `-b`).

### `sources/base-system/kmod/man/modprobe.8.scd`
- Purpose: Primary dependency-aware module add/remove tool.
- Important symbols/configuration: Uses `modules.dep.bin`; config directory override `-C`; dependency/alias introspection flags (`--show-depends`, `-R`, `--show-exports`, `--show-modversions`); behavioral flags (`-r`, `--remove-holders`, `--first-time`, `-n`, `-b`).
- Dependencies: `depmod`-generated metadata, `modprobe.d(5)` rules, kernel module loader, environment variable `MODPROBE_OPTIONS`.
- Integration role: Orchestrator for normal module lifecycle operations, including policy (blacklist/install/remove/softdeps) and dependency closure.
- Risks: Force flags bypass safeguards; path-based loads can mismatch dependency DB; compatibility aliases marked for removal after kmod 36 may break old scripts.
- Study notes: Key semantic detail is `_`/`-` normalization in module names and propagation of some options through nested `modprobe` calls via `MODPROBE_OPTIONS`.

### `sources/base-system/kmod/man/modprobe.d.5.scd`
- Purpose: Defines `modprobe` policy/config syntax and precedence.
- Important symbols/configuration: Commands `alias`, `blacklist`, `install`, `remove`, `options`, `softdep`, `weakdep`; line continuation with trailing `\`; multi-directory precedence rules.
- Dependencies: Consumed by `modprobe`; interacts with module internal aliases and CLI/module parameter flow (`$CMDLINE_OPTS`).
- Integration role: Declarative policy layer for aliasing, dependency shaping, and behavior override at module load/unload time.
- Risks: `install`/`remove` hooks can hide side effects and complicate initramfs dependency discovery; future deprecation warning path is explicitly noted; precedence mistakes can be subtle.
- Study notes: `softdep` takes precedence over same-name `install`/`remove`; `weakdep` is about filesystem presence/possible runtime request, not eager userspace loading.

### `sources/base-system/kmod/man/modules.dep.5.scd`
- Purpose: Describes `modules.dep` and `modules.dep.bin` artifacts.
- Important symbols/configuration: Binary `modules.dep.bin` is authoritative for tools; text `modules.dep` is human-readable only.
- Dependencies: Generated by `depmod`; consumed by `modprobe` and libkmod.
- Integration role: Core dependency index contract between metadata generation and runtime module resolution.
- Risks: Third-party parsing/editing is discouraged because format may change; tooling should use stable interfaces (`modinfo`) instead.
- Study notes: Clear warning that these files are internal data artifacts, not public API.

### `sources/base-system/kmod/man/rmmod.8.scd`
- Purpose: Documents direct module removal tool.
- Important symbols/configuration: `-f` requires kernel built with `CONFIG_MODULE_FORCE_UNLOAD`; `-s`, `-v`, `-V`, `-h`.
- Dependencies: Kernel unload support and module refcount/safety state.
- Integration role: Low-level remover; `modprobe -r` is preferred when dependency cleanup is needed.
- Risks: Force removal can unload in-use/unsafe modules; list-processing behavior is non-atomic (missing module aborts early, later removal failures log and continue).
- Study notes: Behavioral nuance around list handling is explicit and important for scripting/error expectations.

### `sources/base-system/kmod/man/trailer.scd`
- Purpose: Shared trailer text for man pages (authors + bug reporting).
- Important symbols/configuration: Maintainer/contact references and GitHub issue tracker URL.
- Dependencies: Included by man build pipeline (`meson.build` target inputs).
- Integration role: Centralized reusable doc footer ensuring consistent attribution/support guidance across pages.
- Risks: Contact/process info can go stale if not maintained centrally.
- Study notes: Mentions `git-shortlog`/`git-blame` as authoritative ways to map contributors for specific parts.

