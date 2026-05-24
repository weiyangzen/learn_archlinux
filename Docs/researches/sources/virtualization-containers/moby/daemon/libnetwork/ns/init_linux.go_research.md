# Research: sources/virtualization-containers/moby/daemon/libnetwork/ns/init_linux.go

Source group: `group-032589-f49a18918bac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/ns/init_linux.go`

### Purpose
Initializes and exposes process-wide “initial/host” network namespace and netlink handles for libnetwork on Linux, with rootless-awareness and protocol-family capability probing.

### Important symbols / configuration
- `NetlinkSocketsTimeout = 3 * time.Second`: default socket timeout applied to default netlink handle.
- `initNamespace = sync.OnceValues(initHandles)`: lazy, one-time initialization returning `(netns.NsHandle, nlwrap.Handle)`.
- `initHandles()`:
  - Detects detached netns via `rootless.DetachedNetNS()`.
  - Uses `netns.GetFromPath()` + `nlwrap.NewHandleAt()` for detached rootless netns.
  - Otherwise uses `netns.Get()` (fallback `netns.None()` on failure) + `nlwrap.NewHandle()`.
  - Panics if netlink handle creation fails (invariant: `NlHandle` must be valid).
  - Applies socket timeout via `SetSocketTimeout`.
- `ResetHandles()`:
  - Test-only reset guard via `testing.Testing()`; panics outside tests.
  - Rebinds `initNamespace` and closes previous handles.
- Accessors: `NsHandle()` and `NlHandle()`.
- `getSupportedNlFamilies()`:
  - Always includes `NETLINK_ROUTE`.
  - Conditionally includes `NETLINK_XFRM` and `NETLINK_NETFILTER` after probe/module-load checks.
- Probes:
  - `checkXfrmSocket()` tests raw socket open for `NETLINK_XFRM`.
  - `checkNfSocket()` tests raw socket open for `NETLINK_NETFILTER`.

### Dependencies
- Internal: `rootless`, `modprobe`, `nlwrap`.
- External/system: `github.com/vishvananda/netns`, `syscall` netlink sockets, kernel modules (`nf_conntrack`, `nf_conntrack_netlink`), containerd logger.

### Integration role
Acts as the central namespace/netlink bootstrap for other libnetwork code paths needing consistent host-netns netlink operations. Also adapts behavior for rootless detached netns environments.

### Risks / edge cases
- Global singleton lifecycle can be unsafe under concurrent test resets (`ResetHandles` notes races).
- Panic on netlink handle creation failure can terminate daemon early (intentional fail-fast).
- `netns.Get()` failure falls back to `netns.None()`; downstream behavior depends on `nlwrap.NewHandle` viability.
- Module/socket probing may vary by kernel capabilities/permissions; features degrade with warnings.

### Study notes
- Key invariant: callers should treat `NlHandle()` as always valid post-init (or process panics).
- Distinguish warning-only degradations (missing optional families) from fatal path (base handle creation).
- Test helpers intentionally trade concurrency safety for simplicity; avoid parallel tests that reset handles while in use.

