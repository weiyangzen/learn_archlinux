# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/network/cniprovider/createns_windows.go

Source group: `group-033674-d69605456c1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/network/cniprovider/bridge.go`
- **Purpose:** Linux-specific constructor for a bridge-based CNI `network.Provider` used by BuildKit when generating its own CNI config.
- **Important symbols/config:**
  - `NewBridge(opt Opt)` builds CNI options, plugin search paths, and inline CNI conflist JSON.
  - Prefers `buildkit-cni-*` plugin binaries if found in `PATH`; otherwise falls back to `opt.BinaryDir`.
  - Rootless behavior: if `ROOTLESSKIT_STATE_DIR` is set, forces firewall plugin `backend: "iptables"`.
  - Bridge creation/cleanup: checks bridge existence via `bridgeByName`; on new bridge, sets `cp.release` to remove it on provider close.
- **Dependencies:** `containerd/go-cni`, `vishvananda/netlink`, BuildKit logging/network interfaces, `withDetachedNetNSIfAny`, `initLock`.
- **Integration role:** Produces a ready `cniProvider`, cleans stale namespaces, initializes network once, then asynchronously pre-fills namespace pool.
- **Risks:**
  - Plugin discovery is all-or-nothing in the `buildkit-cni-*` branch; one missing binary falls back to regular names/dirs.
  - Inline conflist generation is string-formatted; malformed inputs in options could break startup.
  - Bridge delete in `release` logs failure but does not propagate it.
- **Study notes:** Confirm how `Opt.BridgeSubnet` is validated upstream and whether bridge lifetime ownership is always exclusive.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/network/cniprovider/cni.go`
- **Purpose:** Core cross-platform CNI provider implementation, including provider construction, namespace lifecycle, pooling, and traffic sampling offsets.
- **Important symbols/config:**
  - `Opt` fields define root paths, CNI config/binaries, and pool sizing.
  - `New(opt)` validates config/binary paths, configures `go-cni` options (`WithLoNetwork`, conf/confList selection), and initializes pool.
  - `cniProvider` wraps `cni.CNI` with `root`, `nsPool`, optional `release`.
  - `cniPool` manages reusable namespaces (LIFO reuse, delayed shrink via `aboveTargetGracePeriod`).
  - `cniNS` stores IDs, CNI opts, pooling metadata, and sampling baseline fields.
  - `initLock()` optionally uses `BUILDKIT_CNI_INIT_LOCK_PATH` file lock.
- **Dependencies:** `containerd/go-cni`, `gofrs/flock`, BuildKit `network` and resource sample types, OpenTelemetry trace events, runtime-specs.
- **Integration role:** Main adapter from BuildKit executor network requests to concrete CNI namespace create/setup/remove operations.
- **Risks:**
  - **Comment/code mismatch in `cniProvider.New`:** comment says avoid pool for custom hostname and on Windows, but condition `if hostname == "" || runtime.GOOS == "windows"` returns pooled namespace on Windows.
  - Pool shrink scheduling can queue multiple timers when above target.
  - Cleanup errors during `release` are collapsed to first encountered error path; partial cleanup possible.
- **Study notes:** Verify Windows pooling intent and check callers relying on hostname-specific DNS args (`K8S_POD_NAME`, `IgnoreUnknown`).

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/network/cniprovider/cni_linux.go`
- **Purpose:** Linux-specific network stats sampling and RootlessKit detached-netns execution wrapper.
- **Important symbols/config:**
  - `(*cniNS).sample()` reads counters from `/sys/class/net/<veth>/statistics/*`.
  - `readFileAt()` uses `openat` + `read` + `ParseInt` for low-level stat reads.
  - `withDetachedNetNSIfAny()` switches into `$ROOTLESSKIT_STATE_DIR/netns` if present and marks context with `contextKeyDetachedNetNS`.
