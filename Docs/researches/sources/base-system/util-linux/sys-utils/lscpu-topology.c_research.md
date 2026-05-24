# Research: sources/base-system/util-linux/sys-utils/lscpu-topology.c

Source group: `group-009292-19ccc20d4a52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/sys-utils/ipcutils.h`
- **Purpose:** Shared IPC abstraction header for `ipcs`/`lsipc`-style utilities; normalizes SysV and POSIX IPC data structures and function interfaces.
- **Important symbols/config:** Compatibility macros (`SHM_DEST`, `MSG_STAT`, `SEM_STAT`, `IPC_INFO`), `union semun` fallback, `KEY` macro for glibc layout differences, unit enum for size formatting.
- **Dependencies:** SysV IPC headers (`sys/msg.h`, `sys/sem.h`, `sys/shm.h`), optional POSIX IPC headers (`mqueue.h`, `semaphore.h`), libc identity/group types.
- **Integration role:** Defines common structs (`ipc_limits`, `ipc_stat`, `shm_data`, `sem_data`, `msg_data`, POSIX variants) and retrieval/print/free APIs used by IPC listing commands.
- **Risks:** ABI/field-layout drift across libc/kernel versions; conditional macros can mask platform differences if assumptions become stale.
- **Study notes:** This is the contract layer; implementation files should be checked next for how each getter maps kernel/sysfs/proc data into these structs.

### FILE: `sources/base-system/util-linux/sys-utils/irq-common.c`
- **Purpose:** Core data collection, sorting, filtering, and table rendering backend for IRQ/softIRQ views.
- **Important symbols/config:** Column metadata `infos[]`, softirq description map `softirq_descs[]`, parsing pipeline `get_irqinfo()`, rendering via `libscols`, sort selectors (`cmp_total`, `cmp_delta`, `cmp_interrupts`, `cmp_name`).
- **Dependencies:** `/proc/interrupts` or `/proc/softirqs` fixed-width parsing, `libsmartcols`, cpuset filtering (`CPU_ISSET_S`), util-linux helpers (`xalloc`, `strutils`, `nls`).
- **Integration role:** Called by `irqtop` to build main IRQ table and per-CPU percentage table, including delta computation vs previous snapshot.
- **Risks:** Assumes line format/column width (`tmp += 11`) and stable IRQ ordering between snapshots; mismatch can skew deltas. Potential divide-by-zero paths are partly guarded.
- **Study notes:** Delta logic currently aligns previous/current entries by array index, not key; worth validating behavior if IRQ list reorders dynamically.

### FILE: `sources/base-system/util-linux/sys-utils/irq-common.h`
- **Purpose:** Public interface and data model for IRQ statistics/output routines.
- **Important symbols/config:** Column enum (`COL_IRQ`, `COL_TOTAL`, `COL_DELTA`, `COL_NAME`), runtime structs (`irq_info`, `irq_cpu`, `irq_stat`, `irq_output`), sorting callback type `irq_cmp_t`.
- **Dependencies:** `cpuset.h`, `libscols` types (via function signatures), util-linux base headers.
- **Integration role:** Shared contract between `irqtop.c` and `irq-common.c`.
- **Risks:** `columns` fixed array in `irq_output` can constrain extensibility; callers must keep `ncolumns` and IDs valid.
- **Study notes:** Good place to track schema changes for output/JSON compatibility.

### FILE: `sources/base-system/util-linux/sys-utils/irqtop.1.adoc`
- **Purpose:** User documentation for `irqtop` behavior, options, and interactive keys.
- **Important symbols/config:** Documents `--cpu-stat`, `--cpu-list`, `--sort`, `--softirq`, `--threshold`, batch/JSON semantics, interactive keys (`i/t/d/n/q`).
- **Dependencies:** Includes shared manpage snippets (`help-version`, env smartcols, footer).
- **Integration role:** Specifies user-facing contract that `irqtop.c` and `irq-common.c` implement.
- **Risks:** Default output is explicitly unstable; scripts must use `--output`.
- **Study notes:** Compare with code for subtle mismatches (e.g., dynamic sort changes, CPU table auto behavior).

