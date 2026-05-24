# Research: sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/net_conntrackstat.go

Source group: `group-028968-1666ca96499f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/.gitignore`
- **Purpose:** Keeps extracted fixture trees out of VCS (`/testdata/fixtures/`, `/fixtures`).
- **Key config:** Indicates tests rely on generated/unpacked fixture directories, not committed raw trees.
- **Integration role:** Works with `Makefile` fixture unpack/update targets.
- **Risk/study note:** If fixtures are expected locally but not unpacked, tests can fail with missing files.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/.golangci.yml`
- **Purpose:** Defines lint/format policy for procfs.
- **Key config:** Enables strict linters (`errorlint`, `gocritic`, `revive`, etc.), forbids `fmt.Print*`, sets `goimports` local prefix `github.com/prometheus/procfs`.
- **Dependencies:** `golangci-lint`, `gofmt`, `goimports`.
- **Risk/study note:** `gocritic enable-all` plus selective disables is high-signal but can create churn when linter versions change.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/CODE_OF_CONDUCT.md`
- **Purpose:** Community behavior policy pointer.
- **Key config:** Delegates to CNCF Code of Conduct.
- **Integration role:** Governance/compliance metadata for contributors.
- **Risk/study note:** No repo-local addenda; behavior enforcement depends on upstream Prometheus/CNCF process.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/CONTRIBUTING.md`
- **Purpose:** Contribution workflow, coding/testing guidance, dependency management.
- **Key symbols/config:** `make test`, `golangci-lint`, DCO sign-off, vendoring expectations (`go mod tidy`, `go mod vendor`).
- **Integration role:** Defines expected parse architecture pattern (`fs.X()` + `parseX(io.Reader)`), and `/proc`/`/sys` I/O recommendations (`util.ReadFileNoStat`, `util.SysReadFile`).
- **Risk/study note:** Valuable for understanding idiomatic structure in parser files and why many APIs split read/parse.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/LICENSE`
- **Purpose:** Apache-2.0 license text.
- **Integration role:** Governs reuse/redistribution of vendored code.
- **Risk/study note:** Downstream redistribution must preserve notices/license terms.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/MAINTAINERS.md`
- **Purpose:** Lists active maintainers.
- **Integration role:** Contributor routing and review ownership.
- **Risk/study note:** Useful for escalation context, not runtime behavior.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/Makefile`
- **Purpose:** Project-level targets; includes shared rules from `Makefile.common`.
- **Key config:** Fixture unpack rule `%/.unpacked: %.ttar`, `test` depends on unpacked fixtures + `common-test`.
- **Dependencies:** local `ttar` tool, shared make targets.
- **Risk/study note:** Fixture tooling is required for full tests; missing `ttar` breaks fixture flow.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/Makefile.common`
- **Purpose:** Reusable Prometheus build/lint/test/release automation.
- **Key config:** Toolchain detection, `golangci-lint` install/version, `promu` install/version, `common-*` targets.
- **Dependencies:** Go toolchain, curl, tar, optional Docker/yamllint/gotestsum.
- **Risk/study note:** Extensive CI logic; local behavior differs by OS/arch/CI env vars (`CIRCLE_JOB`, `SKIP_GOLANGCI_LINT`).

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/NOTICE`
- **Purpose:** Attribution notice (Prometheus authors, SoundCloud origin).
- **Integration role:** License/attribution compliance artifact.
- **Risk/study note:** Relevant when redistributing binaries/sources including vendored procfs.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/README.md`
- **Purpose:** High-level library usage and package organization.
- **Key symbols/config:** `procfs.NewFS("/proc")`, subpackages, fixture update flow.
- **Integration role:** Orientation for consumers and maintainers.
- **Risk/study note:** Explicitly warns API can change incompatibly.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/SECURITY.md`
- **Purpose:** Security reporting policy pointer.
- **Integration role:** Directs vulnerability disclosure to Prometheus policy page.
- **Risk/study note:** No repo-local CVE process details; follow upstream instructions.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/arp.go`
- **Purpose:** Parse `/proc/net/arp` into typed ARP entries.
- **Key symbols:** `ARPEntry`, ARP flag constants (`ATFComplete`, etc.), `GatherARPEntries`, `parseARPEntry`, `IsComplete`.
- **Dependencies:** `net`, `strconv`, `os`; `FS.proc.Path`.
- **Risk/study note:** Strict column-count assumptions; malformed rows hard-fail parse.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/buddyinfo.go`
- **Purpose:** Parse `/proc/buddyinfo` allocator fragment stats.
- **Key symbols:** `BuddyInfo{Node,Zone,Sizes}`, `BuddyInfo()`, `parseBuddyInfo`.
- **Dependencies:** `bufio`, `strconv`, `strings`.
- **Risk/study note:** Enforces uniform bucket width across lines; parser errors on kernel format irregularities.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/cmdline.go`
- **Purpose:** Read kernel cmdline from `/proc/cmdline`.
- **Key symbols:** `FS.CmdLine()`.
- **Dependencies:** `internal/util.ReadFileNoStat`, `strings.Fields`.
- **Risk/study note:** Splits by whitespace (not NUL), matching kernel cmdline format.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/cpuinfo.go`
- **Purpose:** Core multi-architecture `/proc/cpuinfo` parsers and `CPUInfo` model.
- **Key symbols:** `CPUInfo` struct, arch-specific parse functions (`parseCPUInfoX86/ARM/S390X/...`), helper regexes.
- **Dependencies:** `internal/util.ReadFileNoStat`, `bufio`, `regexp`, `strconv`.
- **Integration role:** `FS.CPUInfo()` delegates to `parseCPUInfo` symbol bound per arch file.
- **Risk/study note:** Parser is format-sensitive and architecture-specific; kernel output drift can break specific branches.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/cpuinfo_armx.go`
- **Purpose:** Arch binding for ARM/ARM64.
- **Key config:** Build tags `linux && (arm || arm64)`, `var parseCPUInfo = parseCPUInfoARM`.
- **Integration role:** Selects correct parser at compile time.
- **Risk/study note:** Behavior depends entirely on main parser logic in `cpuinfo.go`.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/cpuinfo_loong64.go`
- **Purpose:** Arch binding for loong64 via filename suffix + linux tag.
- **Key symbol:** `parseCPUInfo = parseCPUInfoLoong`.
- **Integration role:** Compile-time parser selection.
- **Risk/study note:** Keep in sync with loong `/proc/cpuinfo` format changes.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/cpuinfo_mipsx.go`
- **Purpose:** MIPS-family parser binding.
- **Key config:** Build tags for `mips/mipsle/mips64/mips64le`.
- **Integration role:** Assigns `parseCPUInfoMips`.
- **Risk/study note:** MIPS format variants may require parser updates.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/cpuinfo_others.go`
- **Purpose:** Fallback binding for unsupported Linux arches.
- **Key symbol:** `parseCPUInfoDummy` returns not implemented.
- **Integration role:** Explicit unsupported-path handling.
- **Risk/study note:** Callers on unlisted arches get runtime error from `CPUInfo()`.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/cpuinfo_ppcx.go`
- **Purpose:** PPC64/PPC64LE parser binding.
- **Key symbol:** `parseCPUInfo = parseCPUInfoPPC`.
- **Risk/study note:** Relies on PPC-specific key names (`processor`, `cpu`, `clock`).

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/cpuinfo_riscvx.go`
- **Purpose:** RISC-V parser binding.
- **Key config:** Build tags include `riscv`/`riscv64`.
- **Integration role:** Uses `parseCPUInfoRISCV`.
- **Risk/study note:** Tracks kernel field names like `hart`, `isa`.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/cpuinfo_s390x.go`
- **Purpose:** s390x parser binding (via file suffix + linux tag).
- **Key symbol:** `parseCPUInfo = parseCPUInfoS390X`.
- **Risk/study note:** Two-pass s390x parsing is fragile to layout changes.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/cpuinfo_x86.go`
- **Purpose:** x86 parser binding.
- **Key config:** Build tags `linux && (386 || amd64)`.
- **Integration role:** Uses `parseCPUInfoX86`.
- **Risk/study note:** x86 parser expects classic `key: value` field format.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/crypto.go`
- **Purpose:** Parse `/proc/crypto` algorithm metadata.
- **Key symbols:** `Crypto` struct with pointer fields for optional numeric values; `parseKV`.
- **Dependencies:** `internal/util.NewValueParser`.
- **Risk/study note:** Parser assumes record starts with `name`; malformed ordering can panic on empty `out` slice.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/doc.go`
- **Purpose:** Package-level GoDoc and minimal usage example.
- **Integration role:** API discoverability for consumers.
- **Risk/study note:** Example focuses process stats path (`Self().Stat()`), useful anchor when exploring package breadth.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/fs.go`
- **Purpose:** Defines `FS` root object and proc mount initialization.
- **Key symbols:** `FS{proc,isReal}`, `NewFS`, `NewDefaultFS`, `DefaultMountPoint`, `SectorSize`.
- **Dependencies:** `internal/fs`, `isRealProc` OS-specific helpers.
- **Integration role:** Entry point all FS-level collectors depend on.
- **Risk/study note:** `isReal` affects fast paths (e.g., fd count optimization) and can differ in containers/chroots.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/fs_statfs_notype.go`
- **Purpose:** Non-linux/freebsd fallback for `isRealProc`.
- **Key config:** Build tag `!freebsd && !linux`, returns `(true,nil)`.
- **Integration role:** Keeps API portable where `Statfs_t.Type` unavailable.
- **Risk/study note:** Assumes mountpoint is “real proc” on these targets.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/fs_statfs_type.go`
- **Purpose:** Linux/FreeBSD implementation of `isRealProc` using `statfs`.
- **Key symbols:** checks `stat.Type == 0x9fa0` (`PROC_SUPER_MAGIC`).
- **Dependencies:** `syscall.Statfs`.
- **Risk/study note:** Magic constant is Linux-specific; portability nuance is handled by build tags.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/fscache.go`
- **Purpose:** Large parser for `/proc/fs/fscache/stats`.
- **Key symbols:** extensive `Fscacheinfo` counters; `setFSCacheFields` helper; token-based line dispatch.
- **Dependencies:** `internal/util.ReadFileNoStat`, `strconv`.
- **Integration role:** Exposes FS-Cache subsystem telemetry for exporters.
- **Risk/study note:** Highly format-coupled; field ordering/token changes in kernel can silently mis-map counters.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/ipvs.go`
- **Purpose:** Parse IPVS aggregate stats and backend status tables.
- **Key symbols:** `IPVSStats`, `IPVSBackendStatus`, `parseIPPort`.
- **Dependencies:** `internal/util.ReadFileNoStat`, `encoding/hex`, `net`, `strconv`.
- **Risk/study note:** Parsing depends on exact `/proc/net/ip_vs*` line formats and hex-encoded endpoint forms.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/kernel_hung.go`
- **Purpose:** Reads `/proc/sys/kernel/hung_task_detect_count`.
- **Key symbols:** `KernelHung{HungTaskDetectCount *uint64}`.
- **Dependencies:** `os.ReadFile`, `strconv`.
- **Risk/study note:** Metric exists only with `CONFIG_DETECT_HUNG_TASK`; callers should handle file absence.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/kernel_random.go`
- **Purpose:** Reads kernel RNG tunables/counters from `/proc/sys/kernel/random/*`.
- **Key symbols:** `KernelRandom` pointer fields; looped file map.
- **Dependencies:** `internal/util.ReadUintFromFile`, `os.IsNotExist`.
- **Integration role:** Optional-field model tolerates kernel/version differences.
- **Risk/study note:** Missing files are skipped; returned struct can be partially populated.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/loadavg.go`
- **Purpose:** Parse `/proc/loadavg` first three load averages.
- **Key symbols:** `LoadAvg{Load1,Load5,Load15}`, `parseLoad`.
- **Dependencies:** `internal/util.ReadFileNoStat`, `strconv`.
- **Risk/study note:** Ignores runnable/task fields; narrow parser by design.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/mdstat.go`
- **Purpose:** Parse Linux software RAID status from `/proc/mdstat`.
- **Key symbols:** `MDStat`, `MDStatComponent`, regex helpers for status/recovery/component flags.
- **Dependencies:** `regexp`, `strconv`, `strings`.
- **Integration role:** Rich RAID state export (activity, sync progress, component flags).
- **Risk/study note:** Complex line-based heuristics; kernel text variance is a common breakage vector.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/meminfo.go`
- **Purpose:** Parse `/proc/meminfo` into raw and byte-normalized fields.
- **Key symbols:** massive `Meminfo` struct plus `*Bytes` mirrors; `parseMemInfo`.
- **Dependencies:** `internal/util.ReadFileNoStat`, `strconv`.
- **Integration role:** Core memory metrics source for monitoring stacks.
- **Risk/study note:** Assumes optional unit is only `kB`; unexpected units hard-fail parse.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/mountinfo.go`
- **Purpose:** Parse `/proc/*/mountinfo` into `MountInfo` entries.
- **Key symbols:** `MountInfo`, option/optional-field parsers, FS/Proc/global getters.
- **Dependencies:** `internal/util.ReadFileNoStat`, `strconv`, `strings`.
- **Integration role:** Used by both `FS` and `Proc` APIs for mount topology.
- **Risk/study note:** Space-splitting logic is strict; malformed or unexpected spacing patterns can break parsing.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/mountstats.go`
- **Purpose:** Parse `/proc/[pid]/mountstats`, especially NFS v3/v4 stats.
- **Key symbols:** `Mount`, `MountStatsNFS`, `NFS*Stats` families, transport/version constants.
- **Dependencies:** `bufio`, `strconv`, `time`.
- **Integration role:** Deep NFS client telemetry (bytes/events/per-op/transport).
- **Risk/study note:** Very sensitive to kernel stat version/protocol field counts; guarded with explicit length checks.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/net_conntrackstat.go`
- **Purpose:** Parse per-CPU conntrack stats from `net/stat/nf_conntrack`.
- **Key symbols:** `ConntrackStatEntry`, `parseConntrackStatEntry`.
- **Dependencies:** `internal/util.ParseHexUint64s`.
- **Integration role:** Netfilter saturation/health metrics source.
- **Risk/study note:** Supports 16/17-field kernel variants; other widths hard-fail.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/net_dev.go`
- **Purpose:** Parse `/proc/net/dev` (and `/proc/<pid>/net/dev`) interface counters.
- **Key symbols:** `NetDevLine`, `NetDev` map, `Total()`.
- **Dependencies:** `bufio`, `strconv`, `sort`.
- **Integration role:** Foundational network I/O counters by interface.
- **Risk/study note:** Parser assumes full 16 data columns; malformed lines can cause index errors.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/net_dev_snmp6.go`
- **Purpose:** Parse per-interface IPv6 SNMP stats from `net/dev_snmp6`.
- **Key symbols:** `NetDevSNMP6` map-of-maps, `parseNetDevSNMP6Stats`.
- **Dependencies:** directory walk + per-file scanner.
- **Integration role:** Complements aggregate SNMP6 with per-interface visibility.
- **Risk/study note:** On IPv6-disabled hosts missing dir handling is nuanced; callers should treat `os.ErrNotExist` explicitly.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/net_ip_socket.go`
- **Purpose:** Shared parser for `/proc/net/{tcp,tcp6,udp,udp6}` lines and summaries.
- **Key symbols:** `netIPSocketLine`, `NetIPSocketSummary`, `parseIP`, `parseNetIPSocketLine`, `readLimit`.
- **Dependencies:** `encoding/hex`, `net`, `io.LimitReader`.
- **Integration role:** Backbone used by both TCP and UDP wrapper files.
- **Risk/study note:** Depends on fixed column positions; UDP-only drops field assumed at index 12.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/net_protocols.go`
- **Purpose:** Parse `/proc/net/protocols` socket protocol table.
- **Key symbols:** `NetProtocolStatLine`, `NetProtocolCapabilities`.
- **Dependencies:** `internal/util.ReadFileNoStat`, `strconv`.
- **Integration role:** Exposes per-protocol socket/memory/capability state.
- **Risk/study note:** Capability parser assumes expected count/order; unexpected extra columns risk out-of-bounds.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/net_route.go`
- **Purpose:** Parse routing table from `/proc/net/route`.
- **Key symbols:** `NetRouteLine`, constants for blackhole mapping and 11-column width.
- **Dependencies:** `internal/util.ReadFileNoStat`, `strconv`.
- **Integration role:** Lightweight route export for IPv4 route metrics.
- **Risk/study note:** Strict 11-column requirement; flags/base assumptions are format-sensitive.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/net_sockstat.go`
- **Purpose:** Parse `/proc/net/sockstat{,6}` protocol socket usage.
- **Key symbols:** `NetSockstat`, `NetSockstatProtocol`, `parseSockstatKVs`.
- **Dependencies:** `internal/util.NewValueParser`.
- **Integration role:** Useful for socket pressure and protocol-level allocations.
- **Risk/study note:** Line splitting uses raw `" "` splitting, so irregular spacing can create parse fragility.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/net_softnet.go`
- **Purpose:** Parse `/proc/net/softnet_stat` per-CPU softirq/backlog counters across kernel versions.
- **Key symbols:** `SoftnetStat`, width-based conditional decoding, `parseHexUint32s`.
- **Dependencies:** `internal/util.ReadFileNoStat`.
- **Integration role:** Network receive-path pressure/drops telemetry.
- **Risk/study note:** Version-adaptive by column count; unknown future widths may need new mapping logic.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/net_tcp.go`
- **Purpose:** TCP wrappers around shared IP-socket parser.
- **Key symbols:** `NetTCP`, `NetTCPSummary`, `NetTCP{,6}()`, deprecated notices.
- **Dependencies:** `newNetIPSocket`, `newNetIPSocketSummary`.
- **Integration role:** Preserves legacy proc-based API while steering users to netlink.
- **Risk/study note:** Deprecated surface may be removed/less maintained over time.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/net_tls_stat.go`
- **Purpose:** Parse TLS offload/session counters from `/proc/net/tls_stat`.
- **Key symbols:** `TLSStat` fields and `NewTLSStat` constructors.
- **Dependencies:** scanner over key-value lines.
- **Integration role:** Exposes kernel TLS software/device path stats.
- **Risk/study note:** Unknown keys are ignored; schema additions require struct updates for visibility.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/net_udp.go`
- **Purpose:** UDP wrappers around shared IP-socket parser.
- **Key symbols:** `NetUDP`, `NetUDPSummary`, IPv4/IPv6 entry points.
- **Dependencies:** `newNetIPSocket`, `newNetIPSocketSummary`.
- **Integration role:** Public API for UDP socket tables and queue/drop summaries.
- **Risk/study note:** Inherits all fixed-format assumptions from `net_ip_socket.go`.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/net_unix.go`
- **Purpose:** Parse `/proc/net/unix` AF_UNIX socket table with typed enums.
- **Key symbols:** `NetUNIXLine`, `NetUNIXType/Flags/State` with `String()` helpers.
- **Dependencies:** `bufio`, `strconv`, field-position parsing.
- **Integration role:** UNIX-domain socket observability including path/inode/state.
- **Risk/study note:** Handles inode optionality; malformed rows fail with wrapped parse errors.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/net_wireless.go`
- **Purpose:** Parse `/proc/net/wireless` per-interface radio quality/discard stats.
- **Key symbols:** `Wireless` struct with quality/discard fields.
- **Dependencies:** `internal/util.ReadFileNoStat`, `strconv`.
- **Integration role:** Wireless interface diagnostics for exporters.
- **Risk/study note:** Expects at least 10 parsed fields after headers; format drift breaks parser.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/net_xfrm.go`
- **Purpose:** Parse `/proc/net/xfrm_stat` IPsec/XFRM error counters.
- **Key symbols:** `XfrmStat`, `NewXfrmStat` constructors.
- **Dependencies:** scanner + `strconv.Atoi`.
- **Integration role:** Security/IPsec datapath health metrics.
- **Risk/study note:** Unknown counters are ignored; parser only maps known field names.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/netstat.go`
- **Purpose:** Parse all files under `/proc/net/stat/*` into per-counter per-CPU arrays.
- **Key symbols:** `NetStat{Stats,Filename}`, `parseNetstat`.
- **Dependencies:** `filepath.Glob`, hex `ParseUint`.
- **Integration role:** Generic collector for multiple kernel net/stat families.
- **Risk/study note:** Assumes each data row aligns with header length/order.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/nfnetlink_queue.go`
- **Purpose:** Parse `/proc/net/netfilter/nfnetlink_queue` queue state.
- **Key symbols:** `NFNetLinkQueue`, `nfNetLinkQueueFormat`, `parseNFNetLinkQueueLine`.
- **Dependencies:** `internal/util.ReadFileNoStat`, `fmt.Sscanf`.
- **Integration role:** Netfilter userspace queue backpressure metrics.
- **Risk/study note:** Strict fixed-width scan format; any kernel field change breaks parsing.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/proc.go`
- **Purpose:** Core `Proc`/`Procs` APIs, errors, and common per-process helpers.
- **Key symbols:** `Proc`, `Procs`, `ErrFileParse/Read/MountPoint`, `Self`, `AllProcs`, fd helpers, `MountInfo/MountStats`, `Schedstat`.
- **Dependencies:** `FS`, `internal/util`, filesystem syscalls.
- **Integration role:** Central process abstraction used by all `proc_*` feature files.
- **Risk/study note:** Some APIs intentionally skip transient errors (e.g., fd target readlink), favoring resilience over completeness.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/proc_cgroup.go`
- **Purpose:** Parse `/proc/<pid>/cgroup` hierarchy placement entries.
- **Key symbols:** `Cgroup{HierarchyID,Controllers,Path}`, `parseCgroupString`.
- **Dependencies:** `internal/util.ReadFileNoStat`, `strings.SplitN`.
- **Integration role:** Per-process cgroup namespace context.
- **Risk/study note:** Correctly models v1/v2 differences via empty controllers for v2.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/proc_cgroups.go`
- **Purpose:** Parse `/proc/cgroups` controller summary.
- **Key symbols:** `CgroupSummary`, `CgroupSummarys()`.
- **Dependencies:** `internal/util.ReadFileNoStat`, `strconv`.
- **Integration role:** System-wide cgroup controller availability/enabled state.
- **Risk/study note:** API name `CgroupSummarys` is grammatically odd but stable public surface.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/proc_environ.go`
- **Purpose:** Parse process environment from `/proc/<pid>/environ`.
- **Key symbols:** `Proc.Environ()`.
- **Dependencies:** `internal/util.ReadFileNoStat`, NUL-splitting.
- **Integration role:** Basic process metadata for diagnostics.
- **Risk/study note:** Returns empty slice for empty file; strips trailing empty entry.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/proc_fdinfo.go`
- **Purpose:** Parse `/proc/<pid>/fdinfo/*` including optional inotify lines.
- **Key symbols:** `ProcFDInfo`, regex set (`rPos`, `rFlags`, `rInotifyParts`), `InotifyInfo`.
- **Dependencies:** `internal/util.ReadFileNoStat`, regexp scanner.
- **Integration role:** Deep per-FD introspection and inotify watch counting.
- **Risk/study note:** Regex-based parsing is robust for known patterns but can miss future kernel fdinfo extensions.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/proc_interrupts.go`
- **Purpose:** Parse `/proc/<pid>/interrupts` into IRQ-keyed map.
- **Key symbols:** `Interrupt`, `Interrupts` map, CPU-column inference from header.
- **Dependencies:** `internal/util.ReadFileNoStat`, `strconv`.
- **Integration role:** Interrupt distribution and device IRQ visibility.
- **Risk/study note:** Assumes first line has one token per CPU; unusual formatting can misalign parse.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/proc_io.go`
- **Purpose:** Parse `/proc/<pid>/io` counters via fixed `fmt.Sscanf` layout.
- **Key symbols:** `ProcIO`, `Proc.IO()`.
- **Dependencies:** `internal/util.ReadFileNoStat`, `fmt.Sscanf`.
- **Integration role:** Per-process read/write syscall and byte accounting.
- **Risk/study note:** Format-string approach is strict; kernel key order changes can break parsing.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/proc_limits.go`
- **Purpose:** Parse `/proc/<pid>/limits` into typed soft-limit fields.
- **Key symbols:** `ProcLimits`, `limitsMatch` regex, `parseUint` (`unlimited` => max uint64).
- **Dependencies:** scanner, regexp, `strconv`.
- **Integration role:** Process resource-limit observability.
- **Risk/study note:** Regex-based capture of label/value is brittle to column/layout wording changes.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/proc_maps.go`
- **Purpose:** Parse `/proc/<pid>/maps` VM mappings.
- **Key symbols:** `ProcMap`, `ProcMapPermissions`, helpers `parseAddresses`, `parseDevice`, `parsePermissions`.
- **Dependencies:** `golang.org/x/sys/unix` (`Mkdev`), scanner parsing.
- **Integration role:** Memory mapping introspection for debugging/metrics.
- **Risk/study note:** Field parsing is strict but aligns with standard maps format; pathname may be empty/space-containing and is handled by join.

