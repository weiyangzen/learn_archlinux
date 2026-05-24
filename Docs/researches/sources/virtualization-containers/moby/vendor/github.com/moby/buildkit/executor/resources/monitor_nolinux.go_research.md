# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/resources/monitor_nolinux.go

Source group: `group-033561-ea03834cc1ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/resources/cpu.go`
- **Purpose:** Collects per-cgroup CPU usage/throttling stats from `cpu.stat` and optional pressure stall info from `cpu.pressure`.
- **Important symbols/config:** `getCgroupCPUStat`, `parsePressureFile`; key constants like `usage_usec`, `user_usec`, `nr_throttled`; converts microseconds to nanoseconds (`*1000`).
- **Dependencies:** `os`, `bufio`, `strconv`, `strings`, `syscall`, `github.com/pkg/errors`, and resource type structs in `resources/types`.
- **Integration role:** Core CPU sampler path used by monitor sampling loop; `parsePressureFile` is also reused by memory/IO/system samplers.
- **Risks:** `parsePressureFile` assumes every token after prefix is `k=v`; malformed input can panic on `keyValue[1]` (no bounds check). `uint64 -> uint32` for period/throttle counters can truncate very large values.
- **Study notes:** Missing `cpu.stat` returns `nil,nil` (feature absent), while parse errors on individual lines are mostly skipped for resilience.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/resources/io.go`
- **Purpose:** Aggregates cgroup v2 IO counters across devices from `io.stat`, then attaches PSI data from `io.pressure`.
- **Important symbols/config:** `getCgroupIOStat`, `parseKeyValue`; keys `rbytes/wbytes/dbytes/rios/wios/dios`; sums same metric across all lines/devices.
- **Dependencies:** file IO + string parsing, shared `parsePressureFile`, resource types.
- **Integration role:** Provides IO portion of each resource sample in monitor.
- **Risks:** Any parse failure in `io.pressure` propagates as hard error (unlike CPU path which ignores pressure read errors). Unknown key-value tokens are silently ignored.
- **Study notes:** Uses `strings.SplitSeq` iteration style; indicates modern Go toolchain expectations.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/resources/memory.go`
- **Purpose:** Builds cgroup memory snapshot from `memory.stat`, `memory.events`, optional `memory.peak`, `memory.swap.current`, and PSI.
- **Important symbols/config:** `getCgroupMemoryStat`, `parseKeyValueFile`; maps many keys (`anon`, `slab`, `pgfault`, `oom_kill`, etc.) into typed fields.
- **Dependencies:** shared parsers + resource types + `pkg/errors`.
- **Integration role:** Memory segment for per-namespace samples; event counters expose reclaim/OOM behavior.
- **Risks:** `parseKeyValueFile` assumes at least two fields per non-empty line (`fields[1]` without len check), so malformed line can panic. Missing `memory.stat` disables memory stat entirely (`nil,nil`), but missing optional files are tolerated.
- **Study notes:** Events are stored as plain counters (not pointers), while many stat values are pointer-typed to represent missing data.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/resources/monitor.go`
- **Purpose:** High-level cgroup resource monitor lifecycle: record namespace, periodic sampling, close/flush, and optional cgroup v2 root-controller setup.
- **Important symbols/config:** `Monitor`, `cgroupRecord`, `RecordNamespace`, `NewMonitor`, `prepareCgroupControllers`; env gate `BUILDKIT_SETUP_CGROUPV2_ROOT`; mountpoint `/sys/fs/cgroup`.
- **Dependencies:** `procfs` for host CPU baseline/delta; shared cgroup stat readers; `bklog` logging.
- **Integration role:** Orchestrator connecting samplers (`Sampler`) and per-resource readers into `resourcestypes.Samples`; returns `nopRecord` on non-cgroupv2 or closed monitor.
- **Risks:** `prepareCgroupControllers` writes PIDs/controllers in root cgroup tree; operationally sensitive and permission-dependent. Background cleanup (`go` routine deleting records) is async and could complicate race analysis. Pressure/stat read errors during sampling fail that sample.
- **Study notes:** `Start()` captures initial `/proc/stat` and `close()` computes delta sys CPU usage for the recording window.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/resources/monitor_linux.go`
- **Purpose:** Linux-only cgroup v2 detection.
- **Important symbols/config:** `isCgroup2` checks `statfs` type against `unix.CGROUP2_SUPER_MAGIC` at `/sys/fs/cgroup`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Drives monitor capability gating.
- **Risks:** Any `Statfs` error downgrades to `false`, silently disabling cgroup recording.
- **Study notes:** Simple, deterministic feature probe.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/resources/monitor_nolinux.go`
- **Purpose:** Non-Linux fallback for cgroup detection.
- **Important symbols/config:** `isCgroup2() bool { return false }`.
- **Dependencies:** none.
- **Integration role:** Forces `nopRecord` path on unsupported platforms.
- **Risks:** None in-code; functionality intentionally disabled.
- **Study notes:** Keeps build portability with build tags.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/resources/pids.go`
- **Purpose:** Reads current process count for cgroup from `pids.current`.
- **Important symbols/config:** `getCgroupPIDsStat`, `parseSingleValueFile`.
- **Dependencies:** file IO/string parse, `pkg/errors`, resource types.
- **Integration role:** PIDs component in periodic cgroup sample.
- **Risks:** Missing file is tolerated, but malformed numeric content returns hard error.
- **Study notes:** `parseSingleValueFile` is reused by memory peak/swap readers.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/resources/sampler.go`
- **Purpose:** Generic time-series sampler with adaptive downsampling and multi-subscriber support.
- **Important symbols/config:** `Sampler[T]`, `Sub[T]`, `Record`, `run`, `Close(captureLast)`; `minInterval`, `maxSamples`, per-sub `interval` doubles when horizon exceeds `maxSamples`.
- **Dependencies:** `sync`, `time`; generic type bound `WithTimestamp`.
- **Integration role:** Scheduling engine used by cgroup monitor and system sampler.
- **Risks:** Uses `time.NewTimer` repeatedly without draining old timers in-loop pattern; probably fine here but worth scrutinizing under high churn. Sampling callback error sets subscriber error state and causes `Close` to fail.
- **Study notes:** `Close(captureLast=true)` appends one final immediate sample via callback, improving end-of-run completeness.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/resources/sys.go`
- **Purpose:** Public constructor shim for system-wide sampler.
- **Important symbols/config:** `type SysSampler = Sub[*resourcestypes.SysSample]`, `NewSysSampler`.
- **Dependencies:** resource types; platform-specific `newSysSampler`.
- **Integration role:** Stable API surface hiding per-OS implementation.
- **Risks:** None directly.
- **Study notes:** Alias clarifies consumer-facing sampler type.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/resources/sys_linux.go`
- **Purpose:** Linux implementation of host-level system sampling (`/proc/stat`, `/proc/meminfo`, `/proc/pressure/*`).
- **Important symbols/config:** `newSysSampler`, `sampleSys`; 2s min interval, `maxSamples=20`; populates `SysCPUStat`, `ProcStat`, `SysMemoryStat`, and optional pressure fields.
- **Dependencies:** `prometheus/procfs`, `os` (for `/proc/pressure` existence check), shared `parsePressureFile`.
- **Integration role:** Provides host context metrics complementary to per-cgroup stats.
- **Risks:** If `/proc/pressure` exists but one pressure file parse fails, sampling returns error (hard failure). Reads are runtime-dependent on kernel/procfs behavior.
- **Study notes:** Gracefully skips PSI entirely when `/proc/pressure` path is absent.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/resources/sys_nolinux.go`
- **Purpose:** Non-Linux stub for system sampler.
- **Important symbols/config:** `newSysSampler` returns `(nil, nil)`.
- **Dependencies:** resource types only.
- **Integration role:** Keeps interface compiling cross-platform while signaling unsupported behavior.
- **Risks:** Callers must handle `nil` sampler without assuming availability.
- **Study notes:** Complements build-tag strategy used across monitor/sys files.

