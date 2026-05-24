# Research: sources/base-system/util-linux/sys-utils/lsmem.1.adoc

Source group: `group-009293-0dbe0d91b257`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/sys-utils/lsipc.c`
- **Purpose:** Implements `lsipc`, a libsmartcols-based inspector for System V and POSIX IPC objects (msg queues, shared memory, semaphores) plus global usage/limit summaries.
- **Important symbols/config:** `lsipc_control` (output/time/format flags), large column ID enum + `coldescs[]`, `LOWER/UPPER` column validity bounds, output modes (`OUT_*`), and per-resource handlers (`do_msg*`, `do_shm*`, `do_sem*`, `do_posix_*`).
- **Dependencies:** `ipcutils.h` data providers (`ipc_*_get_info`, limits, POSIX IPC helpers), `procfs.h` (`pid_get_cmdline`), `strutils/timeutils/xalloc`, `libsmartcols` for all rendering.
- **Integration role:** CLI front-end over shared IPC utility layer; builds tables and output policies while `ipcutils` performs kernel/proc/sysfs collection.
- **Risks:** Multiple subtle correctness issues worth review: `COL_CGID` in `do_shm()` prints `cuid` (likely typo), `COL_PERMS` in `do_msg()`/`do_posix_msg()` misses `scols_line_refer_data()` when numeric perms are requested, and some warning text appears copy-pasted/mismatched (e.g., POSIX sem “message queue … not found”).
- **Study notes:** Read `main()` option flow first (defaults, exclusivity, dynamic column composition), then one `do_*` path end-to-end, then compare System V vs POSIX handlers to spot drift.

## `sources/base-system/util-linux/sys-utils/lsirq.1.adoc`
- **Purpose:** Man page for `lsirq`, documenting interrupt/softirq reporting and script-stable usage guidance.
- **Important symbols/config:** Key options are `--output`, `--sort`, `--threshold`, `--cpu-list`, `--softirq`, plus JSON/pairs modes.
- **Dependencies:** Includes shared man snippets (`help-version`, `env-smartcols`), aligned with smartcols output framework.
- **Integration role:** User contract for `lsirq.c`; explicitly warns default columns may change and recommends explicit `--output`.
- **Risks:** Script users ignoring `--output`/`--sort` can get unstable parsing across releases.
- **Study notes:** Cross-check option semantics against `lsirq.c` and `irq-common.*` (especially CPU filter and threshold parsing).

## `sources/base-system/util-linux/sys-utils/lsirq.c`
- **Purpose:** CLI for displaying `/proc/interrupts` or `/proc/softirqs` via common IRQ parsing/rendering helpers.
- **Important symbols/config:** `struct irq_output out`, `print_irq_data()`, option exclusivity (`-J` vs `-P`), default columns (`IRQ`, `TOTAL`, `NAME`), threshold and CPU-list parsing.
- **Dependencies:** `irq-common.h` (`get_scols_table`, column mapping/sort helpers), `pathnames.h` for proc paths, `libsmartcols`.
- **Integration role:** Thin command wrapper; most data modeling lives in `irq-common.c`.
- **Risks:** CPU-list behavior depends on runtime CPU count discovery (`get_max_number_of_cpus()`), and malformed lists hard-fail; callers should handle nonzero exits.
- **Study notes:** Primary logic is argument normalization; deep behavior is in `irq-common`, so study there for column semantics/perf.

## `sources/base-system/util-linux/sys-utils/lsmem.1.adoc`
- **Purpose:** Man page for `lsmem`, describing memory block/range reporting, split policies, and summary behavior.
- **Important symbols/config:** Split controls (`--split`, `--all`, `none`), output controls (`--output`, `--output-all`, JSON/raw/pairs), summary mode (`--summary=never|always|only`), and `LSMEM_COLUMNS`.
- **Dependencies:** References `chmem(8)` and smartcols environment include.
- **Integration role:** Defines how users should interpret merged ranges vs per-block output and architecture-dependent column availability.
- **Risks:** Documentation already warns split policies can make some columns semantically lossy/inaccurate for merged ranges.
- **Study notes:** Keep the “range merging vs split keys” model in mind before reading code; it explains most branching in `lsmem.c`.

## `sources/base-system/util-linux/sys-utils/lsmem.c`
- **Purpose:** Implements `lsmem` by scanning sysfs memory blocks, optionally firmware memconfig, then merging contiguous blocks by configurable attributes.
- **Important symbols/config:** `struct lsmem`, `struct memory_block`, split policy flags (`split_by_*`), column map (`coldescs`), data readers (`read_basic_info`, `read_info`, `memory_block_read_attrs`), and table renderer (`add_scols_line`).
- **Dependencies:** sysfs paths (`/sys/devices/system/memory`, optional `/sys/firmware/memory`), `path_cxt` helpers, `libsmartcols`, util-linux string/path helpers.
- **Integration role:** System memory topology/status reporter; complements tools like `chmem` with visibility and policy-aware aggregation.
- **Risks:** Cleanup is uneven on early-return paths (notably `--summary=only`), and memconfig directory allocations appear not fully freed in `free_info()`; likely low-impact for short-lived CLI but relevant for hygiene/tests.
- **Study notes:** Understand merge criteria in `is_mergeable()` first; nearly all output differences are driven by split-policy toggles and feature detection (`have_nodes`, `have_zones`, `have_memconfig`).

## `sources/base-system/util-linux/sys-utils/lsns.8.adoc`
- **Purpose:** Man page for `lsns`, covering namespace listing, filtering, tree modes, and persistent namespace behavior.
- **Important symbols/config:** `--tree[=process|parent|owner]`, `--type`, `--filter` (experimental scols expression), `--persistent`, `--output`/`--output-all`, `--nowrap` for NSFS multiline cells.
- **Dependencies:** Smartcols environment include and references to `scols-filter(5)`, `namespaces(7)`, etc.
- **Integration role:** Declares behavior around procfs visibility limits and namespace discovery constraints.
- **Risks:** Unprivileged/in-namespace execution may yield incomplete data; docs explicitly flag this.
- **Study notes:** The `--tree` relation modes map directly to relation wiring in `lsns.c` (`owner` vs `parent` vs per-process trees).

## `sources/base-system/util-linux/sys-utils/lsns.c`
- **Purpose:** Full namespace inventory engine: reads `/proc` processes, maps namespace inodes/types, resolves relations, optionally includes persistent namespaces from `nsfs` mounts, then renders/filter via smartcols.
- **Important symbols/config:** Core structs (`lsns`, `lsns_namespace`, `lsns_process`), column model (`infos[]`), namespace discovery (`read_processes`, `read_namespaces`), optional NS ioctl API (`USE_NS_GET_API`), netns ID logic via netlink, and filter integration (`scols_filter`).
- **Dependencies:** `procfs`, `namespace`, `idcache`, `libmount` (`/proc/self/mountinfo`), `libsmartcols`, optional kernel headers for netns/nsfs ioctls and pidfd helpers.
- **Integration role:** Cross-cuts process, mount, and namespace subsystems; this is the primary util-linux namespace introspection CLI.
- **Risks:** Behavior is highly feature-gated by kernel support/permissions; some paths intentionally degrade (e.g., unsupported ioctls, inaccessible proc entries). Tree modes `parent/owner` are unavailable without NS_GET API.
- **Study notes:** Trace in this order: process scan -> assigned namespaces -> optional persistent/ghost namespace enrichment -> table/tree rendering; this clarifies why outputs vary by kernel/capabilities.

## `sources/base-system/util-linux/sys-utils/meson.build`
- **Purpose:** Build manifest wiring `sys-utils` programs, their source sets, and manpage docs.
- **Important symbols/config:** `*_sources` and `*_manadocs` lists; relevant entries include `lsipc_sources` (`lsipc.c + ipcutils.*`), `lsirq_sources` (`lsirq.c + irq-common.*`), `lsmem_sources`, `lsns_sources`.
- **Dependencies:** Meson feature flags (`LINUX`, specific `conf.get(...)` checks), shared source fragments (`monotonic_c`, `swapprober_c`, etc.), systemd conditional install snippets.
- **Integration role:** Defines compilation/link inclusion boundaries and doc packaging for these tools.
- **Risks:** Source-list coupling means helper files (`ipcutils`, `irq-common`) are shared; changes there can impact multiple binaries.
- **Study notes:** Use this file to confirm ownership boundaries before refactors and to identify where shared helper code fans out.

## `sources/base-system/util-linux/sys-utils/mount.8.adoc`
- **Purpose:** Comprehensive `mount(8)` reference: command forms, policy semantics, generic and FS-specific options, helper behavior, environment, and exit codes.
- **Important symbols/config:** High-impact modern knobs include `--options-mode`, `--options-source*`, idmapped mounts (`X-mount.idmap`, `--map-users/groups`), recursive VFS flags (`ro=recursive` etc.), `--exclusive/--onlyonce`, and new-kernel-API notes.
- **Dependencies:** Documentation references kernel APIs (`mount(2)`, `mount_setattr(2)`), libmount/libblkid behavior, external helpers (`/sbin/mount.<type>`), and many FS-specific manuals.
- **Integration role:** Canonical behavioral spec for util-linux `mount` and its interaction with kernel/libmount/fstab/helper ecosystem.
- **Risks:** Very broad option surface with legacy compatibility; script correctness depends on precise option semantics and version-aware behavior.
- **Study notes:** For implementation-aligned reading, focus on: option source/merge precedence, bind/remount semantics, VFS-vs-FS flag layering, and helper passthrough rules.

