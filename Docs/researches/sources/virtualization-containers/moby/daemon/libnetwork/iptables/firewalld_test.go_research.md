# Research: sources/virtualization-containers/moby/daemon/libnetwork/iptables/firewalld_test.go

Source group: `group-032584-50ae6a446936`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/libnetwork/iptables/conntrack.go`
- **Purpose**: Linux-only conntrack cleanup helpers used to remove stale flow state by IP or by published port.
- **Important symbols/config**
  - `checkConntrackProgrammable`: gates behavior on `NETLINK_NETFILTER` support.
  - `DeleteConntrackEntries`: iterates IPv4/IPv6 IP lists, purges per-IP, logs-and-continues on per-item failures.
  - `DeleteConntrackEntriesByPort`: builds `netlink.ConntrackFilter` from protocol/port/(optional) host IP; deletes in both AF_INET and AF_INET6.
  - `purgeConntrackState`: uses `ConntrackNatAnyIP` match and deletes from `ConntrackTable`.
- **Dependencies**: `nlwrap.Handle` abstraction, `vishvananda/netlink` conntrack filter APIs, `types.PortBinding`/`types.Protocol`, kernel netfilter netlink support.
- **Integration role**: Keeps network dataplane consistent after endpoint/port changes by clearing stale conntrack entries that would otherwise preserve old NAT/forwarding behavior.
- **Risks / caveats**
  - Partial failures are only logged; function still returns `nil` unless pre-check fails.
  - Uses broad NAT-IP filter (`ConntrackNatAnyIP`), so match scope relies on address uniqueness assumptions noted in comment.
  - Unspecified `HostIP` intentionally skips dst-IP filter; behavior is correct for `0.0.0.0`/`::` bindings but widens deletion scope to matching ports.

### `sources/virtualization-containers/moby/daemon/libnetwork/iptables/firewalld.go`
- **Purpose**: firewalld D-Bus integration layer for iptables rule application and firewalld lifecycle handling.
- **Important symbols/config**
  - Constants: `dbusInterface`, `dbusPath`, `dbusConfigPath`, `dockerZone`, `dockerFwdPolicy`.
  - Global state: `connection`, `firewalldRunning`, `firewalldReloadedAt` (`atomic.Value`), `onReloaded` callbacks.
  - `firewalldInit`: connects to system bus, checks service, installs signal handler, ensures Docker zone/policy, reloads firewalld if permanent config changed.
  - `newConnection`: subscribes to `Reloaded` and `NameOwnerChanged` signals.
  - `reloaded` / `OnReloaded`: callback dispatch on reload events.
  - `passthrough`: calls `direct.passthrough` for iptables/ip6tables args.
  - `setupDockerZone`/`setupDockerForwardingPolicy`: permanent config bootstrap with compatibility handling (`NAME_CONFLICT`, unknown `addPolicy` method).
  - `AddInterfaceFirewalld` / `DelInterfaceFirewalld`: runtime interface membership management in `docker` zone.
- **Dependencies**: `godbus/dbus`, firewalld D-Bus API semantics, `containerd/log`, `pkg/errors`.
- **Integration role**: Allows Docker iptables management to route through firewalld where present, while tracking reloads so rules can be re-applied.
- **Risks / caveats**
  - Heavy reliance on package-level mutable state and callbacks.
  - `OnReloaded` stores function pointers (`*func()`), which is unusual and may make deduplication semantics fragile.
  - Callback list and firewalld state are shared process-wide; ordering/interleaving matters under concurrent use.
  - Uses deprecated `config.addZone` (kept for compatibility).

### `sources/virtualization-containers/moby/daemon/libnetwork/iptables/firewalld_test.go`
- **Purpose**: Integration tests validating firewalld bootstrap, reload callback behavior, and passthrough rule programming.
- **Important symbols/config**
  - `skipIfNoFirewalld`: runtime gate by checking D-Bus access and `getDefaultZone`.
  - `TestFirewalldInit`: smoke test for successful initialization.
  - `TestReloaded`: verifies `OnReloaded` callback can recreate removed iptables rules after `reloaded()`.
  - `TestPassthrough`: validates add/remove via firewalld `direct.passthrough`.
- **Dependencies**: Real system D-Bus + firewalld service, live iptables, package APIs (`GetIptable`, chain helpers).
- **Integration role**: Protects firewalld-specific code path from regressions in service detection, callback wiring, and passthrough execution.
- **Risks / caveats**
  - Environment-dependent and potentially flaky outside suitable Linux hosts.
  - Uses global callback/state; tests can influence each other if run in shared process without cleanup.
  - Manipulates real firewall rules (with cleanup), so failures can leave transient side effects.

### `sources/virtualization-containers/moby/daemon/libnetwork/iptables/iptables.go`
- **Purpose**: Core iptables abstraction for rule/chain lifecycle, firewalld passthrough fallback, and rootless netns-aware command execution.
- **Important symbols/config**
  - Types/constants: `Action`, `Policy`, `Table`, `IPVersion`, `IPTable`, `ChainInfo`, `Rule`.
  - Init path: `initOnce -> initDependencies -> initFirewalld + detectIptables`; `initCheck` enforces binary availability.
  - Chain/rule APIs: `NewChain`, `RemoveExistingChain`, `Link`, `ProgramRule`, `EnsureJumpRule`, `DeleteJumpRule`, `FlushChain`, `SetDefaultPolicy`, `HasPolicy`.
  - Execution APIs: `Raw` (firewalld first, then native fallback), `raw` (exec with `--wait`), `RawCombinedOutput`.
  - Contention handling: `filterOutput` warns on slow operations, strips known xtables-lock warning text.
  - Rootless support: `raw` can wrap commands with `nsenter` into detached netns.
- **Dependencies**: `os/exec`, `containerd/log`, internal `rootless` package, firewalld helper in same package.
- **Integration role**: Central enforcement point for all Docker libnetwork iptables mutations, including idempotency and backend selection (firewalld vs direct binary).
- **Risks / caveats**
  - Invalid `IPVersion` triggers panic in some paths (`GetIptable`, `loopbackAddress`).
  - `RawCombinedOutput` treats non-empty output as failure, which can be strict if backend emits benign text.
  - Firewalld/global init state is package-wide; behavior depends on runtime environment and initialization order.
  - Uses background contexts (`context.TODO`) for command execution; no explicit per-call cancellation/timeouts.

### `sources/virtualization-containers/moby/daemon/libnetwork/iptables/iptables_test.go`
- **Purpose**: Integration-heavy coverage of chain creation, rule linking, cleanup, rule existence checks, concurrency behavior, and `Rule` helper semantics.
- **Important symbols/config**
  - Shared fixtures: `chainName`, `bridgeName`, `createNewChain`.
  - Behavior tests: `TestLink`, `TestPrerouting`, `TestOutput`, `TestCleanup`, `TestExistsRaw`, `TestRule`, `TestFlushChain`.
  - Concurrency test: `TestConcurrencyWithWait` + `addSomeRules` validates `--wait` lock handling under parallel mutations.
  - Netns isolation in selected tests via `netnsutils.SetupTestOSContext`; explicit skip when firewalld conflicts with test netns behavior.
- **Dependencies**: live `iptables`/`iptables-save`, `errgroup`, `gotest.tools` assert/skip, internal netns test utilities.
- **Integration role**: Regression guard for operational correctness and idempotency of iptables wrapper logic under real command execution.
- **Risks / caveats**
  - Requires Linux privileges/capabilities and system tooling; not hermetic.
  - Some tests interact with host firewall state unless isolated, increasing brittleness.
  - Reused fixed chain names can create interference if prior cleanup fails.

