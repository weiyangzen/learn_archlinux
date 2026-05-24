# Research: sources/virtualization-containers/containerd/docs/containerd-nri-integration.png

Source group: `group-028430-b0b35fce2103`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/docs/.editorconfig`
- **Purpose:** Doc-style guardrails for Markdown files in `docs/`.
- **Important symbols/config:** `[*.md]`, `end_of_line=lf`, `charset=utf-8`, `max_line_length=80`, `trim_trailing_whitespace=true`, `indent_style=space`, `indent_size=2`, `insert_final_newline=false`.
- **Dependencies:** Editor support for `.editorconfig`.
- **Integration role:** Keeps documentation formatting consistent, reducing noisy diffs.
- **Risks:** `insert_final_newline=false` is uncommon and may conflict with linters/tooling expecting trailing newline.

## `sources/virtualization-containers/containerd/docs/NRI.md`
- **Purpose:** Explains Node Resource Interface (NRI) support model in containerd and how to configure/test it.
- **Important symbols/config:** Plugin section `[plugins."io.containerd.nri.v1.nri"]`; `disable`, `disable_connections`, `plugin_config_path`, `plugin_path`, `plugin_registration_timeout`, `plugin_request_timeout`, `socket_path`; default validator keys under `.default_validator`.
- **Dependencies:** External NRI project/plugins (`containerd/nri`), containerd internal split (`/internal/nri/*` and `/internal/cri/nri`), CRI namespace (`k8s.io`), runtime socket/systemd.
- **Integration role:** Bridges containerd runtime events/state with external policy/resource plugins; supports CRI domain and future non-CRI domains.
- **Risks:** Socket conflicts when multiple NRI-enabled runtimes share defaults; security exposure if external plugin connections are open; plugin startup/timeout tuning can affect reliability.
- **Study notes:** Domain abstraction is key: runtime-agnostic NRI + namespace/domain-specific translation layer.

## `sources/virtualization-containers/containerd/docs/PLUGINS.md`
- **Purpose:** Canonical overview of containerd plugin architecture (internal + external), with runtime/proxy plugin usage.
- **Important symbols/config:** `[proxy_plugins.<name>]` with `type` (`snapshot|content|diff`) and `address`; plugin config namespace `[plugins."<type>.<id>"]`; config `version = 1|2|3`.
- **Dependencies:** gRPC APIs (content/snapshots/diff), runtime v2 shims, `ctr plugins ls`, containerd config parser/versioning.
- **Integration role:** Describes extension points and wiring for custom runtimes/snapshotters/services without recompiling daemon.
- **Risks:** Mis-typed plugin IDs across config versions; trusting proxy plugin sockets/services; runtime mismatch and startup failures.
- **Study notes:** Versioned config and fully-qualified plugin IDs are migration-critical (esp. 2.x `version=3`).

## `sources/virtualization-containers/containerd/docs/RUNC.md`
- **Purpose:** Defines runc compatibility expectations for containerd builds/releases.
- **Important symbols/config:** Reference file `script/setup/runc-version`; `runc --version` output (incl. `libseccomp`).
- **Dependencies:** `opencontainers/runc`, kernel security features (SELinux/AppArmor/seccomp), build tags.
- **Integration role:** Operational guardrail to align runtime binary with containerd-tested revision/tag.
- **Risks:** Running older/mismatched runc causes runtime errors; disabling seccomp weakens security posture.
- **Study notes:** For troubleshooting, first verify runc commit/tag vs containerd’s pinned CI target.

## `sources/virtualization-containers/containerd/docs/client-opts.md`
- **Purpose:** Documents Go `Opts` extension pattern for containerd client customization.
- **Important symbols/config:** Variadic option signatures (`...NewContainerOpts`, `SpecOpt`), examples `WithSpec`, `WithNewSpec`, custom option funcs.
- **Dependencies:** Go client API, OCI spec package (`pkg/oci`, `runtime-spec` structs), consumer-side packages.
- **Integration role:** Encourages composable, testable feature injection without forking containerd client.
- **Risks:** “Bad extension” anti-pattern (post-hoc mutation of container internals) can create brittle behavior.
- **Study notes:** Treat options as domain modules; keep containerd callsites declarative.

## `sources/virtualization-containers/containerd/docs/containerd-2.0.md`
- **Purpose:** Release-transition document for containerd 2.0: new features, breakages, and deprecations.
- **Important symbols/config:** Stabilized transfer/sandbox services, NRI/CDI defaults, config `version=3`, introspection `PluginInfo`, schema1 env override, removed runtime v1/runc v1/AUFS, CRI deprecations.
- **Dependencies:** CRI/Kubernetes behavior, runtime/shim ecosystem, OpenTelemetry env vars, image format policy.
- **Integration role:** Migration checklist for operators/integrators moving from 1.x to 2.x.
- **Risks:** Silent behavior changes (default-enabled features, seccomp allowlist changes); removed APIs/plugins can break legacy setups.
- **Study notes:** High-value read before upgrade planning; pair with deprecation introspection commands.

## `sources/virtualization-containers/containerd/docs/containerd-nri-integration.png`
- **Purpose:** Visual diagram referenced by `NRI.md` for containerd/NRI architecture.
- **Important symbols/config:** Not machine-readable in provided blob dump; appears to be a documentation screenshot asset.
- **Dependencies:** Conceptually tied to NRI integration layers/domains in `NRI.md`.
- **Integration role:** Aids mental model of component boundaries and event/config flows.
- **Risks:** Diagram may drift from code/docs if not updated with architecture changes.
- **Study notes:** Cross-check with textual architecture in `NRI.md` and internal package split for accuracy.

## `sources/virtualization-containers/containerd/docs/content-flow.md`
- **Purpose:** End-to-end explanation of image content path: registry → content store → snapshots → container rootfs.
- **Important symbols/config:** Descriptor `mediaType` (`manifest` vs `index`), digest-addressed blobs, GC ref labels (`gc.ref.content.*`, `gc.ref.snapshot.*`, `uncompressed`), APIs (`Pull`, `Unpack`, `Prepare`, `NewContainer`).
- **Dependencies:** OCI image/distribution semantics, snapshotter/diff applier, `ctr` diagnostics, containerd content GC model.
- **Integration role:** Core conceptual map for debugging pulls, unpacking, snapshot lineage, and storage accounting.
- **Risks:** Platform-selection confusion in multi-arch indexes; misunderstanding compressed vs uncompressed digests; GC label misuse can leak or prematurely delete data.
- **Study notes:** Snapshot key != blob digest after application; top committed snapshot is linked from config via GC label.

## `sources/virtualization-containers/containerd/docs/features.md`
- **Purpose:** Quick feature tour of containerd client capabilities and major runtime objects.
- **Important symbols/config:** Namespaces, pull/push, `NewContainer`, OCI spec opts, snapshot options (`WithNewSnapshot`, `WithNewSnapshotView`), task lifecycle, checkpoint/restore, proxy snapshot plugin config.
- **Dependencies:** Go client packages (`client`, `cio`, `oci`, `namespaces`), optional CRIU, snapshot plugins.
- **Integration role:** High-level API entrypoint doc for integrator onboarding.
- **Risks:** Examples are concise and omit robust error/lifecycle management details for production.
- **Study notes:** Container vs Task separation is foundational across containerd docs.

## `sources/virtualization-containers/containerd/docs/garbage-collection.md`
- **Purpose:** Defines GC behavior, lease mechanics, GC labels, scheduler configuration, and synchronous GC modes.
- **Important symbols/config:** `client.WithLease`, lease manager APIs, gRPC header `containerd-lease`, labels (`gc.root`, `gc.ref.*`, `gc.expire`, `gc.flat`, `gc.bref.*`), scheduler plugin `io.containerd.gc.v1.scheduler` fields.
- **Dependencies:** Client-side lifecycle discipline, daemon scheduler, resource graph correctness.
- **Integration role:** Prevents accidental data loss; enables deterministic cleanup and long-running workflows.
- **Risks:** Missing/expired leases can delete in-flight resources; over/under-aggressive scheduler settings affect latency and DB lock behavior.
- **Study notes:** Use leases by default per operation context; tune scheduler only with workload evidence.

## `sources/virtualization-containers/containerd/docs/getting-started.md`
- **Purpose:** Installation/usage guide across Linux/Windows plus practical Go client walkthrough.
- **Important symbols/config:** Binary install paths, systemd unit, runc/CNI install, CRI note, Windows service setup, client code (`WithPullUnpack`, `WithNewSnapshot`, `WithNewSpec`, task `Wait` then `Start`, `Kill`).
- **Dependencies:** External artifacts (containerd/runc/CNI releases), systemd or Windows service manager, Go toolchain.
- **Integration role:** Primary operator/developer bootstrap path.
- **Risks:** Version examples can age; distro/package provenance differs (`containerd.io` from Docker); `ctr` explicitly “debug-only”.
- **Study notes:** The full Go example is a practical lifecycle template (pull → container → task → cleanup).

## `sources/virtualization-containers/containerd/docs/hosts.md`
- **Purpose:** Registry host/mirror configuration model using per-registry `hosts.toml`.
- **Important symbols/config:** `config_path`, namespace directory matching (incl. port handling Unix/Windows), `server`, `[host."..."]`, `capabilities`, `ca`, `client`, `skip_verify`, `header`, `override_path`, `dial_timeout`, `_default` fallback.
- **Dependencies:** OCI Distribution API compliance, CRI/ctr consumers, TLS/auth material, filesystem layout under certs dir.
- **Integration role:** Centralizes mirror, trust, and connectivity policy for pulls/pushes across clients.
- **Risks:** Over-trusting mirrors with `resolve`/`push`; insecure `skip_verify`; mis-namespaced host dirs causing silent fallback behavior.
- **Study notes:** Capability scoping is a security boundary; prefer trusted upstream for `resolve`.

## `sources/virtualization-containers/containerd/docs/image-verification.md`
- **Purpose:** Specifies bindir-based image verifier plugin contract for admission-style pull decisions.
- **Important symbols/config:** Plugin `io.containerd.image-verifier.v1.bindir`; `bin_dir`, `max_verifiers`, `per_verifier_timeout`; verifier CLI args `-name`, `-digest`, `-stdin-media-type`; exit code semantics.
- **Dependencies:** Executable verifier binaries, OCI descriptor payload format, containerd plugin runtime.
- **Integration role:** Policy enforcement hook in transfer/pull path (all verifiers must pass).
- **Risks:** Verifier timeout/exec failure blocks pulls; resource consumption in containerd cgroup; nondeterministic execution order.
- **Study notes:** Result aggregation is logical AND; lexicographic selection applies when `max_verifiers` limits execution.

## `sources/virtualization-containers/containerd/docs/managed-opt.md`
- **Purpose:** Describes managed `/opt/containerd` mechanism for distributing runtime/shim binaries via images.
- **Important symbols/config:** Plugin `[plugins."io.containerd.internal.v1.opt"] path=...`; client `Install`; options `WithInstallLibs`, `WithInstallReplace`; CLI `ctr install`.
- **Dependencies:** Containerd internal opt service, image contents/layout (`/bin` default), runtime-v2 shim ecosystem.
- **Integration role:** Operational packaging channel for runtime dependencies without manual host provisioning.
- **Risks:** Replacing host binaries/libraries can be high-impact; image trust/supply-chain concerns; dynamic-lib installs increase fragility.
- **Study notes:** Intended images should be minimal and preferably static binaries; useful for bootstrapping missing runtime executables.