### FILE: `sources/base-system/util-linux/sys-utils/irqtop.c`
- **Purpose:** Interactive/batch CLI frontend for live interrupt monitoring.
- **Important symbols/config:** `irqtop_ctl` runtime state, epoll/timerfd/signalfd event loop, curses/batch dual rendering, option parsing (`--cpu-stat`, `--iter`, `--delay`, `--json`, `--threshold`).
- **Dependencies:** `irq-common` backend, `libsmartcols`, curses variants, Linux fd-based event APIs, cpuset parsing helpers.
- **Integration role:** Orchestrates periodic snapshot collection, delta display, sorting command input, terminal resize handling.
- **Risks:** On each epoll event, screen updates are triggered; high input/signal activity may cause extra refreshes. Delta assumes stable record order from backend.
- **Study notes:** `--json` implies batch; non-batch uses curses and terminal state save/restore.

### FILE: `sources/base-system/util-linux/sys-utils/ldattach.8.adoc`
- **Purpose:** Manpage for attaching a tty line discipline daemon-style.
- **Important symbols/config:** Documents discipline names/numbers, serial mode flags, intro command/pause, GSM0710 MTU option.
- **Dependencies:** References kernel-supported line disciplines and tty semantics.
- **Integration role:** User-facing spec for `ldattach.c`.
- **Risks:** Line-discipline availability is kernel/version dependent.
- **Study notes:** Includes cautionary usage pattern (detach by killing process).

### FILE: `sources/base-system/util-linux/sys-utils/ldattach.c`
- **Purpose:** Opens serial device, configures tty settings, applies line discipline, then keeps fd alive (daemon by default).
- **Important symbols/config:** Discipline lookup tables, iflag parsing (`-i` set/clear), speed handling with nonstandard `BOTHER`, GSM0710 post-attach config (`GSMIOC_SETCONF`), intro command + pause.
- **Dependencies:** termios/ioctl (`TIOCSETD`), Linux tty/gsmmux headers, util-linux parsing and IO helpers.
- **Integration role:** System admin tool for enabling protocol-specific line disciplines over serial links.
- **Risks:** Installs handler for `SIGKILL` (ineffective), ignores ioctl return in `gsm0710_set_conf`, does raw serial config that can disrupt existing device state.
- **Study notes:** Good candidate for robustness audit around signal handling and ioctl error checks.

### FILE: `sources/base-system/util-linux/sys-utils/losetup.8.adoc`
- **Purpose:** Comprehensive user docs for loop device creation, query, detach, remove, and output formats.
- **Important symbols/config:** Lifecycle section (create/detach/remove), conflict warning for multiple loops per file, `--nooverlap`, `--direct-io`, `--loop-ref`, JSON/list columns.
- **Dependencies:** Kernel loop ioctls and udev behavior assumptions.
- **Integration role:** Defines CLI behavior implemented in `losetup.c`.
- **Risks:** Notes race-prone `--find` and non-atomic setup in parallel use.
- **Study notes:** Lifecycle explanation maps directly to `LOOP_CTL_ADD`, `LOOP_CLR_FD`, `LOOP_CTL_REMOVE`.

### FILE: `sources/base-system/util-linux/sys-utils/losetup.c`
- **Purpose:** Full-featured loop device management CLI.
- **Important symbols/config:** Action enum (`A_CREATE`, `A_DETACH`, `A_REMOVE`, etc.), column schema for `--list`, overlap logic (`loopcxt_find_overlap`), setup retries on busy, output via `libscols`.
- **Dependencies:** util-linux `loopdev` context API, sysfs/path helpers, `libsmartcols`, kernel loop ioctls through library wrappers.
- **Integration role:** Primary orchestrator for loop operations and structured output.
- **Risks:** Retry loop handles contention but setup still non-atomic; some behavior depends on permissions (partial info for non-root). Lost-node warnings indicate state drift between kernel and `/dev`.
- **Study notes:** Option exclusivity matrix is strict; output defaults differ by mode (`--list` vs legacy).

