# Research: sources/virtualization-containers/moby/daemon/libnetwork/internal/resolvconf/resolvconf_path.go

Source group: `group-032567-ef725f4110df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/libnetwork/internal/resolvconf/resolvconf.go`

- **Purpose**: Core parser/transformer/writer for container `resolv.conf`. It ingests host DNS config, applies Docker/libnetwork overrides, transforms for different network modes, and emits both config and provenance/debug comments.
- **Important symbols**:
  - `ResolvConf`: in-memory model (`nameServers`, `search`, `options`, passthrough `other`, plus `metadata`).
  - `Parse` / `Load`: construct model from reader/path; tracks source path and scanner errors (`bufio.ErrTooLong` wrapped as `systemError`).
  - Override APIs: `OverrideNameServers`, `OverrideSearch` (filters `"."`), `OverrideOptions`, `AddOption`, `Option`.
  - Network transforms:
    - `TransformForLegacyNw(ipv6 bool)`: remove loopback/disabled-v6 NS, fallback to Google defaults if empty.
    - `TransformForIntNS(internalNS, reqdOptions)`: collapse to internal resolver, preserve external upstreams in `ExtDNSEntry`, enforce required options, sanitize invalid `ndots`.
  - Output/lifecycle: `Generate(comments)`, `WriteFile`, `UserModified` (hash-based drift detection).
  - Helpers: `removeInvalidNDots`, `defaultNSAddrs`, `systemError` marker type.
- **Configuration/behavioral knobs**:
  - Fallback DNS constants (`8.8.8.8`, `8.8.4.4`, optional IPv6 Google resolvers).
  - Metadata flags (`NSOverride`, `SearchOverride`, `OptionsOverride`, `NDotsFrom`, warnings, invalid NS list, transform label) directly affect generated comments.
  - `reqdOptions` in internal DNS mode determines option auto-injection and ndots repair behavior.
- **Dependencies**:
  - `net/netip` for strict IP parsing/storage.
  - `opencontainers/go-digest` + `moby/sys/atomicwriter` for hash file integrity/write semantics.
  - `containerd/log` for operational warnings.
  - `pkg/errors` for wrapped errors (including fs not-exist handling in `UserModified`).
- **Integration role**: Acts as libnetwork DNS normalization boundary between host resolver state and per-container bind-mounted `resolv.conf`, including safety against clobbering user edits.
- **Risks / edge cases**:
  - `bufio.Scanner` token cap means very long lines hard-fail parse.
  - `TransformForLegacyNw` skips filtering when nameservers are override-provided, so invalid loopback override values are preserved by design.
  - `TransformForIntNS` warns when no external NS exists but does not inject defaults itself (internal resolver must handle empty upstream list).
  - Hash-based `UserModified` assumes hash file lifecycle is reliable; missing hash is treated as “not modified”.
- **Study notes**:
  - “Last one wins” semantics: `search` directives overwrite previous; `Option()` scans options backward.
  - Unknown directives are preserved verbatim in `other`, maintaining host compatibility.
  - `NDotsFrom` provenance (`host`/`override`/`internal`) is useful for debugging DNS behavior drift.

## `sources/virtualization-containers/moby/daemon/libnetwork/internal/resolvconf/resolvconf_path.go`

- **Purpose**: Chooses which host resolv.conf path libnetwork should read, with one-time systemd-resolved detection.
- **Important symbols**:
  - Constants: `defaultPath` (`/etc/resolv.conf`), `alternatePath` (`/run/systemd/resolve/resolv.conf`).
  - Globals: `detectSystemdResolvConfOnce`, `pathAfterSystemdDetection`.
  - `Path()`: loads default resolv.conf once; if sole nameserver is `127.0.0.53`, switches to alternate path.
- **Dependencies**:
  - Uses same package `Load` parser.
  - `sync.Once` for process-wide single detection.
  - `containerd/log` for informational detection log.
- **Integration role**: Front-door selector used before parsing/resolving host DNS inputs; primarily protects legacy networking from unusable in-container loopback resolver entries.
- **Risks / edge cases**:
  - Errors during detection are intentionally silenced; fallback remains `/etc/resolv.conf`.
  - One-time detection means runtime host DNS mode changes won’t be picked up until process restart.
  - Detection condition is strict (exactly one NS and exactly `127.0.0.53`).
- **Study notes**:
  - Inline TODO says alternate path is legacy-networking-specific and may be removable when legacy mode is retired.

## `sources/virtualization-containers/moby/daemon/libnetwork/internal/resolvconf/resolvconf_test.go`

- **Purpose**: Behavioral contract suite for parser, mutation APIs, transforms, file/hash semantics, error reporting, and generation formatting (golden files), plus a generation benchmark.
- **Important coverage areas**:
  - `TestRCOption`: option lookup semantics including valueless options and last-match precedence.
  - `TestRCWrite`: `WriteFile` permissions/hash behavior and `UserModified` detection.
  - `TestRCModify`: override/add APIs and generated output correctness.
  - `TestRCTransformForLegacyNw`: loopback/v6 filtering, default fallback behavior, override bypass.
  - `TestRCTransformForIntNS` + `...InvalidNdots`: upstream extraction, `HostLoopback` tagging, required option merge, ndots repair rules.
  - `TestRCRead`, `TestRCInvalidNS`, `TestRCSetHeader`, `TestRCUnknownDirectives`, `TestRCParseErrors`.
  - `BenchmarkGenerate`: alloc/perf guard for output generation path.
- **Dependencies**:
  - Assertion/golden stack: `gotest.tools`, `google/go-cmp`.
  - Internal helper mapping via `moby/internal/sliceutil`.
  - OS/runtime packages for temp files, perms, and platform-specific assertions.
- **Integration role**: Locks in DNS config transformation invariants that higher-level daemon/network code relies on; golden snapshots validate human-readable metadata comments too.
- **Risks / gaps visible from tests**:
  - Heavily relies on golden text stability; benign comment/output formatting changes will require fixture updates.
  - `TransformForIntNS` error path is structurally present in tests (`expErr`) but current implementation shown returns nil; future behavior changes need explicit test evolution.
- **Study notes**:
  - Tests document intended semantics better than comments for tricky cases (`ndots`, loopback ownership, empty hash file behavior).
  - Benchmark indicates `Generate(true)` is performance-sensitive enough to track allocations explicitly.

