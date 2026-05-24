# Research: sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/proc_status.go

Source group: `group-033905-5bfbb6bda8d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/proc_smaps.go`
- **Purpose:** Parse per-process memory mapping totals from `/proc/<pid>/smaps_rollup`, with fallback manual aggregation from `/proc/<pid>/smaps`.
- **Important symbols/config:** `ProcSMapsRollup` (RSS/PSS/shared/private/swap fields in bytes), `Proc.ProcSMapsRollup()`, `procSMapsRollupManual()`, `parseLine()`, `addValue()`, `procSMapsHeaderLine`.
- **Dependencies:** `internal/util.ReadFileNoStat`, `bufio.Scanner`, `regexp`, `strconv`, `os`.
- **Integration role:** Provides normalized process memory metrics for callers that want byte values regardless of kernel support for `smaps_rollup`.
- **Risks:** `procSMapsRollupManual()` does not check `scan.Err()`; header regex `^[a-f0-9].*$` is broad; parse error message says `"invalid net/dev line"` (copy/paste noise).
- **Study notes:** Values in proc are kB, converted to bytes (`*1024`). `VmFlags` lines are intentionally skipped.

### `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/proc_snmp.go`
- **Purpose:** Parse `/proc/<pid>/net/snmp` (IPv4 stack counters) into typed per-protocol structs.
- **Important symbols/config:** `ProcSnmp` embeds `Ip`, `Icmp`, `IcmpMsg`, `Tcp`, `Udp`, `UdpLite`; all fields are `*float64` to model optional presence. `Proc.Snmp()`, `parseSnmp()`.
- **Dependencies:** `internal/util.ReadFileNoStat`, `bufio.Scanner`, `strconv.ParseFloat`.
- **Integration role:** Supplies per-process network protocol telemetry in a stable struct, tolerating kernel/version field variation.
- **Risks:** Parser consumes two lines per iteration (`scanner.Scan()` inside loop) without explicit odd-line guard; unknown fields are silently ignored.
- **Study notes:** Pointer fields are nil when metric is absent; this avoids conflating “missing” with zero.

### `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/proc_snmp6.go`
- **Purpose:** Parse `/proc/<pid>/net/snmp6` (IPv6 counters), returning empty/no-error when IPv6 is disabled.
- **Important symbols/config:** `ProcSnmp6` with embedded `Ip6`, `Icmp6`, `Udp6`, `UdpLite6`; `Proc.Snmp6()`, `parseSNMP6Stats()`.
- **Dependencies:** `internal/util.ReadFileNoStat`, `os.ErrNotExist`, `strings.Fields`, `strconv.ParseFloat`.
- **Integration role:** Extends process network telemetry coverage to IPv6 with graceful degradation.
- **Risks:** Key split depends on first `"6"` in metric name; malformed names may map incorrectly; unknown keys silently dropped.
- **Study notes:** Unlike SNMP v4 format, snmp6 is one metric per line (`MetricName value`), so parser derives protocol/key from token prefix.

### `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/proc_stat.go`
- **Purpose:** Parse `/proc/<pid>/stat` into detailed process runtime/cpu/memory/scheduling fields.
- **Important symbols/config:** `ProcStat`, `userHZ=100`, `Proc.Stat()`, helpers `VirtualMemory()`, `ResidentMemory()`, `StartTime()`, `CPUTime()`.
- **Dependencies:** `internal/util.ReadFileNoStat`, `fmt.Fscan`, `bytes.Index/LastIndex`, `os.Getpagesize`, `FS.Stat()` (for boot time in `StartTime`).
- **Integration role:** Core per-process metric source used by higher-level process collectors.
- **Risks:** Relies on fixed field ordering and hardcoded `USER_HZ`; any kernel format drift can break parse.
- **Study notes:** Command name (`Comm`) is extracted between last `(` and `)`, then remaining numeric fields are scanned in order.

### `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/proc_statm.go`
- **Purpose:** Parse `/proc/<pid>/statm` memory page counters and provide byte conversion helpers.
- **Important symbols/config:** `ProcStatm`, `Proc.Statm()`, `parseStatm()`, `SizeBytes()/ResidentBytes()/SHRBytes()/TextBytes()/DataBytes()`.
- **Dependencies:** `internal/util.ReadFileNoStat`, `strings.Fields`, `strconv.ParseUint`, `os.Getpagesize`.
- **Integration role:** Lightweight process memory snapshot complementary to richer `/status`/`smaps`.
- **Risks:** No length validation before indexing `statmSlice[0..6]` in `Statm()`; malformed/truncated input can panic.
- **Study notes:** Raw proc values are pages, not bytes; conversion helpers are required for consistent reporting.

