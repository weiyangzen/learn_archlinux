# Research: sources/virtualization-containers/moby/daemon/libnetwork/osl/interface_unsupported.go

Source group: `group-032591-199f6cd7a51c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/libnetwork/osl/interface_linux.go`
- **Purpose:** Core Linux implementation for sandbox interface lifecycle: create/move/rename links, configure L2/L3/sysctls, bring link up, program routes, send unsolicited ARP/NA, and remove interfaces.
- **Important symbols/config:** `Interface` struct state (`srcName/dstName/master/mac/address/routes/sysctls`), `Namespace.AddInterface/createInterface/configureInterface/RemoveInterface`, `waitForIfUpped`, `waitForBridgePort`, `waitForMcastRoute`, `advertiseAddrs`; tunables `AdvertiseAddrNMsgs*` and `AdvertiseAddrInterval*`.
- **Dependencies:** `vishvananda/netlink` + `netns`; Docker wrappers `nlwrap`, `ns`; neighbor advertisement helper `internal/l2disco`; OpenTelemetry tracing; Linux sysfs/procfs (`/sys/class/net`, `/proc/sys`).
- **Integration role:** Central path used by endpoint attach/detach and restore flows; collaborates with namespace creation (`namespace_linux.go`) and options (`options_linux.go`) to apply driver-specified interface config.
- **Risks:** Heavy async/timing behavior (link-up subscribe, bridge-forwarding polling, background ARP/NA goroutine); namespace/thread correctness requirements; sysctl path parsing strictness; multiple TODOs indicate edge-case uncertainty in rollback/removal semantics.
- **Study notes:** Read `AddInterface -> createInterface -> configureInterface -> LinkSetUp -> setInterfaceRoutes -> waitForIfUpped -> advertiseAddrs`; then inspect failure rollback and `stopCh` cancellation interactions.

### `sources/virtualization-containers/moby/daemon/libnetwork/osl/interface_linux_test.go`
- **Purpose:** Unit/integration tests for interface naming and concurrent add behavior.
- **Important symbols/config:** `TestGenerateIfaceName`, `TestAddInterfaceInParallel`; uses named netns and dummy links, expecting deterministic `eth0..eth9`.
- **Dependencies:** `netns`, `netlink`, `nlwrap`, `sliceutil`, `gotest.tools/assert`.
- **Integration role:** Validates lock/ordering assumptions in `Namespace.createInterface` + `generateIfaceName` under parallel calls.
- **Risks:** Concurrency test depends on runtime/thread/netns behavior and may be environment-sensitive.
- **Study notes:** Confirms contract: lowest free numeric suffix is used, including gap-filling.

### `sources/virtualization-containers/moby/daemon/libnetwork/osl/interface_unsupported.go`
- **Purpose:** Non-Linux stub for `Interface`.
- **Important symbols/config:** Empty `Interface` type behind `!linux` build tag.
- **Dependencies:** None.
- **Integration role:** Allows cross-platform build compatibility where Linux-specific interface logic is absent.
- **Risks:** Any accidental use on unsupported platforms would be compile-time/API-limited.
- **Study notes:** Pair with other `*_unsupported.go` files to understand platform surface.

### `sources/virtualization-containers/moby/daemon/libnetwork/osl/namespace_linux.go`
- **Purpose:** Linux network namespace sandbox lifecycle: create/mount netns, open netlink handle, namespace-thread invocation, restore metadata, and OS tweaks.
- **Important symbols/config:** `Namespace` struct, `NewSandbox`, `GetSandboxForExternalKey`, `InvokeFunc`, `Destroy`, `RestoreInterfaces/Routes/Gateway`, `setIPv6`; `defaultPrefix` and `netnsBasePath`; `runtime.LockOSThread()` in `init`.
- **Dependencies:** `rootless`, `unshare`, `ns`, `nlwrap`, `kernel` tweaks, `netns/netlink`; direct mount/unmount syscalls; procfs sysctl writes.
- **Integration role:** Foundational object used by interface/route/neighbor modules; provides execution context guarantees for netns-sensitive operations.
- **Risks:** Thread-namespace restoration failures can poison thread state; mount/unmount and file lifecycle race potential; rootless path has reduced capabilities; restore name-discovery heuristics may misidentify interfaces.
- **Study notes:** Key mental model is “namespace object + per-netns netlink handle + InvokeFunc for proc/sys writes inside target netns.”

