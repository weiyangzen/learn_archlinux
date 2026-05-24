# Research: sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/net/net_aix_nocgo.go

Source group: `group-035475-ca3dc2de7afe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/net/net.go`
- Purpose: cross-platform core API/types for network stats and connection metadata; provides non-context wrappers that call `*WithContext`.
- Important symbols/configuration: `IOCountersStat`, `ConnectionStat`, `ProtoCountersStat`, `InterfaceStat`, `FilterStat`, `ConntrackStat`; `ConntrackStatList` with `Summary()` aggregation; global `invoke common.Invoker`.
- Dependencies: Go stdlib (`context`, `net`, `encoding/json`) and `internal/common`.
- Integration role: shared contract layer used by all OS-specific files (`net_*.go`); only concrete implementation here is `InterfacesWithContext`.
- Risks/limitations: `String()` methods ignore JSON marshal errors; `InterfacesWithContext` ignores `ifi.Addrs()` errors per interface; `ConntrackStat` fields are `uint32` and can overflow on large accumulations; `Pids()` note indicates duplicated process logic due import-cycle constraints.
- Study notes: this file is the stable public surface; OS files mainly fill in `*WithContext` methods behind build tags.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/net/net_aix.go`
- Purpose: AIX implementation for protocol counters and connection parsing via `netstat`; most PID-scoped/conntrack/filter features are stubs.
- Important symbols/configuration: `parseNetstatS`, `normaliseNetstatDesc`, protocol-key mappers (`aixTCPKey`, `aixUDPKey`, `aixIPKey`, `aixIPv6Key`), `parseNetstatA`, `hasCorrectInetProto`.
- Dependencies: external commands through `invoke.CommandWithContext` (`netstat`); stdlib regex/strconv/syscall/string parsing.
- Integration role: provides AIX behavior for `ProtoCountersWithContext` and `ConnectionsWithContext`; delegates most max/pid/uid variants to unimplemented backend.
- Risks/limitations: parser is format-sensitive (tab indentation, dotted host-port style like `0.0.0.0.22`); unknown lines are silently dropped; PID/FD and UID attribution are unsupported (`0`/empty).
- Study notes: key mapping normalizes AIX-specific text into Linux-like SNMP keys, enabling cross-platform `ProtoCountersStat` compatibility.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/net/net_aix_cgo.go`
- Purpose: AIX+cgo fast path for interface I/O counters using perfstat APIs.
- Important symbols/configuration: `IOCountersWithContext` using `perfstat.NetIfaceStat()`.
- Dependencies: `github.com/power-devops/perfstat`.
- Integration role: selected by build tag `aix && cgo`, replacing command-parsing fallback.
- Risks/limitations: requires cgo/perfstat availability; only interface counters implemented here.
- Study notes: cleaner and less brittle than parsing `netstat` output.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/net/net_aix_nocgo.go`
- Purpose: AIX `!cgo` fallback for interface counters via `netstat -idn` plus `entstat`.
- Important symbols/configuration: `parseNetstatI`, `parseEntstat`, `IOCountersWithContext`; dedup by interface name.
- Dependencies: command execution (`netstat`, `entstat`), `internal/common` helpers.
- Integration role: fills I/O counters when perfstat/cgo is unavailable.
- Risks/limitations: highly dependent on command output column layouts; byte counters rely on `entstat` two-column `Bytes:` line; special-cases `lo0` failures only; one parse error aborts whole call.
- Study notes: packet/error/drop stats come from `netstat`; bytes are backfilled per interface via separate command.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/net/net_darwin.go`
- Purpose: Darwin interface I/O counters from `netstat`, including handling for truncated interface names.
- Important symbols/configuration: `parseNetstatLine`, `parseNetstatOutput`, `netstatLinkRegexp`, `mapInterfaceNameUsage`, truncated-name recovery via `ifconfig -l` + `netstat -I<iface>`.
- Dependencies: `netstat`/`ifconfig` commands via invoker and `exec.LookPath`.
- Integration role: macOS-specific `IOCountersWithContext`; most other network features in this file are `ErrNotImplemented`.
- Risks/limitations: parser assumes specific column counts and `<Link#N>` pattern; truncated-name recovery is multi-step and command-heavy; output ordering may vary.
- Study notes: this is a workaround-heavy implementation for Darwin `netstat` quirks, not a direct kernel API path.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/net/net_fallback.go`
- Purpose: default stub for unsupported OS targets.
- Important symbols/configuration: all `*WithContext` functions return `common.ErrNotImplementedError` (often with empty slices).
- Dependencies: only `internal/common`.
- Integration role: compile-time safety net via negative build tag.
- Risks/limitations: callers must handle unimplemented behavior consistently.
- Study notes: useful as a baseline for platform coverage audits.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/net/net_freebsd.go`
- Purpose: FreeBSD interface I/O counters via `netstat -ibdnW`.
- Important symbols/configuration: `IOCountersWithContext` parser with optional Address-column offset (`base`), interface dedup by name.
- Dependencies: command execution via invoker, string/strconv parsing.
- Integration role: fills only IOCounters/IOCountersByFile; proto/filter/conntrack/PIDs are unimplemented here.
- Risks/limitations: parser is column-layout dependent; drops duplicate rows and malformed rows; order is command-output dependent.
- Study notes: FreeBSD connection enumeration for `freebsd || darwin` is implemented separately in `net_unix.go`.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/net/net_linux.go`
- Purpose: full Linux implementation for interface counters, protocol counters, netfilter counters, conntrack stats, and socket/process connection mapping.
- Important symbols/configuration: `netConnectionKindMap`; proc paths (`/proc/net/dev`, `/proc/net/snmp`, `/proc/net/stat/nf_conntrack`, `/proc/*/fd`, `/proc/*/status`); parsing helpers (`decodeAddress`, `parseIPv6HexString`, `processInet`, `processUnix`); dedup via `connectionDedupKey`.
- Dependencies: heavy use of `internal/common`, `/proc` filesystem, stdlib `os`, `syscall`, hex parsing.
- Integration role: primary rich backend; most complete platform coverage in this package.
- Risks/limitations: races/permissions in `/proc` traversal; `maxConn` caps FD reads and can truncate results; inet inode mapping uses first pid/fd when multiple owners share inode; unknown TCP state codes map to empty string; UID lookup errors are ignored.
- Study notes: conntrack file values are hex and converted via fixed index constants; summary/per-CPU behavior is handled through `ConntrackStatList`.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/net/net_netbsd.go`
- Purpose: NetBSD interface counters and basic inet connection listing from `netstat`.
- Important symbols/configuration: dual-pass `parseNetstat` modes (`-inb` bytes, `-ind` packet/error/drop), `parseNetstatLine`, `parseNetstatAddr`.
- Dependencies: `netstat` binary, regex-based host/port split, invoker.
- Integration role: provides IOCounters + non-PID inet connections; unix and PID/max variants mostly unimplemented.
- Risks/limitations: output-format coupling; interface dedup by name may hide multi-address rows; unsupported unix socket mode returns `ErrNotImplementedError`.
- Study notes: merges multiple netstat views into one `IOCountersStat` map keyed by interface name.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/net/net_openbsd.go`
- Purpose: OpenBSD interface counters from three `netstat` views and basic inet connection parsing.
- Important symbols/configuration: `ParseNetstat` modes (`inb`, `ind`, `ine`), `ConnectionsWithContext` argument mapping, dotted-address parser (`portMatch`).
- Dependencies: `netstat` command and string/regex/strconv parsing.
- Integration role: OpenBSD backend for IOCounters and non-PID inet connections.
- Risks/limitations: strong column-layout assumptions; unix and PID/max paths are unimplemented; parser offset logic appears fragile around optional Address field handling.
- Study notes: combines bytes, drops/packets, and errors from separate command invocations into one per-interface struct.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/net/net_solaris.go`
- Purpose: Solaris/illumos interface counters via `kstat`.
- Important symbols/configuration: `kstatSplit` regex, OS-dependent `kstat` filter (`phys` vs `mac` class), per-metric maps merged into `IOCountersStat`.
- Dependencies: `kstat` command output parsing, runtime OS check.
- Integration role: Solaris-specific IOCounters backend; most other networking APIs stubbed.
- Risks/limitations: command-output/schema dependence; interface key is `name+instance` string; missing/partial metrics could silently produce zero fields.
- Study notes: includes illumos-specific filter adjustment, indicating divergence in kstat namespace.

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/net/net_unix.go`
- Purpose: shared `freebsd || darwin` connection enumeration via `lsof`.
- Important symbols/configuration: `ConnectionsPidWithContext` kind-to-lsof-args mapping; `parseNetLine`; `constMap` for family/type decoding; `parseNetAddr`.
- Dependencies: `common.CallLsofWithContext`, lsof output format, stdlib net/split-host-port.
- Integration role: supplements `net_darwin.go` and `net_freebsd.go` with connection listing support.
- Risks/limitations: highly dependent on `lsof` text format; several max/pidmax variants unimplemented; parse failures are skipped per line, potentially hiding records.
- Study notes: special-case conversion when lsof line lacks explicit socket type (8-field unix form).

### `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/net/net_windows.go`
- Purpose: Windows backend using IP Helper APIs for interface counters and TCP/UDP connection tables (IPv4/IPv6).
- Important symbols/configuration: lazy DLL procs (`GetExtendedTcpTable`, `GetExtendedUdpTable`, `GetIfEntry2`), `mib*` structs, `getTCPConnections`/`getUDPConnections` buffer-growth loops, `tcpStatuses` mapping.
- Dependencies: `golang.org/x/sys/windows`, `syscall`, `unsafe`, IPHLPAPI ABI.
- Integration role: provides rich non-procfs implementation for Windows IOCounters and inet connections.
- Risks/limitations: unsafe pointer math and struct layout sensitivity; per-kind errors in `getProcInet` are skipped (`continue`) which can mask failures; `maxConn`/without-uids and conntrack/filter/proto are mostly stubbed.
- Study notes: dual IOCounters path supports modern `GetIfEntry2` (64-bit counters) with WinXP fallback (`GetIfEntry`, 32-bit fields).