### FILE: `sources/base-system/util-linux/sys-utils/lscpu-arm.c`
- **Purpose:** ARM/AArch64 implementer+part decoding and ARM-specific reporting helpers.
- **Important symbols/config:** Large static ID maps (`hw_implementer`, per-vendor `id_part` tables), `arm_ids_decode`, `arm_rXpY_decode`, ARM list/model print backends.
- **Dependencies:** `lscpu` core structs, optional DMI decode path, `libsmartcols` for ARM listing tables.
- **Integration role:** Enhances generic parsed IDs into human names; powers `--arm-id` and `--arm-model`.
- **Risks:** Static tables can age; unknown/new IDs degrade to `"unknown"`.
- **Study notes:** `is_arm()` also supports dump-mode inference by recognized vendor IDs.

### FILE: `sources/base-system/util-linux/sys-utils/lscpu-cpu.c`
- **Purpose:** Lifecycle and association management for per-CPU objects.
- **Important symbols/config:** `lscpu_new_cpu`, refcounting (`lscpu_ref_cpu`, `lscpu_unref_cpu`), bulk creation from cpuset, type assignment.
- **Dependencies:** `lscpu_cputype` refcount APIs, cpuset macros.
- **Integration role:** Foundational object management used by cpuinfo/sysfs readers.
- **Risks:** Correctness depends on strict refcount discipline across parser/topology code.
- **Study notes:** Initializes IDs to `-1` sentinels, enabling “unknown” handling downstream.

### FILE: `sources/base-system/util-linux/sys-utils/lscpu-cputype.c`
- **Purpose:** CPU type parsing/dedup from `/proc/cpuinfo`, architecture detection helpers, NUMA/vulnerability ingestion.
- **Important symbols/config:** Pattern tables (`type_patterns`, `cpu_patterns`, `cache_patterns`), `cpuinfo_parse_line`, `deduplicate_cputypes`, `lscpu_read_architecture`, `lscpu_read_cpulists`, `lscpu_read_vulnerabilities`, `lscpu_read_numas`.
- **Dependencies:** `/proc` and `/sys` handlers (`ul_path_*`), cpuset utilities, optional `librtas`, string parsing utilities.
- **Integration role:** Main data ingestion pipeline before topology/render phases.
- **Risks:** Parsing relies on many architecture-specific textual keys; unexpected format changes can silently reduce fidelity. Dedup heuristic may merge near-identical types intentionally.
- **Study notes:** Extra cache parsing for s390 comes from cpuinfo lines not represented in sysfs topology.

### FILE: `sources/base-system/util-linux/sys-utils/lscpu-dmi.c`
- **Purpose:** SMBIOS/DMI parser for BIOS CPU metadata and physical socket counting.
- **Important symbols/config:** `parse_dmi_table`, `dmi_string`, `dmi_decode_cputype`, `get_number_of_physical_sockets_from_dmi`.
- **Dependencies:** Raw DMI table bytes from `/sys/firmware/dmi/tables/DMI`, shared `get_mem_chunk()` utility.
- **Integration role:** Supplements `lscpu` CPU type with BIOS vendor/model/family and socket count hints.
- **Risks:** Uses direct byte offsets/casts into SMBIOS structures; malformed tables or alignment assumptions may reduce reliability.
- **Study notes:** Chooses max(current_speed, max_speed) to tolerate buggy firmware values.

### FILE: `sources/base-system/util-linux/sys-utils/lscpu-riscv.c`
- **Purpose:** RISC-V ISA detection and formatting normalization.
- **Important symbols/config:** `is_riscv`, `lscpu_format_isa_riscv` (sorts multi-letter extensions, keeps base ISA first).
- **Dependencies:** String split/vector helpers (`strv`), case-insensitive comparisons.
- **Integration role:** Improves readability/consistency of ISA string in summary output.
- **Risks:** In-place `strcpy/strcat` assumes reformatted string length does not exceed original buffer.
- **Study notes:** Triggered only when ISA base prefix is `rv32/rv64/rv128`.

### FILE: `sources/base-system/util-linux/sys-utils/lscpu-topology.c`
- **Purpose:** Reads CPU topology, cache topology, and per-CPU runtime attributes from sysfs/proc.
- **Important symbols/config:** Topology map dedup (`add_cpuset_to_array`), hotplug online-state gating, cache readers (generic + SPARC fallback), frequency readers, cache aggregation helpers.
- **Dependencies:** sysfs CPU topology files, cpuset ops, util-linux path abstraction.
- **Integration role:** Populates `lscpu_cxt` with core/socket/book/drawer maps, cache instances, IDs, frequency metrics.
- **Risks:** Complex fallback logic across architectures/hypervisors; assumptions on sysfs availability and semantics can break on unusual kernels.
- **Study notes:** s390 has special topology handling via `/proc/sysinfo` and possible nonuniform virtualized structures.