- **Dependencies:** `containernetworking/plugins/pkg/ns`, Linux syscalls, RootlessKit env contract.
- **Integration role:** Ensures CNI setup/sampling happens in correct netns under rootless detached-netns mode; powers per-namespace network usage deltas.
- **Risks:**
  - Sampling silently returns `nil` if stats path vanishes (`ENOENT`/`ENOTDIR`), reducing observability.
  - Detached-netns behavior depends on external filesystem state and env var consistency.
- **Study notes:** Cross-check detached-netns path semantics against RootlessKit versions used in deployment.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/network/cniprovider/cni_nolinux.go`
- **Purpose:** Non-Linux fallback stubs for sampling and detached-netns wrapper.
- **Important symbols/config:**
  - `sample()` returns `nil, nil`.
  - `withDetachedNetNSIfAny()` is a no-op pass-through.
- **Dependencies:** minimal (`context`, resource sample type).
- **Integration role:** Keeps cross-platform build compatibility while disabling Linux-only capabilities.
- **Risks:** Network metrics unavailable on non-Linux from this layer.
- **Study notes:** Expected behavior; feature parity depends on platform-specific alternatives elsewhere.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/network/cniprovider/createns_linux.go`
- **Purpose:** Linux namespace file lifecycle: create/mount netns, attach to OCI spec, unmount/delete, and stale cleanup.
- **Important symbols/config:**
  - `createNetNS()` creates namespace path under `<root>/net/cni/<id>`, spawns locked OS thread, `Unshare(CLONE_NEWNET)`, bind-mounts thread netns.
  - `setNetNS()` injects Linux network namespace into OCI spec via containerd `oci.WithLinuxNamespace`.
  - `unmountNetNS()` uses `MNT_DETACH`; ignores `EINVAL`/`ENOENT`.
  - `cleanOldNamespaces()` async best-effort release of leftover entries from previous runs.
- **Dependencies:** Linux syscalls/unix, containerd OCI helper, runtime-specs.
- **Integration role:** Underpins `cniProvider.newNS()` by creating native namespace target consumed by CNI setup.
- **Risks:**
  - Namespace creation relies on goroutine/thread behavior; failures in unshare/mount leave partial artifacts (mitigated by deferred delete).
  - `cleanOldNamespaces()` runs async and may race with startup workflows if shared root is reused.
- **Study notes:** Validate root directory isolation assumptions (`c.root`) across concurrent BuildKit instances.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/network/cniprovider/createns_unix.go`
- **Purpose:** Stub implementation for non-Linux, non-Windows Unix targets.
- **Important symbols/config:** `createNetNS`, `setNetNS`, `unmountNetNS`, `deleteNetNS` all return “not supported”; `cleanOldNamespaces` no-op.
- **Dependencies:** runtime-specs, `pkg/errors`.
- **Integration role:** Explicitly blocks unsupported CNI netns operations on these platforms.
- **Risks:** Any accidental runtime path here yields hard errors for namespace operations.
- **Study notes:** Platform gating is explicit via build tags; callers should surface clear user-facing platform limitations.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/network/cniprovider/createns_windows.go`
- **Purpose:** Windows namespace lifecycle via HCN, plus OCI Windows spec wiring.
- **Important symbols/config:**
  - `createNetNS()` creates `hcn.NamespaceTypeGuest` namespace.
  - `setNetNS()` populates `specs.Windows.Network.NetworkNamespace`.
  - `unmountNetNS()` no-op; `deleteNetNS()` fetches and deletes HCN namespace by ID.
  - `cleanOldNamespaces()` not implemented.
- **Dependencies:** `Microsoft/hcsshim/hcn`, runtime-specs.
- **Integration role:** Windows-native counterpart to Linux namespace creation/deletion for CNI provider.
- **Risks:**
  - No stale-namespace cleanup routine could leave leftovers after crashes.
  - `deleteNetNS()` fails if namespace lookup fails, so cleanup robustness depends on HCN state.
- **Study notes:** Compare with Linux cleanup strategy; potential parity gap for long-running Windows builders.