### `sources/virtualization-containers/moby/daemon/libnetwork/osl/namespace_unsupported.go`
- **Purpose:** Stub namespace type/methods for platforms not Linux/Windows/FreeBSD.
- **Important symbols/config:** Empty `Namespace`, no-op `Destroy`, nil-returning `GetSandboxForExternalKey`.
- **Dependencies:** None.
- **Integration role:** Build-time portability shim.
- **Risks:** Runtime behavior is effectively unimplemented.
- **Study notes:** Complements `sandbox_unsupported.go` where `NewSandbox` returns `ErrNotImplemented`.

### `sources/virtualization-containers/moby/daemon/libnetwork/osl/namespace_windows.go`
- **Purpose:** Windows placeholder implementation.
- **Important symbols/config:** `GenerateKey` passthrough; empty `Namespace`; `NewSandbox`/`GetSandboxForExternalKey` return nil.
- **Dependencies:** None in this file.
- **Integration role:** API shape compatibility for Windows build target.
- **Risks:** Stubbed returns imply higher-layer Windows path must not rely on this implementation.
- **Study notes:** Contrast with full Linux file to see intended contract.

### `sources/virtualization-containers/moby/daemon/libnetwork/osl/neigh_linux.go`
- **Purpose:** Manage static neighbor entries (ARP/NDP/FDB-like depending on family/flags) in sandbox.
- **Important symbols/config:** `AddNeighbor`, `DeleteNeighbor`, `nlNeigh`, `NeighborSearchError`, options-resolved `neigh{linkName,family}`.
- **Dependencies:** `netlink` neighbor APIs; namespace interface lookup (`findDst`); logs.
- **Integration role:** Used when drivers/control-plane need explicit neighbor programming/removal tied to interface identity.
- **Risks:** Mapping via `srcName -> dstName` can fail after rename drift; dual delete path (`NTF_MASTER`) may mask partial cleanup issues.
- **Study notes:** Error typing (`NeighborSearchError`) is important for idempotent caller behavior.

### `sources/virtualization-containers/moby/daemon/libnetwork/osl/neigh_unsupported.go`
- **Purpose:** Non-Linux minimal `neigh` placeholder.
- **Important symbols/config:** Empty `neigh` type.
- **Dependencies:** None.
- **Integration role:** Supports option type compilation on unsupported platforms.
- **Risks:** No functional neighbor support.
- **Study notes:** Build-tag guard only.

### `sources/virtualization-containers/moby/daemon/libnetwork/osl/netlinkutil_linux.go`
- **Purpose:** Human-readable formatting of interface flag bitmasks for logging/debug.
- **Important symbols/config:** `deviceFlags` type, `deviceFlagStrings`, `(deviceFlags).String()`.
- **Dependencies:** Linux flag constants from `golang.org/x/sys/unix`.
- **Integration role:** Used in link-update diagnostics (`waitForIfUpped`) to improve observability.
- **Risks:** Unknown bits shown as hex only; map must track kernel constants over time.
- **Study notes:** Pure utility, no side effects.

### `sources/virtualization-containers/moby/daemon/libnetwork/osl/options_linux.go`
- **Purpose:** Functional options for interface and neighbor configuration.
- **Important symbols/config:** `With*` setters (`WithMaster`, `WithMACAddress`, `WithIPv4Address`, `WithSysctls`, `WithCreatedInContainer`, advertisement count/interval validators, etc.); `processNeighOptions`.
- **Dependencies:** `time`, `net`; constants from `interface_linux.go`.
- **Integration role:** Main configuration ingress for `newInterface` and neighbor operations, shaping behavior of attach/restore and ARP/NA timing.
- **Risks:** Validation message typo in `WithAdvertiseAddrInterval` text; options are mutative and order-dependent if reused unsafely.
- **Study notes:** Bound checks enforce ARP/NA spam limits and timing constraints.

