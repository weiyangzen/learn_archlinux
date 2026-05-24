# Research: sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/net_conntrackstat.go

Source group: `group-033904-8b0c89e46b72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/.gitignore`
- **Purpose & integration:** Keeps extracted fixture directories out of VCS in vendored `procfs`; supports reproducible tests without committing expanded test data.
- **Key symbols/config & dependencies:** Ignores `/testdata/fixtures/` and `/fixtures`; no code dependencies.
- **Risks & study notes:** If fixture regeneration workflows change paths, stale ignore rules can leak large test artifacts.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/.golangci.yml`
- **Purpose & integration:** Defines lint/format policy for upstream `procfs`; affects contributor quality gates more than runtime.
- **Key symbols/config & dependencies:** Enables `forbidigo`, `godot`, `misspell`, `revive`, `testifylint`; formatter config for `gofmt`/`goimports`; local prefix `github.com/prometheus/procfs`.
- **Risks & study notes:** Vendored copy may drift from upstream CI expectations; lint exclusions can hide issues in examples/legacy areas.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/CODE_OF_CONDUCT.md`
- **Purpose & integration:** Points contributors to CNCF conduct policy.
- **Key symbols/config & dependencies:** Single link to CNCF CoC; no runtime dependency.
- **Risks & study notes:** Governance-only file; low technical risk.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/CONTRIBUTING.md`
- **Purpose & integration:** Contributor workflow for PRs, lint/tests, vendoring, and API style in `procfs`.
- **Key symbols/config & dependencies:** `make test`, `golangci-lint`, DCO signoff, Go modules/vendor update flow, parsing/read separation guideline.
- **Risks & study notes:** Critical for understanding coding conventions (especially `/proc` I/O guidance with `util.ReadFileNoStat`).

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/LICENSE`
- **Purpose & integration:** Apache-2.0 license text governing vendored code use/redistribution.
- **Key symbols/config & dependencies:** Standard Apache grant, patent terms, NOTICE requirements.
- **Risks & study notes:** Compliance-sensitive for redistribution and modifications.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/MAINTAINERS.md`
- **Purpose & integration:** Lists primary upstream maintainers.
- **Key symbols/config & dependencies:** Names/emails/GitHub handles; no code dependency.
- **Risks & study notes:** Useful for escalation path, not runtime.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/Makefile`
- **Purpose & integration:** Project-local build/test entrypoints plus fixture packing/unpacking via `ttar`.
- **Key symbols/config & dependencies:** Includes `Makefile.common`; targets `fixtures`, `update_fixtures`, `test`; external `ttar` binary.
- **Risks & study notes:** Fixture target coupling is important for parser tests; missing `ttar` breaks test prep.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/Makefile.common`
- **Purpose & integration:** Shared Prometheus build/lint/test/docker automation.
- **Key symbols/config & dependencies:** `common-test`, `common-lint`, `promu`, `golangci-lint` bootstrap, `precheck` template, optional `gotestsum`.
- **Risks & study notes:** Heavy CI assumptions; vendored consumers usually don’t invoke these targets directly.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/NOTICE`
- **Purpose & integration:** Attribution/NOTICE text required by Apache licensing.
- **Key symbols/config & dependencies:** Product description + copyright attribution.
- **Risks & study notes:** Legal/compliance relevance only.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/README.md`
- **Purpose & integration:** High-level usage and package organization for `/proc` and `/sys` readers.
- **Key symbols/config & dependencies:** `NewFS("/proc")`, package-level `FS`, fixture update process.
- **Risks & study notes:** API marked as potentially unstable; good orientation before diving into parsers.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/SECURITY.md`
- **Purpose & integration:** Security reporting pointer to Prometheus policy.
- **Key symbols/config & dependencies:** External policy link.
- **Risks & study notes:** Process document; no runtime behavior.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/arp.go`
- **Purpose & integration:** Parses `/proc/net/arp` into `ARPEntry` records via `FS.GatherARPEntries`.
- **Key symbols/config & dependencies:** `ARPEntry`, ARP flag constants (`ATFComplete`...), `parseARPEntries`, `parseARPEntry`; deps `net`, `strconv`, `os`.
- **Risks & study notes:** Strict column-count checks can fail on format variations; error text wraps zero-value `err` in one branch.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/buddyinfo.go`
- **Purpose & integration:** Reads `/proc/buddyinfo` fragmentation buckets per NUMA node/zone.
- **Key symbols/config & dependencies:** `BuddyInfo{Node,Zone,Sizes}`, `FS.BuddyInfo`, `parseBuddyInfo`; deps `bufio`, `strconv`.
- **Risks & study notes:** Enforces consistent bucket count across lines; parse error message has typo (`Invalid valid`).

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/cmdline.go`
- **Purpose & integration:** Reads kernel command line from `/proc/cmdline`.
- **Key symbols/config & dependencies:** `FS.CmdLine()` returning `[]string`; uses `util.ReadFileNoStat` + `strings.Fields`.
- **Risks & study notes:** Straightforward; tokenization loses exact spacing/quoting semantics.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/cpuinfo.go`
- **Purpose & integration:** Core multi-architecture `/proc/cpuinfo` parsers; selected by arch-specific files.
- **Key symbols/config & dependencies:** `CPUInfo` struct; parse functions (`parseCPUInfoX86/ARM/S390X/...`), helpers `firstNonEmptyLine`, regexes.
- **Risks & study notes:** Format assumptions are brittle; ARM parser can panic if `Features` line missing; excellent place to study architecture-specific proc format divergence.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/cpuinfo_armx.go`
- **Purpose & integration:** Build-selected binding `parseCPUInfo = parseCPUInfoARM` for `arm/arm64`.
- **Key symbols/config & dependencies:** Build tags + variable alias.
- **Risks & study notes:** Relies on shared parser behavior from `cpuinfo.go`.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/cpuinfo_loong64.go`
- **Purpose & integration:** Binds `parseCPUInfo` to Loong parser on `loong64` (via filename suffix).
- **Key symbols/config & dependencies:** Alias to `parseCPUInfoLoong`.
- **Risks & study notes:** Depends on filename arch constraint; tag text is broad `linux` but suffix controls inclusion.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/cpuinfo_mipsx.go`
- **Purpose & integration:** Binds parser for MIPS variants.
- **Key symbols/config & dependencies:** Build tags for mips family; alias to `parseCPUInfoMips`.
- **Risks & study notes:** Same parser strictness risks as main file.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/cpuinfo_others.go`
- **Purpose & integration:** Fallback parser selection for unsupported Linux architectures.
- **Key symbols/config & dependencies:** Alias to `parseCPUInfoDummy` returning `not implemented`.
- **Risks & study notes:** Explicitly non-functional on unmatched arches.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/cpuinfo_ppcx.go`
- **Purpose & integration:** Binds parser for `ppc64/ppc64le`.
- **Key symbols/config & dependencies:** Alias to `parseCPUInfoPPC`.
- **Risks & study notes:** Parser only fills subset of fields for PPC format.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/cpuinfo_riscvx.go`
- **Purpose & integration:** Binds parser for `riscv/riscv64`.
- **Key symbols/config & dependencies:** Alias to `parseCPUInfoRISCV`.
- **Risks & study notes:** Field mapping is minimal (`hart`, `isa`).

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/cpuinfo_s390x.go`
- **Purpose & integration:** Binds parser for `s390x`.
- **Key symbols/config & dependencies:** Alias to `parseCPUInfoS390X`.
- **Risks & study notes:** Two-pass parsing; sensitive to expected section ordering.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/cpuinfo_x86.go`
- **Purpose & integration:** Binds parser for `386/amd64`.
- **Key symbols/config & dependencies:** Alias to `parseCPUInfoX86`.
- **Risks & study notes:** Most complete field coverage among arch parsers.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/crypto.go`
- **Purpose & integration:** Parses `/proc/crypto` algorithm stats/config into `Crypto` slices.
- **Key symbols/config & dependencies:** `Crypto` struct with pointer numerics, `parseCrypto`, `parseKV`; uses `util.ValueParser`.
- **Risks & study notes:** Assumes first non-empty block starts with `name`; malformed input can index empty output slice.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/doc.go`
- **Purpose & integration:** Package-level documentation and usage example.
- **Key symbols/config & dependencies:** Demonstrates `Self()`, `Stat()` calls.
- **Risks & study notes:** Canonical quick-start context for API users.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/fs.go`
- **Purpose & integration:** Defines `FS` root object and constructors for proc mount access.
- **Key symbols/config & dependencies:** `FS{proc,isReal}`, `NewFS`, `NewDefaultFS`, `SectorSize`; depends on `internal/fs` and `isRealProc`.
- **Risks & study notes:** `isReal` influences fast-path behavior later (e.g., fd count).

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/fs_statfs_notype.go`
- **Purpose & integration:** Non-linux/freebsd fallback `isRealProc` always true.
- **Key symbols/config & dependencies:** Stub implementation.
- **Risks & study notes:** Could misclassify non-proc mounts on unsupported platforms.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/fs_statfs_type.go`
- **Purpose & integration:** Real procfs detection via `statfs` magic (`0x9fa0`) on Linux/FreeBSD.
- **Key symbols/config & dependencies:** `syscall.Statfs`, `Statfs_t.Type`.
- **Risks & study notes:** Kernel/filesystem magic mismatch would disable some optimizations.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/fscache.go`
- **Purpose & integration:** Large parser for `/proc/fs/fscache/stats`.
- **Key symbols/config & dependencies:** Massive `Fscacheinfo` struct, `parseFscacheinfo`, helper `setFSCacheFields`.
- **Risks & study notes:** Highly positional parsing; fragile against kernel format drift; split-on-`=` without strong guards.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/ipvs.go`
- **Purpose & integration:** Parses IPVS global stats and backend status from `/proc/net/ip_vs*`.
- **Key symbols/config & dependencies:** `IPVSStats`, `IPVSBackendStatus`, `parseIPVSStats`, `parseIPVSBackendStatus`, `parseIPPort`.
- **Risks & study notes:** Relies on fixed line/field counts and address encoding assumptions; good reference for mixed hex/decimal proc parsing.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/kernel_random.go`
- **Purpose & integration:** Reads `/proc/sys/kernel/random/*` tunable values.
- **Key symbols/config & dependencies:** `KernelRandom` with pointer fields; `util.ReadUintFromFile`; ignores missing files.
- **Risks & study notes:** Handles kernel-version optionality well; note typo `EntropyAvaliable`.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/loadavg.go`
- **Purpose & integration:** Parses `/proc/loadavg` first 3 load averages.
- **Key symbols/config & dependencies:** `LoadAvg{Load1,Load5,Load15}`, `parseLoad`; uses `util.ReadFileNoStat`.
- **Risks & study notes:** Simple parser; error message references zero-value float instead of raw token.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/mdstat.go`
- **Purpose & integration:** Parses Linux MD RAID status from `/proc/mdstat`.
- **Key symbols/config & dependencies:** `MDStat`, regex helpers for status/recovery lines, `evalStatusLine`, `evalRecoveryLine`.
- **Risks & study notes:** Many regex/string assumptions; typoed error texts; valuable for complex multi-line device-state parsing patterns.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/meminfo.go`
- **Purpose & integration:** Full `/proc/meminfo` parser with raw and byte-normalized fields.
- **Key symbols/config & dependencies:** Very large `Meminfo` struct, unit handling (`kB`), `parseMemInfo`.
- **Risks & study notes:** Strict field format expectations; likely bug: `Zswapped` writes to `ZswapBytes` not `ZswappedBytes`.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/mountinfo.go`
- **Purpose & integration:** Parses `/proc/*/mountinfo` into typed mount entries.
- **Key symbols/config & dependencies:** `MountInfo`, `parseMountInfoString`, option parsers, `GetMounts`, `GetProcMounts`.
- **Risks & study notes:** Space-splitting can mis-handle escaped whitespace in mount paths; optional-field parsing intentionally permissive.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/mountstats.go`
- **Purpose & integration:** Deep parser for `/proc/[pid]/mountstats`, especially NFS stats v1.0/1.1.
- **Key symbols/config & dependencies:** `Mount`, `MountStatsNFS`, `NFS*Stats` structs, transport/version parsing logic.
- **Risks & study notes:** Complex stateful scanning with strict lengths; kernel/protocol extensions can break expectations.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/net_conntrackstat.go`
- **Purpose & integration:** Parses per-CPU conntrack stats from `/proc/net/stat/nf_conntrack`.
- **Key symbols/config & dependencies:** `ConntrackStatEntry`, `parseConntrackStatEntry`, `util.ParseHexUint64s`.
- **Risks & study notes:** Accepts 16/17 fields for kernel compatibility; skips header without validating first scan success.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/net_dev.go`
- **Purpose & integration:** Parses `/proc/net/dev` for interface counters and aggregates totals.
- **Key symbols/config & dependencies:** `NetDevLine`, `NetDev` map, `Total()` aggregator.
- **Risks & study notes:** Assumes 16 numeric columns after colon; malformed lines can panic via out-of-range field access.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/net_dev_snmp6.go`
- **Purpose & integration:** Reads per-interface IPv6 SNMP stats from `net/dev_snmp6`.
- **Key symbols/config & dependencies:** `NetDevSNMP6` nested map, directory scan + per-file parser.
- **Risks & study notes:** On missing dir returns `os.ErrNotExist` despite comment suggesting silent success; callers must handle this.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/net_ip_socket.go`
- **Purpose & integration:** Shared parser for `/proc/net/{tcp,udp}{,6}` rows and summaries.
- **Key symbols/config & dependencies:** `netIPSocketLine`, `NetIPSocketSummary`, `parseIP`, `parseNetIPSocketLine`, 4GiB read cap.
- **Risks & study notes:** UDP drop field uses fixed index `fields[12]` with minimal guarding; strong format dependence.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/net_protocols.go`
- **Purpose & integration:** Parses `/proc/net/protocols` protocol memory/capability metadata.
- **Key symbols/config & dependencies:** `NetProtocolStatLine`, `NetProtocolCapabilities`, bool parsing of `y/n`.
- **Risks & study notes:** Assumes capability count stays within known set; added kernel columns could cause indexing issues.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/net_route.go`
- **Purpose & integration:** Parses IPv4 route table from `/proc/net/route`.
- **Key symbols/config & dependencies:** `NetRouteLine`, blackhole interface normalization, fixed `11` columns.
- **Risks & study notes:** `Flags` parsed base-10 though kernel output is commonly hex, so values may be misinterpreted.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/net_sockstat.go`
- **Purpose & integration:** Parses `/proc/net/sockstat{,6}` protocol socket usage snapshots.
- **Key symbols/config & dependencies:** `NetSockstat`, `NetSockstatProtocol`, key/value parser with optional fields.
- **Risks & study notes:** Uses `strings.Split(..., " ")` instead of `Fields`, making it sensitive to repeated spaces.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/net_softnet.go`
- **Purpose & integration:** Parses per-CPU softnet backlog/drop counters from `/proc/net/softnet_stat`.
- **Key symbols/config & dependencies:** `SoftnetStat`, version-aware column interpretation via width checks.
- **Risks & study notes:** Good backward-compatibility approach; still depends on minimum 9 columns and hex parsing.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/net_tcp.go`
- **Purpose & integration:** TCP wrappers around shared IP socket parser for IPv4/IPv6 plus summaries.
- **Key symbols/config & dependencies:** `NetTCP`, `NetTCPSummary`, `NetTCP()/NetTCP6()`, deprecated guidance to netlink.
- **Risks & study notes:** Inherits all parsing risk from `net_ip_socket.go`; deprecation indicates strategic migration path.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/net_tls_stat.go`
- **Purpose & integration:** Parses kernel TLS statistics from `/proc/net/tls_stat`.
- **Key symbols/config & dependencies:** `TLSStat` counters, `FS.NewTLSStat()`, top-level `NewTLSStat()`.
- **Risks & study notes:** Exact 2-field expectation per line; unknown future keys are ignored unless format changes.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/net_udp.go`
- **Purpose & integration:** UDP wrappers around shared IP socket parser for IPv4/IPv6 plus summaries.
- **Key symbols/config & dependencies:** `NetUDP`, `NetUDPSummary`, `NetUDP()/NetUDP6()`.
- **Risks & study notes:** Inherits drop/field-index fragility from shared parser.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/net_unix.go`
- **Purpose & integration:** Parses `/proc/net/unix` socket table and enum-like values.
- **Key symbols/config & dependencies:** `NetUNIXLine`, typed enums (`NetUNIXType/Flags/State`), `String()` helpers.
- **Risks & study notes:** Handles inode optionality across kernel docs/reality mismatch; path tokenization still space-sensitive.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/net_wireless.go`
- **Purpose & integration:** Parses `/proc/net/wireless` interface quality/discard counters.
- **Key symbols/config & dependencies:** `Wireless` struct, fixed field interpretation with suffix trimming.
- **Risks & study notes:** Requires at least 10 stats tokens; robust explicit errors aid debugging format drift.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/net_xfrm.go`
- **Purpose & integration:** Parses IPSec/XFRM error counters from `/proc/net/xfrm_stat`.
- **Key symbols/config & dependencies:** `XfrmStat`, `FS.NewXfrmStat()`, name-based switch assignment.
- **Risks & study notes:** Unknown keys are silently ignored; okay for forward compatibility but may hide new counters.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/netstat.go`
- **Purpose & integration:** Reads all `/proc/net/stat/*` files into per-counter per-CPU arrays.
- **Key symbols/config & dependencies:** `NetStat{Stats,Filename}`, file globbing + hex parsing.
- **Risks & study notes:** Assumes header/value column alignment; no explicit mismatch check before index use.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/proc.go`
- **Purpose & integration:** Core process API (`Proc`, `Procs`) and common process/file helpers.
- **Key symbols/config & dependencies:** `Self`, `NewProc`, `AllProcs`, fd helpers, mount helpers, shared errors (`ErrFileParse`, etc.).
- **Risks & study notes:** Central integration hub across package; fast-path fd count depends on `fs.isReal`; several methods intentionally best-effort around disappearing proc entries.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/proc_cgroup.go`
- **Purpose & integration:** Parses `/proc/<pid>/cgroup` process placement in cgroup hierarchies.
- **Key symbols/config & dependencies:** `Cgroup{HierarchyID,Controllers,Path}`, `parseCgroupString`, `Proc.Cgroups()`.
- **Risks & study notes:** Clean v1/v2 modeling; strict `splitN(...,3)` protects colon-containing paths.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/proc_cgroups.go`
- **Purpose & integration:** Parses `/proc/cgroups` controller summary.
- **Key symbols/config & dependencies:** `CgroupSummary`, parser skipping comment lines, `FS.CgroupSummarys()`.
- **Risks & study notes:** Method/type naming (`Summarys`) is awkward but stable API surface.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/proc_environ.go`
- **Purpose & integration:** Reads `/proc/<pid>/environ` into `KEY=VALUE` strings.
- **Key symbols/config & dependencies:** `Proc.Environ()`, NUL-split handling.
- **Risks & study notes:** Returns empty slice on missing trailing data gracefully; caller handles secret exposure concerns.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/proc_fdinfo.go`
- **Purpose & integration:** Parses `/proc/<pid>/fdinfo/<fd>` including optional inotify metadata.
- **Key symbols/config & dependencies:** `ProcFDInfo`, regex extractors (`rPos`, `rFlags`, ...), `InotifyInfo`.
- **Risks & study notes:** Regex-based parsing is readable but brittle if kernel formatting changes.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/proc_interrupts.go`
- **Purpose & integration:** Parses `/proc/<pid>/interrupts` into IRQ-keyed map.
- **Key symbols/config & dependencies:** `Interrupt`, `Interrupts`, CPU-column count inferred from header width.
- **Risks & study notes:** Mixes numeric and named interrupt parsing; device text join is best-effort.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/proc_io.go`
- **Purpose & integration:** Parses `/proc/<pid>/io` via formatted scan.
- **Key symbols/config & dependencies:** `ProcIO` fields, fixed `fmt.Sscanf` template.
- **Risks & study notes:** Template-order coupling is strict; field additions/reordering in kernel output would break parsing.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/proc_limits.go`
- **Purpose & integration:** Parses soft resource limits from `/proc/<pid>/limits`.
- **Key symbols/config & dependencies:** `ProcLimits`, regex extraction, `parseUint` with `unlimited` mapped to max `uint64`.
- **Risks & study notes:** Regex may be fragile to spacing/title changes; intentionally ignores hard-limit column.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/proc_maps.go`
- **Purpose & integration:** Parses process memory mappings from `/proc/<pid>/maps`.
- **Key symbols/config & dependencies:** `ProcMap`, permission/device/address parsers, uses `unix.Mkdev`.
- **Risks & study notes:** Good decomposition; path parsing joins tail fields to preserve spaces.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/proc_netstat.go`
- **Purpose & integration:** Parses `/proc/<pid>/net/netstat` extended TCP/IP counters into typed pointer fields.
- **Key symbols/config & dependencies:** `ProcNetstat`, embedded `TcpExt`/`IpExt`, giant key switch mapping.
- **Risks & study notes:** Verbose switch is maintenance-heavy; unknown/new keys are silently ignored (forward-compatible but partial coverage).

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/proc_ns.go`
- **Purpose & integration:** Reads namespace symlinks under `/proc/<pid>/ns`.
- **Key symbols/config & dependencies:** `Namespace`, `Namespaces`, parse of `type:[inode]`.
- **Risks & study notes:** Straightforward; returns error on any malformed entry, which may fail whole read if one namespace disappears.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/procfs/proc_psi.go`
- **Purpose & integration:** Parses pressure stall information from `/proc/pressure/<resource>`.
- **Key symbols/config & dependencies:** `PSILine`, `PSIStats{Some,Full}`, `FS.PSIStatsForResource`.
- **Risks & study notes:** Unknown prefixes are ignored intentionally; good forward-compatibility behavior for future PSI line types.