### `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/proc_status.go`
- **Purpose:** Parse `/proc/<pid>/status` into human-readable process status fields including memory, IDs, namespaces, CPU affinity.
- **Important symbols/config:** `ProcStatus`, `NewStatus()`, `fillStatus()`, `calcCpusAllowedList()`, `calcNSPidsList()`, `TotalCtxtSwitches()`.
- **Dependencies:** `internal/util.ReadFileNoStat`, `strconv`, `strings`, `sort`, `math/bits`.
- **Integration role:** Rich status source covering fields not present in `/stat` (UID/GID arrays, NSpid, cpuset list, context-switch split).
- **Risks:** Some parse paths ignore conversion errors (`calcCpusAllowedList` uses `_`), potentially masking malformed input.
- **Study notes:** Memory `kB` fields are normalized to bytes; `Uid`/`Gid` expected as tab-separated 4-tuples.

### `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/proc_sys.go`
- **Purpose:** Generic sysctl reader via procfs (`/proc/sys/...`) returning tokenized strings or parsed ints.
- **Important symbols/config:** `sysctlToPath()`, `FS.SysctlStrings()`, `FS.SysctlInts()`.
- **Dependencies:** `internal/util.SysReadFile`, `internal/util.NewValueParser`, `strings.ReplaceAll/Fields`.
- **Integration role:** Reusable low-level accessor used by higher-level kernel tuning/stat readers.
- **Risks:** `SysctlStrings` splits on whitespace, so values with significant spacing are flattened.
- **Study notes:** Dot-notation (`net.ipv4.ip_forward`) maps to path form (`net/ipv4/ip_forward`).

### `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/schedstat.go`
- **Purpose:** Parse scheduler stats from `/proc/schedstat` and `/proc/<pid>/schedstat`.
- **Important symbols/config:** regexes `cpuLineRE`, `procLineRE`; structs `Schedstat`, `SchedstatCPU`, `ProcSchedstat`; methods `FS.Schedstat()`, `parseProcSchedstat()`.
- **Dependencies:** `os.Open`, `bufio.Scanner`, `regexp`, `strconv`.
- **Integration role:** Exposes scheduler running/waiting times and timeslice counts for system and process views.
- **Risks:** In `FS.Schedstat()`, per-line parse errors are silently skipped (`continue`); scanner error not returned.
- **Study notes:** Comment notes kernel docs unit mismatch history; implementation treats times as nanoseconds.

### `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/slab.go`
- **Purpose:** Parse `/proc/slabinfo` (v2.1 format) into slab cache entries.
- **Important symbols/config:** `Slab`, `SlabInfo`, filters `slabVer/slabHeader`, `parseV21SlabEntry()`, `parseSlabInfo21()`, `FS.SlabInfo()`.
- **Dependencies:** `internal/util.ReadFileNoStat`, `bufio.Scanner`, `regexp`, `strconv`, `strings`.
- **Integration role:** Provides kernel allocator cache metrics (object counts/sizes/tunables) for memory diagnostics.
- **Risks:** Strict `len==16` token expectation; format drift or non-2.1 variants fail hard.
- **Study notes:** Parser normalizes whitespace first, then positional-maps fields by index.

### `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/softirqs.go`
- **Purpose:** Parse `/proc/softirqs` into per-CPU counters per softirq class.
- **Important symbols/config:** `Softirqs` struct slices (`Hi`, `Timer`, `NetTx`, etc.), `FS.Softirqs()`, `parseSoftirqs()`.
- **Dependencies:** `internal/util.ReadFileNoStat`, `bufio.Scanner`, `strconv`, `strings`.
- **Integration role:** Complements `stat.go` softirq totals with explicit per-CPU breakdowns.
- **Risks:** Unknown/extra softirq labels are ignored; assumes one consistent row per known label.
- **Study notes:** First line (CPU header) is required and consumed before parsing class rows.

