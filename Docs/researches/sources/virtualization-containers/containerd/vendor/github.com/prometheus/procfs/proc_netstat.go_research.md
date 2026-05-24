# Research: sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/proc_netstat.go

Source group: `group-028969-8c561ed00f5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/proc_netstat.go`
- Purpose: Parses `/proc/<pid>/net/netstat` into `ProcNetstat` (PID + embedded `TcpExt`/`IpExt`) with many optional counters as `*float64`.
- Important symbols/config: `Proc.Netstat()`, `parseProcNetstat`, `TcpExt`, `IpExt`; pointer fields encode “metric absent vs present” across kernel versions.
- Dependencies: `util.ReadFileNoStat`, `bufio.Scanner`, `strconv.ParseFloat`, `ErrFileParse`.
- Integration role: Per-process advanced TCP/IP stack metrics (retransmissions, SYN/FastOpen behavior, ECN counters) for exporters/diagnostics.
- Risks: Parser assumes alternating header/value lines and uses `strings.Split(" ")` (not `Fields`), making it whitespace-sensitive; huge switch map is maintenance-heavy when kernel adds/renames keys; unknown keys are silently ignored.
- Study notes: Pattern is repeated in SNMP parsers; pointer-valued metrics are a deliberate compatibility design.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/proc_ns.go`
- Purpose: Reads `/proc/<pid>/ns/*` symlinks and returns namespace membership (`Namespaces` map).
- Important symbols/config: `Namespace{Type, Inode}`, `Proc.Namespaces()`, `strings.SplitN(target, ":", 2)` for `type:[inode]`.
- Dependencies: `os.Open`, `Readdirnames`, `os.Readlink`, `strconv.ParseUint`.
- Integration role: Used to compare isolation domains (mnt/net/pid/etc.) across processes via inode equality.
- Risks: Hard-fails on any malformed symlink target; inode stored as `uint32` (fine for Linux namespace inode values but still a narrowing step).
- Study notes: Map key is entry filename from `/proc/<pid>/ns`, value includes parsed type string too.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/proc_psi.go`
- Purpose: Parses Pressure Stall Information from `/proc/pressure/<resource>` into `PSIStats`.
- Important symbols/config: `PSILine{Avg10,Avg60,Avg300,Total}`, `PSIStats{Some,Full}`, `FS.PSIStatsForResource(resource)`, `lineFormat`.
- Dependencies: `util.ReadFileNoStat`, `bufio.Scanner`, `fmt.Sscanf`.
- Integration role: Host-level contention telemetry (CPU/memory/IO pressure) for saturation alerting and capacity analysis.
- Risks: `parsePSIStats` does not check `scanner.Err()`; strict `Sscanf` format may break if kernel line shape changes; unknown prefixes are intentionally ignored.
- Study notes: Forward-compatible by design for new line prefixes, but not necessarily for changed token formatting.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/proc_smaps.go`
- Purpose: Produces per-process rolled-up memory stats via `/proc/<pid>/smaps_rollup`, with manual fallback summing `/proc/<pid>/smaps`.
- Important symbols/config: `ProcSMapsRollup` fields in bytes; `Proc.ProcSMapsRollup()`, `procSMapsRollupManual()`, `parseLine`, `addValue`.
- Dependencies: `util.ReadFileNoStat`, `os.IsNotExist`, `bufio.Scanner`, regex `procSMapsHeaderLine`.
- Integration role: Memory attribution without requiring consumers to parse full smaps details.
- Risks: Error text in `parseLine` says `invalid net/dev line` (copy-paste typo); manual parsing ignores unknown keys; scanner default token limit could be hit in pathological lines.
- Study notes: Converts `kB` to bytes immediately; skips `VmFlags` and mapping header lines.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/proc_snmp.go`
- Purpose: Parses `/proc/<pid>/net/snmp` into typed protocol groups (`Ip`, `Icmp`, `IcmpMsg`, `Tcp`, `Udp`, `UdpLite`).
- Important symbols/config: `ProcSnmp`, `Proc.Snmp()`, `parseSnmp`; large protocol/key switch assigning pointer metrics.
- Dependencies: `util.ReadFileNoStat`, `bufio.Scanner`, `strconv.ParseFloat`.
- Integration role: Per-process network protocol counters aligned with classic SNMP-like proc exports.
- Risks: Same alternating-line and whitespace assumptions as `proc_netstat.go`; unknown keys dropped silently; large manual key map is error-prone during upstream changes.
- Study notes: Pointer fields preserve optionality; errors include protocol context on header/value count mismatch.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/proc_snmp6.go`
- Purpose: Parses `/proc/<pid>/net/snmp6` (IPv6 protocol counters) into `ProcSnmp6`.
- Important symbols/config: `Proc.Snmp6()`, `parseSNMP6Stats`; splits metric name by first `"6"` to derive protocol (`Ip6`, `Icmp6`, etc.) and key.
- Dependencies: `util.ReadFileNoStat`, `errors.Is(os.ErrNotExist)`, `bufio.Scanner`, `strconv.ParseFloat`.
- Integration role: IPv6 counterpart to SNMP parser; graceful no-op when IPv6 is disabled.
- Risks: “first `6` index” parsing is format-dependent; unknown keys ignored; scanner error checked only at return.
- Study notes: Missing file is treated as non-fatal and returns zero-value stats with PID.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/proc_stat.go`
- Purpose: Parses `/proc/<pid>/stat` into `ProcStat` and provides derived helpers.
- Important symbols/config: `userHZ=100`, `Proc.Stat()`, `ProcStat.StartTime()`, `CPUTime()`, `ResidentMemory()`.
- Dependencies: `util.ReadFileNoStat`, `bytes.Index/LastIndex` for `comm` in parentheses, `fmt.Fscan`, host `os.Getpagesize()`.
- Integration role: Core per-process identity/scheduling/memory fields used broadly in monitoring.
- Risks: Hardcoded `userHZ` is a known portability tradeoff; parsing is positional and brittle to kernel field layout changes; parse failure if `comm` extraction fails.
- Study notes: Stores `proc FS` in struct so `StartTime()` can combine process start ticks with system boot time from global stat.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/proc_statm.go`
- Purpose: Parses `/proc/<pid>/statm` page-count memory summary into `ProcStatm`.
- Important symbols/config: `Proc.Statm()`, `parseStatm`, converters `SizeBytes()/ResidentBytes()/SHRBytes()/TextBytes()/DataBytes()`.
- Dependencies: `util.ReadFileNoStat`, `strings.Fields`, `strconv.ParseUint`, `os.Getpagesize`.
- Integration role: Lightweight process memory view, cheaper than status/smaps.
- Risks: No explicit field-count validation before indexing `[0..6]`; malformed short input could panic.
- Study notes: Units in struct are pages; helper methods provide byte conversion.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/proc_status.go`
- Purpose: Parses `/proc/<pid>/status` into `ProcStatus` (IDs, memory, context switches, namespace PIDs, allowed CPUs).
- Important symbols/config: `Proc.NewStatus()`, `fillStatus`, `calcCpusAllowedList`, `calcNSPidsList`, `TotalCtxtSwitches`.
- Dependencies: `util.ReadFileNoStat`, `strings.SplitSeq`, `strconv`, `slices.Sort`, `bits.UintSize`.
- Integration role: Human-readable/process-rich metadata source complementing `stat` and `statm`.
- Risks: UID/GID parsing assumes tab separators; CPU range parser ignores parse errors; unknown keys silently ignored (good for compatibility, bad for strictness).
- Study notes: Converts `kB` fields to bytes; captures `NSpid` chain for containerized process mapping.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/proc_sys.go`
- Purpose: Generic sysctl readers under `/proc/sys`, returning string or int slices.
- Important symbols/config: `sysctlToPath`, `FS.SysctlStrings`, `FS.SysctlInts`.
- Dependencies: `util.SysReadFile`, `util.NewValueParser`, `strings.Fields`, `ErrFileParse`.
- Integration role: Shared helper for sysctl-like APIs where caller specifies dotted key.
- Risks: `SysctlInts` expects all fields parse as ints; mixed-type sysctls will fail.
- Study notes: Dotted sysctl names are mapped with `.` -> `/` (e.g., `vm.swappiness`).

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/schedstat.go`
- Purpose: Parses scheduler stats from `/proc/schedstat` and `/proc/<pid>/schedstat`.
- Important symbols/config: `Schedstat`, `SchedstatCPU`, `ProcSchedstat`, regexes `cpuLineRE`, `procLineRE`, `FS.Schedstat()`, `parseProcSchedstat`.
- Dependencies: `os.Open`, `bufio.Scanner`, `regexp`, `strconv`.
- Integration role: Scheduler runtime/wait/timeslice metrics at CPU and process granularity.
- Risks: Regex for CPU line hardcodes exact token count; parse failures on one CPU line are skipped (`continue`) rather than surfaced.
- Study notes: Comments clarify kernel docs unit mismatch history (nanoseconds vs jiffies).

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/slab.go`
- Purpose: Parses `/proc/slabinfo` (v2.1 format) into structured slab cache records.
- Important symbols/config: `Slab`, `SlabInfo`, `parseV21SlabEntry`, `parseSlabInfo21`, `shouldParseSlab`.
- Dependencies: `util.ReadFileNoStat`, `bufio.Scanner`, regex whitespace normalization, `strconv.ParseInt`.
- Integration role: Kernel allocator visibility (object counts/sizes, slab utilization).
- Risks: Strict expectation of 16 columns; only v2.1 supported; first parse error aborts whole result.
- Study notes: Skips version/header lines via regex guards before parsing.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/softirqs.go`
- Purpose: Parses `/proc/softirqs` per-CPU counters into `Softirqs`.
- Important symbols/config: `FS.Softirqs()`, `parseSoftirqs`, fields for HI/TIMER/NET_RX/etc.
- Dependencies: `util.ReadFileNoStat`, `bufio.Scanner`, `strings.Fields`, `strconv.ParseUint`.
- Integration role: Per-CPU deferred-interrupt load breakdown, complementing aggregated softirq totals in `stat.go`.
- Risks: Unknown softirq rows are silently ignored; assumes first line is header and non-empty.
- Study notes: Gives detailed parse errors including softirq type and CPU index.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/stat.go`
- Purpose: Parses system-wide `/proc/stat` into `Stat` with CPU, IRQ, context-switch, process, and softirq data.
- Important symbols/config: `CPUStat`, `SoftIRQStat`, `Stat`, `parseCPUStat`, `parseSoftIRQStat`, `FS.Stat()`, scanner buffer enlarged to 1MB.
- Dependencies: `util.ReadFileNoStat`, `bufio.Scanner`, `fmt.Sscanf`, `strconv`, shared `userHZ`.
- Integration role: Central host telemetry source used by many higher-level metrics.
- Risks: `CPUStat` stored as `float64` (seconds) may lose precision on very large counters; parser ignores unknown lines; format-dependent `Sscanf`.
- Study notes: Distinguishes aggregate `cpu` (`cpuID=-1`) from per-CPU `cpuN`; parses long `intr` lines safely via larger scanner buffer.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/swaps.go`
- Purpose: Parses `/proc/swaps` entries into `[]*Swap`.
- Important symbols/config: `Swap{Filename,Type,Size,Used,Priority}`, `FS.Swaps()`, `parseSwaps`, `parseSwapString`.
- Dependencies: `util.ReadFileNoStat`, `bufio.Scanner`, `strings.Fields`, `strconv.Atoi`.
- Integration role: Host swap device/file inventory and utilization.
- Risks: No unit normalization (kernel reports size/used in KiB); parser requires at least 5 fields.
- Study notes: Header line is skipped explicitly before row parsing.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/thread.go`
- Purpose: Exposes thread-scoped proc traversal via `/proc/<pid>/task/<tid>`.
- Important symbols/config: `AllThreads`, `FS.AllThreads`, `FS.Thread`, `Proc.Thread`; reuses `Proc` parsers by rebasing FS root to task dir.
- Dependencies: `NewFS`, `os.Open/Readdirnames/Stat`, `strconv.ParseInt`, internal `fsi.FS`.
- Integration role: Enables per-thread reads (stat/status/etc.) using existing process parsing code paths.
- Risks: Non-numeric task entries are silently skipped; thread list is snapshot and races with thread lifecycle.
- Study notes: `Proc{PID: tid, fs: FS{...taskPath...}}` is the key reuse mechanism.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/ttar`
- Purpose: Bash utility implementing a plain-text archive format (create/list/extract) for text files/dirs/symlinks.
- Important symbols/config: commands `-c/-t/-x`, optional `-C`, `--recursive-unlink`, delimiter markers (`Path:`, `Lines:`, `Mode:`, `Directory:`, `SymlinkTo:`), null-byte/`EOF` escaping.
- Dependencies: `bash` 3.2 features, `sed`, optional `python` fallback for null-byte handling, `stat`, `readlink`, `wc`, `tail`.
- Integration role: Likely build/test fixture packaging helper where binary tar behavior is undesirable or unavailable.
- Risks: Not for untrusted input (explicitly stated); extraction can delete existing paths; text-oriented format with custom escaping is fragile.
- Study notes: Environment sanitizes `LC_ALL=C`; auto-detects GNU vs BSD `stat` flags for cross-platform mode handling.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/vm.go`
- Purpose: Reads `/proc/sys/vm/*` sysctl VM knobs into a typed `VM` struct.
- Important symbols/config: `FS.VM()`, many `*int64` fields, special handling for `lowmem_reserve_ratio` (slice) and `numa_zonelist_order` (string).
- Dependencies: `os.Stat`, `os.ReadDir`, `util.SysReadFile`, `util.NewValueParser`, `filepath.Join`.
- Integration role: Captures kernel VM tunables for diagnostics/config export.
- Risks: Read errors are skipped per-file (write-only files), so output may be partial; parse error (`vp.Err`) aborts with error.
- Study notes: Uses pointers to represent missing/unreadable settings distinctly from zero values.

### `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/zoneinfo.go`
- Purpose: Parses `/proc/zoneinfo` into per-zone `Zoneinfo` structs with many optional counters.
- Important symbols/config: `FS.Zoneinfo()`, `parseZoneinfo`, `nodeZoneRE`, `Protection []*int64`.
- Dependencies: `os.ReadFile`, `bytes.SplitSeq`, `strings.SplitSeq/Fields`, `util.NewValueParser`, `util.ParsePInt64s`.
- Integration role: Exposes low-level NUMA/zone memory state beyond high-level VM stats.
- Risks: Splitting on `"\nNode"` can produce an initial empty element that still gets appended; malformed `protection:` parsing is ignored if conversion fails.
- Study notes: Skips “per-node stats” lines; most values are pointers for kernel-version tolerance.

