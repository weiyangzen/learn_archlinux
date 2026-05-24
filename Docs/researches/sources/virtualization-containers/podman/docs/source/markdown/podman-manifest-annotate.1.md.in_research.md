# Research: sources/virtualization-containers/podman/docs/source/markdown/podman-manifest-annotate.1.md.in

Source group: `group-034622-9bb5e80fb4d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-image.unit.5.md.in`
- Purpose: Quadlet `.image` unit spec for generating systemd pull services (`podman image pull`) at boot/reload.
- Key symbols: `[Image]` keys like `Image=`, `ImageTag=`, `Policy=`, `Retry=`, `TLSVerify=`, `AuthFile=`, `PodmanArgs=`.
- Dependencies/integration/risk: Parsed by `podman-system-generator`; consumed by `.container` `Image=` references; correctness risk around archive sources needing `ImageTag=` and fully-qualified image names.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-images.1.md.in`
- Purpose: CLI reference for listing local images.
- Key symbols: `--all`, `--digests`, `--filter`, `--format`, `--history`, `--sort`; rich Go template placeholders.
- Dependencies/integration/risk: Depends on local storage metadata and `storage.conf` (`additionalimagestores`); template field names and filter semantics are common scripting failure points.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-import.1.md`
- Purpose: Import filesystem tarball into a new image (`podman import`), distinct from `load`.
- Key symbols: `--change` Dockerfile-like directives, `--message`, `--arch/--os/--variant`, stdin/URL inputs.
- Dependencies/integration/risk: Complements `podman export`; does not preserve layered image history from `save`; filename `:` restriction and instruction syntax are key gotchas.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-info.1.md`
- Purpose: Host/runtime/storage/registry/build introspection.
- Key symbols: `--format` (`json` or Go template), top branches `.Host`, `.Store`, `.Registries`, `.Plugins`, `.Version`.
- Dependencies/integration/risk: Tied to runtime state and config files; note case differences between Go template fields and JSON output.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-init.1.md.in`
- Purpose: Pre-initialize containers without starting them (mounts/spec/network setup).
- Key symbols: `--all`, `--latest`.
- Dependencies/integration/risk: Mostly a debugging/inspection helper before `start/run`; remote client limitation on `--latest`.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-inspect.1.md.in`
- Purpose: Generic low-level inspector across artifact/container/image/volume/network/pod.
- Key symbols: `--type`, `--format`, `--size`, `--latest`; default resolution order when names collide.
- Dependencies/integration/risk: Bridges many object-specific inspect commands; ambiguity risk if same name exists in multiple object types.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-kill.1.md.in`
- Purpose: Send signal (default SIGKILL) to container main process(es).
- Key symbols: `--signal`, `--all`, `--cidfile`, `--latest`.
- Dependencies/integration/risk: Operationally paired with `stop`; signal choice impacts graceful shutdown behavior.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-kube-apply.1.md`
- Purpose: Deploy generated/provided Kubernetes YAML to a real cluster.
- Key symbols: `--file`, `--kubeconfig`, `--ns`, `--service`, `--ca-cert-file`.
- Dependencies/integration/risk: Uses kubeconfig and cluster auth/certs; distinct from local `kube play`; first-cluster kubeconfig selection note matters.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-kube-down.1.md.in`
- Purpose: Tear down pods/containers previously created via `kube play` from matching YAML.
- Key symbols: positional YAML/URL/stdin inputs, `--force` (volume cleanup).
- Dependencies/integration/risk: Requires unchanged source YAML (especially URLs) to match original deployment state; sequential multi-file processing mirrors `kube play`.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-kube-generate.1.md`
- Purpose: Generate Kubernetes YAML from Podman containers/pods/volumes.
- Key symbols: `--type` (`pod/deployment/daemonset/job`), `--service`, `--replicas`, `--podman-only`, `--filename`.
- Dependencies/integration/risk: Feed into `kube play`/cluster workflows; SELinux/rootless volume notes and restartPolicy constraints are critical compatibility points.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-kube-play.1.md.in`
- Purpose: Materialize pods/containers/volumes from Kubernetes YAML (local or URL), plus `--down/--replace`.
- Key symbols: `--build`, `--configmap`, `--network`, `--publish`, `--replace`, `--wait`, Podman-specific annotations.
- Dependencies/integration/risk: Core bridge between Kubernetes-style specs and Podman runtime; many Podman-only annotations/volume semantics can diverge from cluster behavior.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-kube.1.md`
- Purpose: Umbrella doc for `podman kube` subcommands.
- Key symbols: `apply`, `down`, `generate`, `play`.
- Dependencies/integration/risk: Clarifies scope: migration aid, not a `kubectl` replacement.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-kube.unit.5.md.in`
- Purpose: Quadlet `.kube` unit for systemd-managed `podman kube play` services.
- Key symbols: required `Yaml=`, plus `AutoUpdate=`, `SetWorkingDirectory=`, `ExitCodePropagation=`, `KubeDownForce=`.
- Dependencies/integration/risk: Generator-driven service creation; working-directory semantics and stop-time `kube down` behavior are key operational controls.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-load.1.md`
- Purpose: Load image archives into local storage (oci/docker archive; local client also dir formats).
- Key symbols: `--input`, `--quiet`.
- Dependencies/integration/risk: Complement of `save` (not `export`); remote clients require `--input`; temp-dir behavior via `TMPDIR`.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-login.1.md.in`
- Purpose: Authenticate to registry and persist credentials.
- Key symbols: `--username`, `--password`, `--password-stdin`, `--authfile`, `--secret`, `--get-login`, `--tls-verify`.
- Dependencies/integration/risk: Credential search/write order (`XDG_RUNTIME_DIR` then Docker config); default auth path is ephemeral unless overridden.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-logout.1.md.in`
- Purpose: Remove registry credentials from auth store.
- Key symbols: `--all`, `--authfile`, `--compat-auth-file`.
- Dependencies/integration/risk: Uses same auth file conventions as login; registry default fallback from `registries.search`.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-logs.1.md.in`
- Purpose: Retrieve container logs (snapshot or streaming with follow).
- Key symbols: `--follow`, `--since`, `--until`, `--tail`, `--timestamps`, `--names`, `--latest`.
- Dependencies/integration/risk: Time-window filters rely on host time parsing; command is non-transactional versus concurrent container startup.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-machine-cp.1.md`
- Purpose: SCP-based copy between host and Podman VM.
- Key symbols: `src_path dest_path`, `--quiet`.
- Dependencies/integration/risk: Requires running machine and SSH path semantics; no VM-to-VM copy support.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-machine-info.1.md`
- Purpose: Show host-level machine subsystem info (not per-VM deep inspect).
- Key symbols: `--format` placeholders `.Host`, `.Version`.
- Dependencies/integration/risk: Rootless-only machine domain; `DefaultMachine` meaning is connection-context specific, not an arbitrary “settable default VM”.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-machine-init.1.md.in`
- Purpose: Create VM for Podman on non-Linux hosts (optional on Linux).
- Key symbols: sizing (`--cpus/--memory/--disk-size/--swap`), provisioning (`--image`, `--ignition-path`, `--playbook`), mode (`--rootful`, `--provider`, `--volume`, `--usb`).
- Dependencies/integration/risk: Provider/OS-specific behavior (FCOS vs WSL), version skew warnings, volume destination restrictions, and rootless-only constraints.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-machine-inspect.1.md`
- Purpose: Detailed per-machine metadata inspection.
- Key symbols: template fields for `.Resources`, `.ConnectionInfo`, `.SSHConfig`, `.State`, `.Rootful`, `.UserModeNetworking`, `.Rosetta`.
- Dependencies/integration/risk: Used for automation/health checks; field interpretation differs from `machine info`.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-machine-list.1.md.in`
- Purpose: Tabular/JSON inventory of managed VMs.
- Key symbols: `--format`, `--quiet`, `--noheading`; fields for resource and runtime state.
- Dependencies/integration/risk: Behavior tied to `$XDG_CONFIG_HOME` location; changing env var during runtime can cause inconsistency.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-machine-os-apply.1.md`
- Purpose: Rebase machine OS to a specified OCI image (`bootc switch` path).
- Key symbols: URI transport forms (`registry`, `containers-storage`, `oci`, `oci-archive`), `--restart`.
- Dependencies/integration/risk: Not supported for WSL images; host/client vs VM server version skew risk is explicit.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-machine-os-upgrade.1.md`
- Purpose: Automated machine OS upgrade policy based on client/machine semantic versions and digest checks.
- Key symbols: `--dry-run`, `--format json` (implies dry-run), `--restart`.
- Dependencies/integration/risk: Requires running VM and registry access for in-band checks; downgrade path intentionally blocked.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-machine-os.1.md`
- Purpose: Parent command for machine OS management.
- Key symbols: `apply`, `upgrade`.
- Dependencies/integration/risk: Navigation doc; directs users to choose controlled upgrade vs explicit custom rebase.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-machine-reset.1.md`
- Purpose: Global destructive reset of all Podman machines and machine data.
- Key symbols: `--force`.
- Dependencies/integration/risk: Deletes disks/cache/config for all machines; high-impact recovery/cleanup command.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-machine-rm.1.md`
- Purpose: Remove one VM plus related artifacts/connections.
- Key symbols: `--force`, `--save-ignition`, `--save-image`.
- Dependencies/integration/risk: Defaults to `podman-machine-default`; optional retention flags influence cleanup completeness.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-machine-set.1.md.in`
- Purpose: Mutate machine settings post-creation.
- Key symbols: resource knobs, `--rootful`, `--usb`, `--user-mode-networking`, `--import-native-ca`.
- Dependencies/integration/risk: Mostly QEMU-only for hardware/resource settings; `--rootful` toggles default remote socket view, which can “hide” previous data context.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-machine-ssh.1.md`
- Purpose: SSH into VM interactively or run one command.
- Key symbols: optional machine name and command args, `--username`; documented exit-code mapping (125/126/127 passthrough model).
- Dependencies/integration/risk: Rootless-only environment; exit code semantics are important for automation scripts.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-machine-start.1.md.in`
- Purpose: Start a managed VM (single active VM constraint documented).
- Key symbols: `--no-info`, `--quiet`, `--update-connection`.
- Dependencies/integration/risk: Connection/socket forwarding details affect Docker-compatible client integration.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-machine-stop.1.md`
- Purpose: Stop a managed VM.
- Key symbols: positional machine name.
- Dependencies/integration/risk: Simple lifecycle partner to `start`; rootless-only caveat still applies.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-machine.1.md`
- Purpose: Top-level machine command index and platform-provider matrix.
- Key symbols: subcommands `cp/info/init/inspect/list/os/reset/rm/set/ssh/start/stop`; provider table (qemu/libkrun/applehv/wsl/hyperv).
- Dependencies/integration/risk: Central conceptual boundary for VM-backed Podman workflows.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-manifest-add.1.md.in`
- Purpose: Add image(s) or artifact manifests into manifest list/index.
- Key symbols: `--all`, `--arch/--os/--variant`, artifact suite (`--artifact*`, `--artifact-type`, `--artifact-subject`), auth/tls flags, transport matrix.
- Dependencies/integration/risk: Multi-transport behavior and artifact media-type choices are interoperability-sensitive.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-manifest-annotate.1.md.in`
- Purpose: Set/update per-entry or index-level metadata annotations and platform fields.
- Key symbols: `--annotation`, `--index`, `--subject`, `--arch`, `--os`, `--os-features`, `--variant`.
- Dependencies/integration/risk: Mis-scoping annotation target (`--index` vs entry) can produce incorrect published metadata.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-manifest-create.1.md.in`
- Purpose: Create new local manifest list/index, optionally seeded from images.
- Key symbols: `--all`, `--amend`, `--annotation`, `--tls-verify`.
- Dependencies/integration/risk: `--amend` semantics matter for idempotent scripts.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-manifest-exists.1.md`
- Purpose: Existence probe with exit-code contract.
- Key symbols: exit codes `0` exists, `1` missing, `125` error.
- Dependencies/integration/risk: Useful for shell guards; no output-focused semantics.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-manifest-inspect.1.md.in`
- Purpose: Show manifest list/index JSON.
- Key symbols: auth/tls options.
- Dependencies/integration/risk: Baseline inspection tool for verification prior to push/signing.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-manifest-push.1.md.in`
- Purpose: Push list/index to destination transport and optionally push contents.
- Key symbols: `--all` (default true), `--format`, compression controls (`--compression-format`, `--add-compression`, `--force-compression`), signing options, `--rm`.
- Dependencies/integration/risk: Compression/signature options affect compatibility and reproducibility; remote clients support only docker transport.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-manifest-remove.1.md`
- Purpose: Remove one digest entry from a local list/index.
- Key symbols: positional `list digest`.
- Dependencies/integration/risk: Fine-grained edit step before re-push.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-manifest-rm.1.md`
- Purpose: Remove whole manifest lists/indexes from local storage.
- Key symbols: `--ignore`.
- Dependencies/integration/risk: Local cleanup counterpart to `manifest push`.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-manifest.1.md`
- Purpose: Parent command doc for multi-arch list/index workflows.
- Key symbols: `add/annotate/create/exists/inspect/push/remove/rm` and multi-arch build/assembly examples.
- Dependencies/integration/risk: Highlights critical `push --all` behavior and argument ordering for `add`.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-mount.1.md.in`
- Purpose: Mount container rootfs on host path.
- Key symbols: `--all`, `--format json`, `--latest`, `--no-trunc`.
- Dependencies/integration/risk: Rootless limitations (VFS unless `podman unshare`); exposes storage-level paths.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-network-connect.1.md`
- Purpose: Attach container to additional network.
- Key symbols: `--alias`, `--ip`, `--ip6`, `--mac-address`.
- Dependencies/integration/risk: DNS alias usefulness depends on network DNS enablement.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-network-create.1.md.in`
- Purpose: Create network definitions (bridge/macvlan/ipvlan etc.).
- Key symbols: subnet/gateway/ip-range/ipam/dns/internal/driver/interface/route/opt/ignore.
- Dependencies/integration/risk: Backend and driver capabilities differ (e.g., netavark-only static route); existing-name `--ignore` is non-mutating.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-network-disconnect.1.md`
- Purpose: Detach container from network.
- Key symbols: `--force`.
- Dependencies/integration/risk: Removing all networks effectively produces `--network=none` behavior.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-network-exists.1.md`
- Purpose: Existence check by name or ID with exit-code semantics.
- Key symbols: `0/1/125` exit statuses.
- Dependencies/integration/risk: Script-friendly guard command.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-network-inspect.1.md`
- Purpose: Full network config inspection in JSON/template form.
- Key symbols: placeholders for DNS, subnets, routes, options, attached containers.
- Dependencies/integration/risk: Primary introspection source for automation/debug of network behavior.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-network-ls.1.md.in`
- Purpose: Summarize existing networks.
- Key symbols: `--filter`, `--format`, `--no-trunc`, `--noheading`, `--quiet`.
- Dependencies/integration/risk: Pairs with `inspect` for detail drilling; filter correctness important in scripts.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-network-prune.1.md`
- Purpose: Remove unused networks (excluding default `podman`).
- Key symbols: `--filter label|until`, `--force`.
- Dependencies/integration/risk: “Unused” includes not connected/configured; timestamp parsing and label negation syntax deserve attention.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-network-reload.1.md.in`
- Purpose: Re-apply network/firewall connectivity for containers after host firewall reloads.
- Key symbols: `--all`, `--latest`.
- Dependencies/integration/risk: Rootful firewall-dependent scenarios; operational recovery command after `firewall-cmd --reload`.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-network-rm.1.md`
- Purpose: Remove network(s), optionally force-remove dependent containers.
- Key symbols: `--force`, `--time`; exit status mapping (`0/1/2/125`).
- Dependencies/integration/risk: High-impact with `--force` since running containers can be stopped/removed.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-network-update.1.md`
- Purpose: Mutate existing network DNS resolver list.
- Key symbols: `--dns-add`, `--dns-drop`.
- Dependencies/integration/risk: Limited scope and netavark-only support.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-network.1.md`
- Purpose: Top-level network command doc and subnet behavior notes.
- Key symbols: command index plus default subnet pools and rootless pasta notes.
- Dependencies/integration/risk: Central source for default network/subnet allocation behavior and `containers.conf` tunables.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-network.unit.5.md.in`
- Purpose: Quadlet `.network` unit to pre-create/manage Podman networks via systemd.
- Key symbols: `NetworkName`, `NetworkDeleteOnStop`, plus create options (`Subnet`, `Gateway`, `Driver`, `IPAMDriver`, etc.).
- Dependencies/integration/risk: Generator-based one-shot creation; updates are not in-place (must delete/recreate network).

## `sources/virtualization-containers/podman/docs/source/markdown/podman-pause.1.md.in`
- Purpose: Pause container processes.
- Key symbols: `--all`, `--cidfile`, `--filter`, `--latest`.
- Dependencies/integration/risk: Runtime state operation; remote limitation on `--latest`.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-pod-clone.1.md.in`
- Purpose: Copy pod config and containers into a new pod with optional overrides.
- Key symbols: broad resource/security/network flags, `--name`, `--destroy`, `--start`.
- Dependencies/integration/risk: Clone fidelity depends on stored original config; `--destroy` is disruptive to source pod lifecycle.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-pod-create.1.md.in`
- Purpose: Create empty pod with shared namespace/resource/network policy for future containers.
- Key symbols: infra controls, `--share`, `--exit-policy`, resource limits, DNS/network/publication, id file/restart options.
- Dependencies/integration/risk: Foundational pod lifecycle command; pod-level vs container override semantics are important for predictable resource enforcement.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-pod-exists.1.md`
- Purpose: Check pod existence in local storage.
- Key symbols: ID/name input; `0/1/125` exits.
- Dependencies/integration/risk: Lightweight scripting primitive.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-pod-inspect.1.md.in`
- Purpose: Deep pod state/config inspection including member containers.
- Key symbols: extensive `--format` placeholders for cgroups/resources/namespaces/container list; `--latest`.
- Dependencies/integration/risk: Debugging and automation anchor for pod internals.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-pod-kill.1.md.in`
- Purpose: Signal each container’s main process within pod(s).
- Key symbols: `--all`, `--signal`, `--latest`.
- Dependencies/integration/risk: Pod-scoped analogue of `container kill`; signal choice impacts graceful exits.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-pod-logs.1.md.in`
- Purpose: Aggregate logs across containers in a pod, optionally filtered by container.
- Key symbols: `--container`, plus common log flags (`--follow`, `--since`, `--tail`, etc.).
- Dependencies/integration/risk: `--follow` does not auto-include newly added containers.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-pod-pause.1.md`
- Purpose: Pause all processes in all containers of pod(s).
- Key symbols: `--all`, `--latest`.
- Dependencies/integration/risk: Pod-level pause orchestration; remote limitation on latest.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-pod-prune.1.md`
- Purpose: Remove stopped pods and their containers.
- Key symbols: `--force` to include running pods.
- Dependencies/integration/risk: Bulk cleanup command with high destructive potential when forced.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-pod-ps.1.md.in`
- Purpose: List pods and optionally container-level details.
- Key symbols: `--ctr-ids`, `--ctr-names`, `--ctr-status`, `--filter`, `--format`, `--sort`, `--latest`, `--quiet`.
- Dependencies/integration/risk: Key observability command; many filters/status terms require precise use for automation.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-pod-restart.1.md`
- Purpose: Restart pods by restarting/starting member containers.
- Key symbols: `--all`, `--latest`.
- Dependencies/integration/risk: Partial failure handling: one pod failure does not block others.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-pod-rm.1.md.in`
- Purpose: Remove pod(s) and containers, with force/timeout/id-file support.
- Key symbols: `--all`, `--force`, `--ignore`, `--latest`, `--pod-id-file`, `--time`; exit code contract.
- Dependencies/integration/risk: Destructive cleanup semantics differ by container running/exited state.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-pod-start.1.md.in`
- Purpose: Start one or more pods (requires attached containers).
- Key symbols: `--all`, `--latest`, `--pod-id-file`.
- Dependencies/integration/risk: Basic lifecycle step; remote limitation on latest.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-pod-stats.1.md.in`
- Purpose: Stream or snapshot per-container resource stats within pods.
- Key symbols: `--all`, `--format`, `--latest`, `--no-stream`, `--no-reset`.
- Dependencies/integration/risk: Rootless support depends on cgroups v2; useful for live capacity/debug loops.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-pod-stop.1.md.in`
- Purpose: Stop containers in pod(s).
- Key symbols: `--all`, `--ignore`, `--latest`, `--pod-id-file`, `--time`.
- Dependencies/integration/risk: Timeout tuning matters for graceful shutdown in automation.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-pod-top.1.md.in`
- Purpose: Process listing for all containers in a pod using ps/AIX descriptors.
- Key symbols: optional format descriptors, `--latest`.
- Dependencies/integration/risk: Extends `ps`-style output with container-specific fields (seccomp/caps), useful for runtime audits.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-pod-unpause.1.md`
- Purpose: Resume paused pod processes.
- Key symbols: `--all`, `--latest`.
- Dependencies/integration/risk: Paired directly with `pod pause`; remote latest limitation.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-pod.1.md`
- Purpose: Top-level pod command index.
- Key symbols: full pod lifecycle and observability subcommands.
- Dependencies/integration/risk: Navigation map for pod-oriented workflow composition.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-pod.unit.5.md.in`
- Purpose: Quadlet `.pod` unit for systemd-managed pod creation/service wiring.
- Key symbols: `PodName`, `ServiceName`, `ExitPolicy`, network/DNS/userns/maps/volumes/publish options.
- Dependencies/integration/risk: Systemd+Quadlet integration layer; name conflict constraints and default `ExitPolicy=stop` are behavior-critical.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-port.1.md.in`
- Purpose: Query container port mappings or resolve specific private port mapping.
- Key symbols: `--all`, optional `[private-port[/proto]]`, `--latest`.
- Dependencies/integration/risk: Read-only inspection helper often used in scripts and troubleshooting published ports.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-ps.1.md.in`
- Purpose: Primary container listing command (running by default, all with `-a`).
- Key symbols: `--all`, `--external`, `--filter`, `--format`, `--sort`, `--size`, `--pod`, `--watch`, `--sync`, `--latest/--last`.
- Dependencies/integration/risk: Core operational surface with many script-facing fields; external container visibility and sync behavior are major nuance points.