### FILE: `sources/base-system/util-linux/sys-utils/lscpu-virt.c`
- **Purpose:** Hypervisor/virtualization detection across architectures and environments.
- **Important symbols/config:** CPUID-based detection, DMI-based detection, VMware backdoor probe, Xen feature interpretation, PowerPC and container heuristics.
- **Dependencies:** `/proc`, `/sys`, optional x86 inline asm/io, signal handling for VMware probe safety, DMI parser.
- **Integration role:** Produces `lscpu_virt` data consumed by summary output.
- **Risks:** Heuristic-heavy; false positives/negatives possible on constrained or containerized environments. VMware backdoor probe is intentionally guarded but brittle.
- **Study notes:** WSL detection is intentionally early to avoid VMware probe issues on Windows environments.

### FILE: `sources/base-system/util-linux/sys-utils/lscpu.1.adoc`
- **Purpose:** Authoritative user documentation for `lscpu` modes and options.
- **Important symbols/config:** Output modes (`summary`, `--extended`, `--parse`, `--caches`), JSON/raw, ARM ID/model options, environment variables for column defaults.
- **Dependencies:** Shared manpage include fragments and smartcols environment docs.
- **Integration role:** Specifies CLI/API-like behavior scripts depend on.
- **Risks:** Reiterates that default output is changeable; stable automation should specify explicit columns.
- **Study notes:** Notes on cache reporting changes (post-v2.34/v2.37) are important for backward-compat expectations.

### FILE: `sources/base-system/util-linux/sys-utils/lscpu.c`
- **Purpose:** Main CLI entrypoint and output engine for `lscpu`.
- **Important symbols/config:** Mode dispatch enum usage, column descriptors for CPU/cache tables, context lifecycle, summary renderer, parse/readable/cache output backends, option exclusivity and validation.
- **Dependencies:** All `lscpu-*` gather/decode modules, `libsmartcols`, util-linux option/path helpers.
- **Integration role:** Central orchestrator: parse args -> gather system data -> decode arch/virt -> render selected format.
- **Risks:** Many mode-dependent defaults and compatibility branches; regression risk around column selection and output contracts.
- **Study notes:** `hierarchic` default is TTY-sensitive; JSON and parse modes can alter semantics expected by legacy consumers.

### FILE: `sources/base-system/util-linux/sys-utils/lscpu.h`
- **Purpose:** Shared types, constants, and function declarations for all `lscpu` modules.
- **Important symbols/config:** Core structs (`lscpu_cxt`, `lscpu_cpu`, `lscpu_cputype`, `lscpu_cache`, `lscpu_virt`), output mode enums, virtualization enums, debug masks, sysfs/proc path constants.
- **Dependencies:** util-linux foundational headers (`path`, `cpuset`, `debug`, parsing helpers).
- **Integration role:** Defines module boundaries and shared memory ownership model (refcounted CPU/type objects).
- **Risks:** Large central header creates tight coupling; changes ripple broadly.
- **Study notes:** Good single reference for field semantics when reviewing any `lscpu-*` source.

### FILE: `sources/base-system/util-linux/sys-utils/lsipc.1.adoc`
- **Purpose:** User documentation for IPC inventory tool covering SysV and POSIX IPC.
- **Important symbols/config:** Resource selectors (`-m/-q/-s` and POSIX variants), specific resource lookup (`--id`, `--name`), output formatting (`--json`, `--export`, `--raw`, `--time-format`, `--numeric-perms`).
- **Dependencies:** Smartcols environment include, shared help/version includes.
- **Integration role:** Defines expected behavior for IPC listing frontend using `ipcutils` abstractions.
- **Risks:** Default and predefined outputs are documented as unstable for scripting.
- **Study notes:** `--shell` behavior changed historically (auto in 2.37, explicit now), relevant for compatibility checks.