### `sources/virtualization-containers/moby/daemon/libnetwork/osl/route_linux.go`
- **Purpose:** Gateway/default/static route programming inside sandbox namespace.
- **Important symbols/config:** `Set/UnsetGateway(IPv4/IPv6)`, `Add/RemoveStaticRoute`, `Set/UnsetDefaultRoute(IPv4/IPv6)`, internal `programGateway/programRoute/removeRoute`.
- **Dependencies:** `netlink` route APIs; `types.StaticRoute`; `slices.IndexFunc`; interface metadata from `Namespace.iFaces`.
- **Integration role:** Complements per-interface connected route setup by handling default and next-hop route state persisted on `Namespace`.
- **Risks:** Route selection assumes `RouteGet` direct route existence/order; static route removal uses pointer equality; partial drift between kernel state and cached fields can cause no-op/unexpected errors.
- **Study notes:** Distinguish two default-route mechanisms: explicit gateway route vs connected default route via interface route list.

### `sources/virtualization-containers/moby/daemon/libnetwork/osl/sandbox.go`
- **Purpose:** Cross-platform API declarations and shared types.
- **Important symbols/config:** `SandboxType` constants, `Iface` descriptor, `IfaceOption`, `NeighOption`.
- **Dependencies:** None.
- **Integration role:** Contract layer consumed by OS-specific implementations and callers in libnetwork.
- **Risks:** `iota` used redundantly per constant (works but non-idiomatic).
- **Study notes:** Keep as entry point for package type vocabulary.

### `sources/virtualization-containers/moby/daemon/libnetwork/osl/sandbox_freebsd.go`
- **Purpose:** FreeBSD placeholders for sandbox API and key generation.
- **Important symbols/config:** `GenerateKey` truncates to 12 chars; `NewSandbox`/`GetSandboxForExternalKey` return nil.
- **Dependencies:** None.
- **Integration role:** Build-target stub.
- **Risks:** Functional gap for FreeBSD runtime.
- **Study notes:** Only key generation is concrete here.

### `sources/virtualization-containers/moby/daemon/libnetwork/osl/sandbox_linux_test.go`
- **Purpose:** Integration-heavy tests for Linux sandbox lifecycle, interface add/remove, IPv6 DAD flag behavior, route-conflict checks, and live-restore behavior.
- **Important symbols/config:** `TestSandboxCreate`, `TestAddRemoveInterface`, `TestDisableIPv6DAD`, `TestSetInterfaceIP`, `TestLiveRestore`; helpers `newKey/newInfo/verifySandbox`.
- **Dependencies:** real netns/netlink ops, `netnsutils.SetupTestOSContext`, `types.ParseCIDR`.
- **Integration role:** Regression safety around core namespace/interface workflows and conflict detection logic.
- **Risks:** Requires privileged kernel/network namespace support; may be flaky under constrained CI or altered sysctl/netns environments.
- **Study notes:** Tests intentionally disable ARP/NA in some paths (`WithAdvertiseAddrNMsgs(0)`) due to synthetic IPs.

### `sources/virtualization-containers/moby/daemon/libnetwork/osl/sandbox_unsupported.go`
- **Purpose:** Unsupported-platform fallback with explicit not-implemented error.
- **Important symbols/config:** `ErrNotImplemented`, `NewSandbox` returns it, empty `GenerateKey`.
- **Dependencies:** `errors` stdlib.
- **Integration role:** Clear failure mode for unsupported OS targets.
- **Risks:** Callers must handle `ErrNotImplemented` gracefully.
- **Study notes:** Differs from some other stubs that return nil,nil; this one is explicit.