### `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/stat.go`
- **Purpose:** Parse system-wide `/proc/stat` for CPU time, interrupts, process counts, and softirq totals/details.
- **Important symbols/config:** `CPUStat`, `SoftIRQStat`, `Stat`; parsers `parseCPUStat()`, `parseSoftIRQStat()`, `parseStat()`; APIs `FS.Stat()`, deprecated `NewStat()`.
- **Dependencies:** `internal/util.ReadFileNoStat`, `bufio.Scanner` with enlarged buffer, `fmt.Sscanf`, `strconv`, `strings`.
- **Integration role:** Central host-level runtime stats source used across monitoring paths.
- **Risks:** `CPUStat` uses `float64` and divides by `userHZ`, which may introduce precision loss for huge counters.
- **Study notes:** Handles very long `intr` lines by raising scanner max token size to 1 MiB.

### `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/swaps.go`
- **Purpose:** Parse `/proc/swaps` entries (filename/type/size/used/priority).
- **Important symbols/config:** `Swap`, `FS.Swaps()`, `parseSwaps()`, `parseSwapString()`.
- **Dependencies:** `internal/util.ReadFileNoStat`, `bufio.Scanner`, `strings.Fields`, `strconv.Atoi`.
- **Integration role:** Exposes configured swap devices/files for memory pressure analysis.
- **Risks:** `Size/Used/Priority` use `int` (platform-width dependent), while proc values are conceptually non-negative counters.
- **Study notes:** Header row is explicitly skipped; parse enforces at least 5 fields.

### `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/thread.go`
- **Purpose:** Provide thread-level access via `/proc/<pid>/task/<tid>` while reusing existing `Proc` parsers.
- **Important symbols/config:** `AllThreads(pid)`, `FS.AllThreads(pid)`, `FS.Thread(pid,tid)`, `Proc.Thread(tid)`.
- **Dependencies:** `os.Open/Readdirnames/Stat`, `strconv`, internal `fsi.FS`.
- **Integration role:** Bridges process-centric APIs to per-thread contexts without duplicating parsers.
- **Risks:** Non-numeric dir names silently skipped; thread list is race-prone by nature (threads may exit during iteration).
- **Study notes:** Returned `Proc` objects use task directory as filesystem root, so normal `Proc` methods target thread files.

### `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/ttar`
- **Purpose:** Bash utility implementing a plain-text archive format for text files/dirs/symlinks (`create`, `list`, `extract`).
- **Important symbols/config:** command flags `-c/-t/-x/-f/-C/-v`, optional `--recursive-unlink`; functions `create`, `_create`, `extract`, `list`, `test_environment`.
- **Dependencies:** bash 3.2, `sed`, optional `python` fallback for null-byte handling, standard Unix tools (`stat`, `wc`, `tail`, `readlink`).
- **Integration role:** Repo maintenance/tooling helper (fixture/archive portability), not runtime proc parser.
- **Risks:** Explicitly “not designed for untrusted input”; extraction can delete/replace existing paths; complex escaping around `EOF`/`NULLBYTE`.
- **Study notes:** Uses textual delimiters plus mode metadata; adds Python stream filters when sed cannot handle null bytes.

### `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/vm.go`
- **Purpose:** Read `/proc/sys/vm/*` tunables into a typed `VM` struct.
- **Important symbols/config:** `VM` struct with many `*int64` fields, special cases `LowmemReserveRatio []*int64`, `NumaZonelistOrder string`; method `FS.VM()`.
- **Dependencies:** `os.Stat/ReadDir`, `filepath.Join`, `internal/util.SysReadFile`, `internal/util.NewValueParser`.
- **Integration role:** Exposes kernel VM policy settings for diagnostics and exporter metrics.
- **Risks:** Read errors are silently skipped per file (by design for write-only knobs), so missing fields may reflect permissions/state rather than absence.
- **Study notes:** Field population is filename-switch based; parser error (`vp.Err()`) aborts after each recognized file.

### `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/zoneinfo.go`
- **Purpose:** Parse `/proc/zoneinfo` into per-node/per-zone memory allocator statistics.
- **Important symbols/config:** `Zoneinfo` struct (many `*int64` counters + `Protection []*int64`), `nodeZoneRE`, `FS.Zoneinfo()`, `parseZoneinfo()`.
- **Dependencies:** `os.ReadFile`, `bytes.Split`, `regexp`, `strings`, `internal/util.NewValueParser`, `internal/util.ParsePInt64s`.
- **Integration role:** Supplies NUMA/zone-level memory pressure and watermark context not available in simpler memory files.
- **Risks:** Splits by `\nNode`; first empty/prelude block can produce zero-value entry; protection parse errors are ignored (`if err == nil` only).
- **Study notes:** Handles `protection:` tuple by stripping parentheses and parsing comma-separated ints; skips `per-node stats` marker lines.

