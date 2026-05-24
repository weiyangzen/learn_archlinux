# Research: sources/virtualization-containers/podman/docs/source/markdown/options/health-startup-interval.md

Source group: `group-034626-52e8018d8b63`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/docs/source/markdown/options/README.md`
- Purpose/integration: Defines the shared-option include system for Podman man pages; option snippets are injected into `podman-*.md.in` via `@@option` and preprocessed by `hack/markdown-preprocess` during `make docs`.
- Key symbols/deps/risks/study: Jinja-like vars (`is_quadlet`), substitutions (`<<subcommand>>`, pod/container split text), and strict markdown fence restriction; main risk is broken rendered man pages if templating/fence rules are violated.

### `sources/virtualization-containers/podman/docs/source/markdown/options/add-host.md`
- Purpose/integration: Documents `--add-host` / `AddHost=` for container/pod `/etc/hosts` customization across build/run/create/pod/quadlet contexts.
- Key symbols/deps/risks/study: Supports multi-hostname mapping and `host-gateway`; depends on `containers.conf` (`host_containers_internal_ip`, `base_hosts_file`) and conflicts with `--no-hosts`/`no_hosts=true`; risk is DNS/host reachability surprises on VM-backed podman machine.

### `sources/virtualization-containers/podman/docs/source/markdown/options/all-tags.md`
- Purpose/integration: Describes `--all-tags` image pull behavior.
- Key symbols/deps/risks/study: Important caveat: unqualified names always resolve via `docker.io`, not search registries; risk is unexpected registry source and large pulls.

### `sources/virtualization-containers/podman/docs/source/markdown/options/annotation.container.md`
- Purpose/integration: Container/pod runtime annotation flag docs.
- Key symbols/deps/risks/study: Repeated `--annotation key=value` supported; risk is confusion vs image/manifest annotation options.

### `sources/virtualization-containers/podman/docs/source/markdown/options/annotation.image.md`
- Purpose/integration: Build-time image annotation docs.
- Key symbols/deps/risks/study: Repeated `--annotation` writes image metadata; Docker format drops this data, so portability risk across image formats.

### `sources/virtualization-containers/podman/docs/source/markdown/options/annotation.manifest.md`
- Purpose/integration: Manifest/artifact entry annotation docs.
- Key symbols/deps/risks/study: Scoped to manifest/artifact entry rather than container/image runtime; risk is wrong command-scope assumptions.

### `sources/virtualization-containers/podman/docs/source/markdown/options/arch.md`
- Purpose/integration: Pull/build architecture override docs.
- Key symbols/deps/risks/study: `--arch` affects image selection and later local lookup matching; risk is stale/mismatched local architecture behavior.

### `sources/virtualization-containers/podman/docs/source/markdown/options/attach.md`
- Purpose/integration: `--attach/-a` stream attachment for `create/run`.
- Key symbols/deps/risks/study: Per-stream attach (`stdin|stdout|stderr`) and foreground semantics; risk is scripting deadlocks/TTY expectation issues.

### `sources/virtualization-containers/podman/docs/source/markdown/options/authfile.md`
- Purpose/integration: Registry auth file location option used broadly across image operations.
- Key symbols/deps/risks/study: Defaults differ by OS; fallback to Docker config; env override via `REGISTRY_AUTH_FILE`; risk is credential source ambiguity.

### `sources/virtualization-containers/podman/docs/source/markdown/options/auto-update.md`
- Purpose/integration: Quadlet container auto-update policy docs.
- Key symbols/deps/risks/study: `registry` requires fully qualified reference; `local` compares local names; risk is non-updatable containers if created from image IDs.

### `sources/virtualization-containers/podman/docs/source/markdown/options/blkio-weight-device.md`
- Purpose/integration: Per-device blkio weight docs.
- Key symbols/deps/risks/study: `device:weight` format; study with cgroup support matrix for effective behavior.

### `sources/virtualization-containers/podman/docs/source/markdown/options/blkio-weight.md`
- Purpose/integration: Global blkio relative weight docs.
- Key symbols/deps/risks/study: Range 10–1000; unsupported on cgroups v1 rootless; risk is no-op expectations in unsupported envs.

### `sources/virtualization-containers/podman/docs/source/markdown/options/build-arg-file.md`
- Purpose/integration: File-based build arg ingestion for build/farm build.
- Key symbols/deps/risks/study: Merge order is file(s) first then CLI `--build-arg`, last value wins; risk is accidental override precedence.

### `sources/virtualization-containers/podman/docs/source/markdown/options/build-arg.md`
- Purpose/integration: Build-time variable interpolation docs.
- Key symbols/deps/risks/study: Affects Containerfile processing without persisting as runtime env in image config; risk is misunderstanding between ARG and ENV.

### `sources/virtualization-containers/podman/docs/source/markdown/options/build-context.md`
- Purpose/integration: Additional named build contexts for multi-source builds.
- Key symbols/deps/risks/study: Supports local dir, tar URL, container image sources; priority resolution (`--build-context` > stage alias > image name); risk is ambiguous name collisions.

### `sources/virtualization-containers/podman/docs/source/markdown/options/cache-from.md`
- Purpose/integration: Remote cache source repository for Buildah-backed builds.
- Key symbols/deps/risks/study: Effective only with `--layers`; integrates with `--cache-to`; risk is assuming cache use without layer caching enabled.

### `sources/virtualization-containers/podman/docs/source/markdown/options/cache-to.md`
- Purpose/integration: Remote cache destination repository.
- Key symbols/deps/risks/study: Writes cache images for reuse by `--cache-from`; requires `--layers`; risk is unnecessary push overhead if not consumed.

### `sources/virtualization-containers/podman/docs/source/markdown/options/cache-ttl.md`
- Purpose/integration: Build cache freshness limiter.
- Key symbols/deps/risks/study: Duration-based cache acceptance; `0` behaves like no-cache; risk is surprising rebuild cost when ttl too strict.

### `sources/virtualization-containers/podman/docs/source/markdown/options/cap-add.image.md`
- Purpose/integration: Build-time `RUN` capability expansion.
- Key symbols/deps/risks/study: Adds Linux caps during instruction execution; risk is over-privileged build steps.

### `sources/virtualization-containers/podman/docs/source/markdown/options/cap-add.md`
- Purpose/integration: Runtime capability addition docs.
- Key symbols/deps/risks/study: Security-focused warning on sensitive caps (`SYS_ADMIN`, etc.) and user namespace context; risk is breakout surface increase.

### `sources/virtualization-containers/podman/docs/source/markdown/options/cap-drop.image.md`
- Purpose/integration: Build-time capability drop during `RUN`.
- Key symbols/deps/risks/study: If also added, drop wins; default granted cap list documented; risk is build failures from missing permissions.

### `sources/virtualization-containers/podman/docs/source/markdown/options/cap-drop.md`
- Purpose/integration: Runtime capability reduction docs.
- Key symbols/deps/risks/study: Supports `all`; value is space-separated list; risk is command incompatibility if required caps removed.

### `sources/virtualization-containers/podman/docs/source/markdown/options/cert-dir.md`
- Purpose/integration: Custom registry cert directory docs.
- Key symbols/deps/risks/study: Depends on `containers-certs.d(5)` layout; not available for remote clients on Mac/Windows (except WSL2); risk is remote/local behavior mismatch.

### `sources/virtualization-containers/podman/docs/source/markdown/options/cgroup-conf.md`
- Purpose/integration: cgroup v2 file override docs for create/run.
- Key symbols/deps/risks/study: `KEY=VALUE` writes cgroup files (e.g., `memory.high`); risk is invalid keys causing runtime errors.

### `sources/virtualization-containers/podman/docs/source/markdown/options/cgroup-parent.md`
- Purpose/integration: Parent cgroup placement docs.
- Key symbols/deps/risks/study: Absolute/relative path handling and auto-create behavior; risk is hierarchy conflicts with existing cgroup policy.

### `sources/virtualization-containers/podman/docs/source/markdown/options/cgroupns.image.md`
- Purpose/integration: Build-time cgroup namespace mode for `RUN`.
- Key symbols/deps/risks/study: Values `""|private|host`; risk is host leakage when host mode used.

### `sources/virtualization-containers/podman/docs/source/markdown/options/cgroupns.md`
- Purpose/integration: Runtime cgroup namespace mode docs.
- Key symbols/deps/risks/study: Supports `host|container:|private|ns:` with cgroup v1/v2 default differences; risk is portability issues across hosts.

### `sources/virtualization-containers/podman/docs/source/markdown/options/cgroups.md`
- Purpose/integration: Container cgroup-creation mode docs, including Quadlet default differences.
- Key symbols/deps/risks/study: Modes `enabled|disabled|no-conmon|split` with explicit conflicts (`--cgroup-parent`, `--cgroupns`); risk is invalid option combinations.

### `sources/virtualization-containers/podman/docs/source/markdown/options/chrootdirs.md`
- Purpose/integration: Additional chroot-style managed-file mount points inside container.
- Key symbols/deps/risks/study: Comma-separated directories receiving Podman-managed files; risk is path correctness and maintenance complexity.

### `sources/virtualization-containers/podman/docs/source/markdown/options/cidfile.read.md`
- Purpose/integration: Read CID from file for lifecycle commands.
- Key symbols/deps/risks/study: Repeatable option for bulk targeting; risk is stale/missing cidfile inputs.

### `sources/virtualization-containers/podman/docs/source/markdown/options/cidfile.write.md`
- Purpose/integration: Write container ID to file for create/run.
- Key symbols/deps/risks/study: Cleanup behavior differs for detached remote run; risk is assuming file lifecycle invariants.

### `sources/virtualization-containers/podman/docs/source/markdown/options/color.md`
- Purpose/integration: Colored multiplexed logs output for container/pod logs.
- Key symbols/deps/risks/study: Pure presentation flag; risk is parser incompatibility in machine-readable log pipelines.

### `sources/virtualization-containers/podman/docs/source/markdown/options/compat-auth-file.md`
- Purpose/integration: Docker-compatible auth file update option for login/logout.
- Key symbols/deps/risks/study: Explicitly writes alternate path in Docker format; risk is split credential stores.

### `sources/virtualization-containers/podman/docs/source/markdown/options/compat-volumes.md`
- Purpose/integration: Build compatibility mode for VOLUME mutation semantics.
- Key symbols/deps/risks/study: Restores historical behavior (RUN writes under VOLUME reverted); risk is unexpected build output differences.

### `sources/virtualization-containers/podman/docs/source/markdown/options/compression-format.md`
- Purpose/integration: Push/manifest compression algorithm selection.
- Key symbols/deps/risks/study: `gzip|zstd|zstd:chunked`; `zstd:chunked` incompatible with encryption and downgraded; risk is interoperability surprises.

### `sources/virtualization-containers/podman/docs/source/markdown/options/compression-level.md`
- Purpose/integration: Compression level tuning.
- Key symbols/deps/risks/study: Algorithm-specific ranges/defaults (zstd 1–20, gzip 1–9); risk is size/time tradeoff misconfiguration.

### `sources/virtualization-containers/podman/docs/source/markdown/options/configmap.md`
- Purpose/integration: ConfigMap YAML injection for `kube play` and quadlet kube units.
- Key symbols/deps/risks/study: CLI supports multi-path/multi-doc ConfigMaps; remote unsupported; risk is non-ConfigMap docs in input files.

### `sources/virtualization-containers/podman/docs/source/markdown/options/conmon-pidfile.md`
- Purpose/integration: Writes conmon PID for systemd integration.
- Key symbols/deps/risks/study: Required for external supervisors to track conmon; remote client limitations apply.

### `sources/virtualization-containers/podman/docs/source/markdown/options/cpp-flag.md`
- Purpose/integration: Extra flags for preprocessing `.in` Containerfiles with `cpp(1)`.
- Key symbols/deps/risks/study: Can also use `BUILDAH_CPPFLAGS`; risk is macro/conditional side effects from aggressive flags.

### `sources/virtualization-containers/podman/docs/source/markdown/options/cpu-period.md`
- Purpose/integration: CFS period control for CPU throttling.
- Key symbols/deps/risks/study: Microseconds, default 100000; rootless/cgroup constraints documented; risk is ineffective limits on unsupported setups.

### `sources/virtualization-containers/podman/docs/source/markdown/options/cpu-quota.md`
- Purpose/integration: CFS quota limiter.
- Key symbols/deps/risks/study: Interacts with `--cpu-period`; same rootless support caveat; risk is throttling misinterpretation.

### `sources/virtualization-containers/podman/docs/source/markdown/options/cpu-rt-period.md`
- Purpose/integration: RT scheduler period limit docs.
- Key symbols/deps/risks/study: Only on cgroups v1 rootful; risk is no-op/unsupported on modern cgroup v2 hosts.

### `sources/virtualization-containers/podman/docs/source/markdown/options/cpu-rt-runtime.md`
- Purpose/integration: RT runtime quota docs.
- Key symbols/deps/risks/study: Sum of runtimes bounded by parent cgroup budget; cgroups v1 rootful only.

### `sources/virtualization-containers/podman/docs/source/markdown/options/cpu-shares.md`
- Purpose/integration: Relative CPU weighting docs.
- Key symbols/deps/risks/study: Detailed proportional examples; only meaningful under contention; unsupported on cgroups v1 rootless.

### `sources/virtualization-containers/podman/docs/source/markdown/options/cpus.container.md`
- Purpose/integration: Shorthand CPU count limiter for runtime/update.
- Key symbols/deps/risks/study: Expands to period+quota and conflicts with explicit period/quota; unsupported on cgroups v1 rootless.

### `sources/virtualization-containers/podman/docs/source/markdown/options/cpuset-cpus.md`
- Purpose/integration: CPU affinity selection docs.
- Key symbols/deps/risks/study: List/range syntax; rootless limits caveat; risk is host topology mismatch.

### `sources/virtualization-containers/podman/docs/source/markdown/options/cpuset-mems.md`
- Purpose/integration: NUMA memory node affinity docs.
- Key symbols/deps/risks/study: Effective only on NUMA systems; unsupported on cgroups v1 rootless.

### `sources/virtualization-containers/podman/docs/source/markdown/options/created-annotation.md`
- Purpose/integration: Toggle auto-created OCI created annotation.
- Key symbols/deps/risks/study: Interacts with `--source-date-epoch`/`--timestamp`; Docker format drops it.

### `sources/virtualization-containers/podman/docs/source/markdown/options/creds.md`
- Purpose/integration: Inline registry credentials option.
- Key symbols/deps/risks/study: Prompting for missing fields; only for target registry (not mirrors/rewrites); risk is auth confusion with registries.conf rewrites.

### `sources/virtualization-containers/podman/docs/source/markdown/options/decryption-key.md`
- Purpose/integration: Image decryption key selection docs.
- Key symbols/deps/risks/study: Supports key[:passphrase], tries multiple keys; risk is passphrase handling exposure in CLI history.

### `sources/virtualization-containers/podman/docs/source/markdown/options/destroy.md`
- Purpose/integration: Clone workflow option to remove source container/pod post-clone.
- Key symbols/deps/risks/study: Destructive lifecycle flag; risk is accidental source deletion.

### `sources/virtualization-containers/podman/docs/source/markdown/options/detach-keys.md`
- Purpose/integration: Custom detach sequence docs.
- Key symbols/deps/risks/study: Supports ctrl combos and disabling; configurable in `containers.conf`; risk is usability mismatch with terminal bindings.

### `sources/virtualization-containers/podman/docs/source/markdown/options/device-cgroup-rule.md`
- Purpose/integration: Fine-grained device cgroup rule docs.
- Key symbols/deps/risks/study: Kernel format `type major:minor mode` with link to kernel docs; risk is over-broad device access.

### `sources/virtualization-containers/podman/docs/source/markdown/options/device-read-bps.md`
- Purpose/integration: Device read bandwidth throttle.
- Key symbols/deps/risks/study: Path:rate syntax, rootless caveat; risk is unsupported limits silently not applied depending platform.

### `sources/virtualization-containers/podman/docs/source/markdown/options/device-read-iops.md`
- Purpose/integration: Device read IOPS throttle.
- Key symbols/deps/risks/study: Same support caveats as other cgroup I/O controls.

### `sources/virtualization-containers/podman/docs/source/markdown/options/device-write-bps.md`
- Purpose/integration: Device write bandwidth throttle.
- Key symbols/deps/risks/study: Same cross-cgroup/rootless constraints.

### `sources/virtualization-containers/podman/docs/source/markdown/options/device-write-iops.md`
- Purpose/integration: Device write IOPS throttle.
- Key symbols/deps/risks/study: Same constraints and operational risk as read-iops.

### `sources/virtualization-containers/podman/docs/source/markdown/options/device.md`
- Purpose/integration: Host device passthrough docs for build/run/create/pod contexts.
- Key symbols/deps/risks/study: `host[:container][:rwm]`, symlink resolution, rootless bind-mount behavior, SELinux boolean `container_use_devices`; risk is privilege escalation and SELinux denials.

### `sources/virtualization-containers/podman/docs/source/markdown/options/digestfile.md`
- Purpose/integration: Output resulting image digest to file after push/copy.
- Key symbols/deps/risks/study: Useful for supply-chain pipelines; risk is stale file consumption.

### `sources/virtualization-containers/podman/docs/source/markdown/options/dir-compress.md`
- Purpose/integration: Directory transport compression control for push/save.
- Key symbols/deps/risks/study: Compresses tarball layers for `dir`; risk is extra CPU vs storage tradeoff.

### `sources/virtualization-containers/podman/docs/source/markdown/options/disable-compression.md`
- Purpose/integration: Build layer compression disable (default true behavior).
- Key symbols/deps/risks/study: Can force compression with explicit false; risk is misunderstanding inverted semantics.

### `sources/virtualization-containers/podman/docs/source/markdown/options/disable-content-trust.md`
- Purpose/integration: Docker-compat no-op option docs.
- Key symbols/deps/risks/study: Explicitly unsupported/NOOP in Podman; risk is false sense of trust-policy control.

### `sources/virtualization-containers/podman/docs/source/markdown/options/disable-dns.md`
- Purpose/integration: Network-level DNS plugin disable flag.
- Key symbols/deps/risks/study: Bridge-driver-only effect; risk is losing container name resolution unexpectedly.

### `sources/virtualization-containers/podman/docs/source/markdown/options/dns-option.container.md`
- Purpose/integration: Runtime DNS resolver options.
- Key symbols/deps/risks/study: Invalid with `network=none` or `container:`; risk is invalid combination failures.

### `sources/virtualization-containers/podman/docs/source/markdown/options/dns-option.image.md`
- Purpose/integration: Build-time DNS option for `RUN` steps.
- Key symbols/deps/risks/study: Isolated to build network context.

### `sources/virtualization-containers/podman/docs/source/markdown/options/dns-search.container.md`
- Purpose/integration: Runtime DNS search domain controls.
- Key symbols/deps/risks/study: `.` removes search domain; same network-mode invalid combos apply.

### `sources/virtualization-containers/podman/docs/source/markdown/options/dns-search.image.md`
- Purpose/integration: Build-time DNS search domain settings.
- Key symbols/deps/risks/study: Applies only during build execution.

### `sources/virtualization-containers/podman/docs/source/markdown/options/dns.md`
- Purpose/integration: Custom DNS server docs for build/container/network contexts.
- Key symbols/deps/risks/study: Supports `none`; interaction with aardvark-dns and network dns_enabled forwarding; risk is expecting direct resolv.conf writes when network DNS proxy is active.

### `sources/virtualization-containers/podman/docs/source/markdown/options/driver.md`
- Purpose/integration: Network driver selection and plugin model docs.
- Key symbols/deps/risks/study: `bridge|macvlan|ipvlan` plus netavark plugins via `netavark_plugin_dirs`; rootless limitations and port-forwarding constraints; risk is choosing unsupported forwarding behavior.

### `sources/virtualization-containers/podman/docs/source/markdown/options/entrypoint.md`
- Purpose/integration: ENTRYPOINT override docs.
- Key symbols/deps/risks/study: Accepts command string or JSON array; interacts with CMD/args semantics; risk is quoting/JSON parsing mistakes.

### `sources/virtualization-containers/podman/docs/source/markdown/options/env-file.md`
- Purpose/integration: File-based env var injection.
- Key symbols/deps/risks/study: Line-delimited parser; study precedence with `--env`, `--env-host`, and image envs.

### `sources/virtualization-containers/podman/docs/source/markdown/options/env-host.md`
- Purpose/integration: Host environment passthrough flag.
- Key symbols/deps/risks/study: Not available for remote client variants; risk is leaking host secrets into containers.

### `sources/virtualization-containers/podman/docs/source/markdown/options/env-merge.md`
- Purpose/integration: Merge-transform existing image envs.
- Key symbols/deps/risks/study: Template-like `${var}` substitution, empty fallback behavior documented; risk is accidental malformed values.

### `sources/virtualization-containers/podman/docs/source/markdown/options/env.image.md`
- Purpose/integration: Build-time final-image env setting.
- Key symbols/deps/risks/study: Host value import when value omitted; can remove via `--unsetenv`; risk is unintended host-dependent builds.

### `sources/virtualization-containers/podman/docs/source/markdown/options/env.md`
- Purpose/integration: Core runtime/build env var option.
- Key symbols/deps/risks/study: Supports host lookup and prefix expansion with trailing `*`; risk is broad variable injection.

### `sources/virtualization-containers/podman/docs/source/markdown/options/env.update.md`
- Purpose/integration: `podman update` env mutation docs.
- Key symbols/deps/risks/study: Takes effect on next start for main process; risk is expecting immediate live-process update.

### `sources/virtualization-containers/podman/docs/source/markdown/options/exec.md`
- Purpose/integration: Quadlet `Exec=` argument append semantics.
- Key symbols/deps/risks/study: Systemd-style command-line parsing; interacts with image ENTRYPOINT/CMD like Kubernetes args; risk is confusion with systemd `ExecStart=` semantics.

### `sources/virtualization-containers/podman/docs/source/markdown/options/expose.md`
- Purpose/integration: Port exposure metadata option docs.
- Key symbols/deps/risks/study: No forwarding effect unless publish-all used; risk is assuming reachability without `-p/-P`.

### `sources/virtualization-containers/podman/docs/source/markdown/options/farm.md`
- Purpose/integration: Selects farm name for `podman farm build`.
- Key symbols/deps/risks/study: Simple selector; dependency on farm configuration existing.

### `sources/virtualization-containers/podman/docs/source/markdown/options/features.md`
- Purpose/integration: Manifest feature requirement annotation.
- Key symbols/deps/risks/study: Rarely used compatibility metadata; risk is over-constraining consumers.

### `sources/virtualization-containers/podman/docs/source/markdown/options/file.md`
- Purpose/integration: Containerfile source selection docs (`-f`/`File=`).
- Key symbols/deps/risks/study: Multi-file FROM handling, stdin `-`, context inference, quadlet working-directory caveats; risk is invalid context resolution.

### `sources/virtualization-containers/podman/docs/source/markdown/options/filter.container.md`
- Purpose/integration: Standard container list/action filters.
- Key symbols/deps/risks/study: Inclusive/exclusive behavior by key (`label` exception), rich key table including `should-start-on-boot`; risk is misunderstanding boolean logic across repeated filters.

### `sources/virtualization-containers/podman/docs/source/markdown/options/filter.events.md`
- Purpose/integration: Event stream filtering docs.
- Key symbols/deps/risks/study: `filter=value` format across container/image/pod/type/etc.; risk is missing events due to narrow filter criteria.

### `sources/virtualization-containers/podman/docs/source/markdown/options/filter.images.md`
- Purpose/integration: Image listing filters.
- Key symbols/deps/risks/study: Detailed accepted formats for `before/after/until/reference/label`; risk is regex/time-format parsing mistakes.

### `sources/virtualization-containers/podman/docs/source/markdown/options/filter.network-ls.md`
- Purpose/integration: Network listing filters.
- Key symbols/deps/risks/study: Supports driver/id/label/name/until/dangling; risk is timestamp interpretation relative to local machine.

### `sources/virtualization-containers/podman/docs/source/markdown/options/filter.network-prune.md`
- Purpose/integration: Network prune filter controls.
- Key symbols/deps/risks/study: Label and until-based prune scoping; risk is destructive over-prune with broad filters.

### `sources/virtualization-containers/podman/docs/source/markdown/options/filter.pod-ps.md`
- Purpose/integration: Pod listing filter docs.
- Key symbols/deps/risks/study: Container-level and pod-level filters with regex/time support; risk is ambiguous label filter wording (mentions “remove containers”) in list context.

### `sources/virtualization-containers/podman/docs/source/markdown/options/filter.quadlet-list.md`
- Purpose/integration: Quadlet list filtering.
- Key symbols/deps/risks/study: Minimal supported key set (`name`); risk is expecting richer status filters than documented.

### `sources/virtualization-containers/podman/docs/source/markdown/options/filter.search.md`
- Purpose/integration: Registry search filter docs.
- Key symbols/deps/risks/study: Supports `stars`, `is-automated`, `is-official`; risk is backend-dependent availability/meaning.

### `sources/virtualization-containers/podman/docs/source/markdown/options/filter.secret-ls.md`
- Purpose/integration: Secret listing filter docs.
- Key symbols/deps/risks/study: Name regex and full/partial ID matching; risk is accidental disclosure if filters too broad.

### `sources/virtualization-containers/podman/docs/source/markdown/options/filter.volume-ls.md`
- Purpose/integration: Volume list filter semantics.
- Key symbols/deps/risks/study: Inclusive/exclusive logic and rich filter keys; risk is mistaken understanding of `label` exclusivity rules.

### `sources/virtualization-containers/podman/docs/source/markdown/options/filter.volume-prune.md`
- Purpose/integration: Volume prune filter controls.
- Key symbols/deps/risks/study: `all`, `anonymous`, `label`, `until`, `after/since`; risk is unintended deletion scope in cleanup automation.

### `sources/virtualization-containers/podman/docs/source/markdown/options/follow.md`
- Purpose/integration: Streaming logs follow mode.
- Key symbols/deps/risks/study: Race warning when container/pod removed during follow; risk is missing terminal log lines.

### `sources/virtualization-containers/podman/docs/source/markdown/options/force-compression.md`
- Purpose/integration: Push behavior when destination already has differing compression variant.
- Key symbols/deps/risks/study: Defaults depend on explicit `--compression-format`; risk is duplicate variant storage or unexpected override.

### `sources/virtualization-containers/podman/docs/source/markdown/options/force-rm.md`
- Purpose/integration: Build cleanup on failure.
- Key symbols/deps/risks/study: Always removes intermediate containers; useful for clean CI, but reduces post-failure debug artifacts.

### `sources/virtualization-containers/podman/docs/source/markdown/options/force.kube-down.md`
- Purpose/integration: `kube down` force-removal scope.
- Key symbols/deps/risks/study: Includes volumes/resources; risk is destructive data loss.

### `sources/virtualization-containers/podman/docs/source/markdown/options/format.md`
- Purpose/integration: Build output image format selector.
- Key symbols/deps/risks/study: `oci` vs `docker`, env override `BUILDAH_FORMAT`; risk is feature loss between formats.

### `sources/virtualization-containers/podman/docs/source/markdown/options/from.md`
- Purpose/integration: Override first `FROM` source.
- Key symbols/deps/risks/study: Remote transport caveat (paths resolve on server); risk is pulling from unintended location.

### `sources/virtualization-containers/podman/docs/source/markdown/options/gateway.md`
- Purpose/integration: Network create gateway assignment.
- Key symbols/deps/risks/study: Requires subnet and order alignment with subnet/ip-range; risk is misbound gateway due to argument-order mismatch.

### `sources/virtualization-containers/podman/docs/source/markdown/options/gidmap.container.md`
- Purpose/integration: Container-level GID mapping docs.
- Key symbols/deps/risks/study: Conflicts with `--userns`/`--subgidname` and pod attachment; depends on uidmap semantics; risk is invalid combination errors.

### `sources/virtualization-containers/podman/docs/source/markdown/options/gidmap.pod.md`
- Purpose/integration: Pod-level GID map for all containers.
- Key symbols/deps/risks/study: Repeatable ranges; conflicts with `--userns`; risk is namespace complexity across pod workloads.

### `sources/virtualization-containers/podman/docs/source/markdown/options/global-args.md`
- Purpose/integration: Quadlet generator escape hatch for global podman args.
- Key symbols/deps/risks/study: Multiple entries allowed, space-separated escaped args; risk is generator-unaware side effects.

### `sources/virtualization-containers/podman/docs/source/markdown/options/gpus.md`
- Purpose/integration: GPU enablement option docs.
- Key symbols/deps/risks/study: Supports `all` or vendor identifiers; NVIDIA preference when mixed vendors unless CDI via `--device`; risk is wrong GPU vendor selection.

### `sources/virtualization-containers/podman/docs/source/markdown/options/group-add.md`
- Purpose/integration: Supplementary group assignment.
- Key symbols/deps/risks/study: Special `keep-groups` (crun-only, exclusive, remote limitations); risk is permission escalation or incompatibility on non-crun runtimes.

### `sources/virtualization-containers/podman/docs/source/markdown/options/group-entry.md`
- Purpose/integration: `/etc/group` template entry customization.
- Key symbols/deps/risks/study: Runtime substitution vars `$GROUPNAME/$GID/$USERLIST`; risk is malformed group entries affecting app auth logic.

### `sources/virtualization-containers/podman/docs/source/markdown/options/health-cmd.md`
- Purpose/integration: Primary healthcheck command config.
- Key symbols/deps/risks/study: `none` disables, JSON array or shell command parsing, required for other health flags; risk is shell quoting and false negatives.

### `sources/virtualization-containers/podman/docs/source/markdown/options/health-interval.md`
- Purpose/integration: Healthcheck period config.
- Key symbols/deps/risks/study: `disable` stops timer; overwrites image config; risk is silent disabled monitoring.

### `sources/virtualization-containers/podman/docs/source/markdown/options/health-log-destination.md`
- Purpose/integration: Healthcheck log sink selection.
- Key symbols/deps/risks/study: `local|directory|events_logger`; affects observability and storage behavior.

### `sources/virtualization-containers/podman/docs/source/markdown/options/health-max-log-count.md`
- Purpose/integration: Healthcheck log retention by attempt count.
- Key symbols/deps/risks/study: `0` = infinite; risk is unbounded logs if misused.

### `sources/virtualization-containers/podman/docs/source/markdown/options/health-max-log-size.md`
- Purpose/integration: Per-entry health log size cap.
- Key symbols/deps/risks/study: `0` = unlimited; risk is large state growth.

### `sources/virtualization-containers/podman/docs/source/markdown/options/health-on-failure.md`
- Purpose/integration: Action on unhealthy transition.
- Key symbols/deps/risks/study: `none|kill|restart|stop`; warns against mixing `restart` with `--restart`; risk is restart loops/conflicting supervisors.

### `sources/virtualization-containers/podman/docs/source/markdown/options/health-retries.md`
- Purpose/integration: Retry threshold before unhealthy status.
- Key symbols/deps/risks/study: Default 3; overrides image setting; risk is too-sensitive or too-lenient liveness behavior.

### `sources/virtualization-containers/podman/docs/source/markdown/options/health-start-period.md`
- Purpose/integration: Initial grace period for health state transitions.
- Key symbols/deps/risks/study: Detailed starting/healthy/unhealthy transitions with interval coupling; risk is delayed failure detection.

### `sources/virtualization-containers/podman/docs/source/markdown/options/health-startup-cmd.md`
- Purpose/integration: Startup healthcheck gate before regular healthcheck.
- Key symbols/deps/risks/study: Requires regular healthcheck configured; can trigger restarts on repeated startup failures.

### `sources/virtualization-containers/podman/docs/source/markdown/options/health-startup-interval.md`
- Purpose/integration: Startup healthcheck interval.
- Key symbols/deps/risks/study: `disable` supported; default 30s.

### `sources/virtualization-containers/podman/docs/source/markdown/options/health-startup-retries.md`
- Purpose/integration: Startup-health retry count before restart.
- Key symbols/deps/risks/study: `0` disables restart-on-startup-failure behavior.

### `sources/virtualization-containers/podman/docs/source/markdown/options/health-startup-success.md`
- Purpose/integration: Number of successful startup checks before normal checks begin.
- Key symbols/deps/risks/study: Default 0 means first success promotes.

### `sources/virtualization-containers/podman/docs/source/markdown/options/health-startup-timeout.md`
- Purpose/integration: Per-startup-check execution timeout.
- Key symbols/deps/risks/study: Time-format value, default 30s; risk is premature failures for slow init paths.

### `sources/virtualization-containers/podman/docs/source/markdown/options/health-timeout.md`
- Purpose/integration: Regular healthcheck timeout.
- Key symbols/deps/risks/study: Timeout counts as failure and sends `SIGKILL`; overrides image config.

### `sources/virtualization-containers/podman/docs/source/markdown/options/help.md`
- Purpose/integration: Standard help flag snippet for build/farm build.
- Key symbols/deps/risks/study: Simple shared doc fragment.

### `sources/virtualization-containers/podman/docs/source/markdown/options/hooks-dir.md`
- Purpose/integration: OCI hook directory injection for Buildah build containers.
- Key symbols/deps/risks/study: Multi-path precedence, default-root dirs deprecated, schema support notes; risk is unexpected hook execution from implicit defaults.

### `sources/virtualization-containers/podman/docs/source/markdown/options/hostname.container.md`
- Purpose/integration: Container hostname option.
- Key symbols/deps/risks/study: Requires private UTS; pod shared UTS can override; also writes `/etc/hosts`; risk is mismatch with pod-level hostname.

### `sources/virtualization-containers/podman/docs/source/markdown/options/hostname.pod.md`
- Purpose/integration: Pod-wide hostname setting.
- Key symbols/deps/risks/study: Applied across containers and `/etc/hosts`; risk is conflict with container-specific expectations.

### `sources/virtualization-containers/podman/docs/source/markdown/options/hosts-file.md`
- Purpose/integration: Base `/etc/hosts` source selection.
- Key symbols/deps/risks/study: Supports absolute file, `none`, `image`, or config default; risk is missing required host entries.

### `sources/virtualization-containers/podman/docs/source/markdown/options/hostuser.md`
- Purpose/integration: Inject host user account into container `/etc/passwd`.
- Key symbols/deps/risks/study: Requires host user/UID existence; risk is identity leakage or mismatch.

### `sources/virtualization-containers/podman/docs/source/markdown/options/http-proxy.md`
- Purpose/integration: Proxy env passthrough control.
- Key symbols/deps/risks/study: Defaults true; remote mode uses server env; risk is unexpected proxy inheritance unless explicitly disabled.

### `sources/virtualization-containers/podman/docs/source/markdown/options/identity-label.md`
- Purpose/integration: Build identity label emission toggle.
- Key symbols/deps/risks/study: Adds `io.buildah.version`; risk is metadata leakage in reproducibility-sensitive outputs.

### `sources/virtualization-containers/podman/docs/source/markdown/options/ignore.md`
- Purpose/integration: Ignore missing object errors for stop/rm workflows.
- Key symbols/deps/risks/study: Supports resilient ExecStop/systemd cleanup; risk is masking real targeting bugs.

### `sources/virtualization-containers/podman/docs/source/markdown/options/ignorefile.md`
- Purpose/integration: Alternate `.containerignore` path.
- Key symbols/deps/risks/study: Impacts build context inclusion; risk is accidentally large/secret context.

### `sources/virtualization-containers/podman/docs/source/markdown/options/iidfile-raw.md`
- Purpose/integration: Write image ID without algo prefix.
- Key symbols/deps/risks/study: Invalid with multi-platform build (`--platform` repeated); risk is downstream parser assumptions.

### `sources/virtualization-containers/podman/docs/source/markdown/options/iidfile.md`
- Purpose/integration: Write image ID to file.
- Key symbols/deps/risks/study: Same multi-platform conflict as raw variant.

### `sources/virtualization-containers/podman/docs/source/markdown/options/image-volume.md`
- Purpose/integration: Built-in image volume handling strategy.
- Key symbols/deps/risks/study: Modes `bind|tmpfs|ignore`; risk is persistence assumptions mismatch.

### `sources/virtualization-containers/podman/docs/source/markdown/options/infra-command.md`
- Purpose/integration: Pod infra container command override.
- Key symbols/deps/risks/study: Default `/pause`; risk is pod lifecycle breakage with custom infra cmd.

### `sources/virtualization-containers/podman/docs/source/markdown/options/infra-conmon-pidfile.md`
- Purpose/integration: Infra conmon PID file for systemd supervision.
- Key symbols/deps/risks/study: Pod management observability hook.

### `sources/virtualization-containers/podman/docs/source/markdown/options/infra-name.md`
- Purpose/integration: Infra container naming control.
- Key symbols/deps/risks/study: Helps deterministic pod tooling.

### `sources/virtualization-containers/podman/docs/source/markdown/options/inherit-annotations.md`
- Purpose/integration: Build annotation inheritance toggle.
- Key symbols/deps/risks/study: Default true; may pair with disabling `--created-annotation`; risk is metadata drift from base images.

### `sources/virtualization-containers/podman/docs/source/markdown/options/inherit-labels.md`
- Purpose/integration: Build label inheritance toggle.
- Key symbols/deps/risks/study: Default true; risk is unintentional inherited labels in final artifact.

### `sources/virtualization-containers/podman/docs/source/markdown/options/init-path.md`
- Purpose/integration: Custom container-init binary path.
- Key symbols/deps/risks/study: Used with `--init`; risk is invalid binary path.

### `sources/virtualization-containers/podman/docs/source/markdown/options/init.md`
- Purpose/integration: Enable init process in container.
- Key symbols/deps/risks/study: Mounts at `/run/podman-init`; warns mounting over `/run` breaks exec; risk is signal/zombie handling issues if omitted.

### `sources/virtualization-containers/podman/docs/source/markdown/options/interactive.md`
- Purpose/integration: stdin availability control (`-i`) across create/exec/run/start.
- Key symbols/deps/risks/study: Detached read blocks until attach; caveat that Podman can eagerly consume stdin.

### `sources/virtualization-containers/podman/docs/source/markdown/options/interface-name.md`
- Purpose/integration: Network interface naming/parent mapping for network create.
- Key symbols/deps/risks/study: Bridge name vs macvlan/ipvlan parent semantics; equivalent to `--opt parent=...` in relevant modes.

### `sources/virtualization-containers/podman/docs/source/markdown/options/internal.md`
- Purpose/integration: Internal network isolation mode.
- Key symbols/deps/risks/study: Behavior differs by driver; bridge-specific forwarding/sysctl impacts; DNS answers limited to container names; risk is unexpected egress loss.

### `sources/virtualization-containers/podman/docs/source/markdown/options/ip-range.md`
- Purpose/integration: Allocatable IP subrange for network.
- Key symbols/deps/risks/study: Requires matching subnet entries and order with gateway/ip-range arrays.

### `sources/virtualization-containers/podman/docs/source/markdown/options/ip.md`
- Purpose/integration: Static IPv4 assignment for container/pod.
- Key symbols/deps/risks/study: Single-network constraint for top-level `--ip`; advanced multi-IP and multi-subnet ordering via network options documented; risk is address-order assumptions.

### `sources/virtualization-containers/podman/docs/source/markdown/options/ip6.md`
- Purpose/integration: Static IPv6 assignment.
- Key symbols/deps/risks/study: Same constraints as IPv4; multi-address via per-network `ip6` mode.

### `sources/virtualization-containers/podman/docs/source/markdown/options/ipam-driver.md`
- Purpose/integration: Network IPAM backend selection.
- Key symbols/deps/risks/study: `dhcp|host-local|none` with backend socket dependencies (`netavark-dhcp-proxy.socket` / `cni-dhcp.socket`); risk is startup failures without daemon/socket readiness.

### `sources/virtualization-containers/podman/docs/source/markdown/options/ipc.image.md`
- Purpose/integration: Build-time IPC namespace mode.
- Key symbols/deps/risks/study: Supports new/container-like, host, or ns path; risk is host IPC exposure.

### `sources/virtualization-containers/podman/docs/source/markdown/options/ipc.md`
- Purpose/integration: Runtime IPC namespace mode.
- Key symbols/deps/risks/study: Rich modes including `none/shareable`; warns host mode insecure; risk is app breakage without `/dev/shm`.

### `sources/virtualization-containers/podman/docs/source/markdown/options/ipv6.md`
- Purpose/integration: Enable dual-stack network creation.
- Key symbols/deps/risks/study: Auto-allocates v4+v6 subnet if none provided.

### `sources/virtualization-containers/podman/docs/source/markdown/options/isolation.md`
- Purpose/integration: Build process isolation mode.
- Key symbols/deps/risks/study: `oci|rootless|chroot`, env override `BUILDAH_ISOLATION`; risk is behavior/security drift across isolation modes.

### `sources/virtualization-containers/podman/docs/source/markdown/options/jobs.md`
- Purpose/integration: Parallel stage build concurrency control.
- Key symbols/deps/risks/study: `>1` redirects stdin to `/dev/null`, `0` unlimited; risk is nondeterministic resource pressure.

### `sources/virtualization-containers/podman/docs/source/markdown/options/label-file.md`
- Purpose/integration: File-based label ingestion for runtime objects.
- Key symbols/deps/risks/study: Line-delimited format; study precedence with repeated `--label`.

### `sources/virtualization-containers/podman/docs/source/markdown/options/label.image.md`
- Purpose/integration: Build-time image labels.
- Key symbols/deps/risks/study: Includes special `io.containers.capabilities` behavior at run-time; risk is requesting non-default caps causing fallback/error.

### `sources/virtualization-containers/podman/docs/source/markdown/options/label.md`
- Purpose/integration: Container/pod metadata label docs.
- Key symbols/deps/risks/study: Repeated key=value labels; foundational for filtering/automation.

### `sources/virtualization-containers/podman/docs/source/markdown/options/label.network.md`
- Purpose/integration: Network OCI label setting docs.
- Key symbols/deps/risks/study: Metadata channel for network tooling/policy.

### `sources/virtualization-containers/podman/docs/source/markdown/options/latest.md`
- Purpose/integration: “last created object” targeting shortcut.
- Key symbols/deps/risks/study: Not remote-supported; may select object created by another user on host, so risky in multi-user environments.

### `sources/virtualization-containers/podman/docs/source/markdown/options/layer-label.md`
- Purpose/integration: Intermediate layer label insertion during build.
- Key symbols/deps/risks/study: Empty value allowed when key-only; useful for stage diagnostics.

### `sources/virtualization-containers/podman/docs/source/markdown/options/layers.md`
- Purpose/integration: Build layer caching toggle.
- Key symbols/deps/risks/study: Default true; env override `BUILDAH_LAYERS`; central dependency for cache-from/to semantics.

### `sources/virtualization-containers/podman/docs/source/markdown/options/link-local-ip.md`
- Purpose/integration: Placeholder flag docs.
- Key symbols/deps/risks/study: Explicitly “Not implemented”; risk is users expecting functionality.

### `sources/virtualization-containers/podman/docs/source/markdown/options/log-driver.md`
- Purpose/integration: Container log backend selection.
- Key symbols/deps/risks/study: Drivers include journald/k8s-file/passthrough variants, with security caveat (`TIOCSTI`) and remote limitations; risk is choosing unsupported/unsafe driver mode.

### `sources/virtualization-containers/podman/docs/source/markdown/options/log-opt.md`
- Purpose/integration: Per-driver log options.
- Key symbols/deps/risks/study: Supports `path`, `max-size`, `tag`, `label` with journald-specific support for templated tags/labels; risk is driver-option incompatibility.

### `sources/virtualization-containers/podman/docs/source/markdown/options/logfile.md`
- Purpose/integration: Build output redirection to file.
- Key symbols/deps/risks/study: Not supported on remote clients; risk is assuming remote parity.

### `sources/virtualization-containers/podman/docs/source/markdown/options/mac-address.md`
- Purpose/integration: Static MAC assignment docs.
- Key symbols/deps/risks/study: Single-network constraint at top-level, uniqueness warning, multi-network via `--network ...:mac=`; risk is MAC collisions.

### `sources/virtualization-containers/podman/docs/source/markdown/options/manifest.md`
- Purpose/integration: Add build output into named manifest list.
- Key symbols/deps/risks/study: Auto-creates manifest list if absent; key for multi-arch workflows.

### `sources/virtualization-containers/podman/docs/source/markdown/options/memory-reservation.md`
- Purpose/integration: Soft memory reservation docs.
- Key symbols/deps/risks/study: Should be lower than hard `--memory`; unsupported on cgroups v1 rootless.

### `sources/virtualization-containers/podman/docs/source/markdown/options/memory-swap.md`
- Purpose/integration: Combined memory+swap limit docs.
- Key symbols/deps/risks/study: Requires `--memory`, must exceed it, `-1` unlimited; unsupported on cgroups v1 rootless.

### `sources/virtualization-containers/podman/docs/source/markdown/options/memory-swappiness.md`
- Purpose/integration: Memory swappiness tuning.
- Key symbols/deps/risks/study: 0–100; only cgroups v1 rootful.

### `sources/virtualization-containers/podman/docs/source/markdown/options/memory.md`
- Purpose/integration: Primary memory hard limit docs.
- Key symbols/deps/risks/study: Unit parsing, page-size rounding note, unsupported on cgroups v1 rootless.

### `sources/virtualization-containers/podman/docs/source/markdown/options/metadata-file.md`
- Purpose/integration: Build metadata output file.
- Key symbols/deps/risks/study: Not remote-supported; conflicts with multi-platform repeated `--platform`.

### `sources/virtualization-containers/podman/docs/source/markdown/options/module.md`
- Purpose/integration: Load `containers.conf` modules per command.
- Key symbols/deps/risks/study: Repeatable module option; important integration point for policy bundles.

### `sources/virtualization-containers/podman/docs/source/markdown/options/mount.md`
- Purpose/integration: Comprehensive mount syntax/semantics for runtime container mounts.
- Key symbols/deps/risks/study: Supports many mount types (`bind`, `volume`, `tmpfs`, `image`, `artifact`, `glob`, `devpts`, etc.) plus options (`idmap`, `U`, propagation, relabel, tmpcopyup controls); heavy integration with SELinux, user namespaces, and Quadlet unit dependencies; high risk area for security/perf/correctness.

### `sources/virtualization-containers/podman/docs/source/markdown/options/name.container.md`
- Purpose/integration: Container naming docs.
- Key symbols/deps/risks/study: Name/short ID/full ID identity model; name also injected into `/etc/hosts`; risk is naming collisions when `--replace` absent.

### `sources/virtualization-containers/podman/docs/source/markdown/options/names.md`
- Purpose/integration: Log output names instead of IDs.
- Key symbols/deps/risks/study: Presentation-only toggle for logs.

### `sources/virtualization-containers/podman/docs/source/markdown/options/network-alias.md`
- Purpose/integration: Network-scoped alias assignment.
- Key symbols/deps/risks/study: Applies across joined networks, repeatable; effective with DNS-enabled networks; risk is alias overlap across services.

### `sources/virtualization-containers/podman/docs/source/markdown/options/network.image.md`
- Purpose/integration: Build-time network namespace/mode for `RUN`.
- Key symbols/deps/risks/study: Modes include `none/host/private/ns/network/pasta`, with detailed rootless pasta defaults/options; risk is host exposure/performance differences by mode.

### `sources/virtualization-containers/podman/docs/source/markdown/options/network.md`
- Purpose/integration: Core runtime network mode docs for containers/pods/kube/quadlet.
- Key symbols/deps/risks/study: Rich mode matrix (`bridge`, custom network, `none`, `container:`, `host`, `private`, `pasta`) and per-network options (`ip`, `ip6`, `mac`, alias/interface naming), plus rootless forwarding backend behavior; central integration with netavark/aardvark/containers.conf; high misconfiguration risk.

### `sources/virtualization-containers/podman/docs/source/markdown/options/no-cache.md`
- Purpose/integration: Disable build cache usage.
- Key symbols/deps/risks/study: Forces rebuild from scratch; risk is significant build-time increase.

### `sources/virtualization-containers/podman/docs/source/markdown/options/no-healthcheck.md`
- Purpose/integration: Disable configured healthchecks.
- Key symbols/deps/risks/study: Affects liveness tooling and `--sdnotify=healthy` behavior.

### `sources/virtualization-containers/podman/docs/source/markdown/options/no-hostname.md`
- Purpose/integration: Preserve image `/etc/hostname` by disabling Podman generation.
- Key symbols/deps/risks/study: Useful for immutable image behavior; risk is missing expected runtime hostname.

### `sources/virtualization-containers/podman/docs/source/markdown/options/no-hosts.md`
- Purpose/integration: Preserve image `/etc/hosts` by disabling Podman management.
- Key symbols/deps/risks/study: Blocks additions from name/hostname/add-host/internal hostnames; can also be globally set in `containers.conf`; risk is name-resolution regressions.

### `sources/virtualization-containers/podman/docs/source/markdown/options/no-reset.md`
- Purpose/integration: Stats view terminal reset suppression.
- Key symbols/deps/risks/study: UX/display flag.

### `sources/virtualization-containers/podman/docs/source/markdown/options/no-session.md`
- Purpose/integration: Exec performance mode without DB session registration.
- Key symbols/deps/risks/study: Improves speed but hides exec session from other podman commands.

### `sources/virtualization-containers/podman/docs/source/markdown/options/no-stream.md`
- Purpose/integration: One-shot stats instead of streaming.
- Key symbols/deps/risks/study: Default false; script-friendly snapshot mode.

### `sources/virtualization-containers/podman/docs/source/markdown/options/no-trunc.md`
- Purpose/integration: Full-length output in list commands.
- Key symbols/deps/risks/study: Helpful for exact IDs/digests.

### `sources/virtualization-containers/podman/docs/source/markdown/options/noheading.md`
- Purpose/integration: Suppress table headers across many list commands.
- Key symbols/deps/risks/study: Useful for machine parsing.

### `sources/virtualization-containers/podman/docs/source/markdown/options/omit-history.md`
- Purpose/integration: Exclude image history metadata.
- Key symbols/deps/risks/study: Affects introspection/repro workflows; risk is reduced auditability.

### `sources/virtualization-containers/podman/docs/source/markdown/options/oom-kill-disable.md`
- Purpose/integration: Disable kernel OOM killer for container.
- Key symbols/deps/risks/study: Not supported on cgroups v2; risk is severe host memory pressure side effects if enabled.

### `sources/virtualization-containers/podman/docs/source/markdown/options/oom-score-adj.md`
- Purpose/integration: Host OOM prioritization tuning.
- Key symbols/deps/risks/study: Range -1000..1000 with rootless lower-bound clamping.

### `sources/virtualization-containers/podman/docs/source/markdown/options/opt.md`
- Purpose/integration: Network driver-specific options documentation.
- Key symbols/deps/risks/study: Common options (`mtu`, `metric`, `no_default_route`) plus bridge/macvlan/ipvlan-specific settings (`mode`, `vlan`, `vrf`, `parent`, etc.); risk is backend-specific option validity.

### `sources/virtualization-containers/podman/docs/source/markdown/options/os-feature.md`
- Purpose/integration: Build image required OS feature metadata.
- Key symbols/deps/risks/study: Add/remove feature (`trailing -` removes); mostly Windows-relevant.

### `sources/virtualization-containers/podman/docs/source/markdown/options/os-version.image.md`
- Purpose/integration: Build-time required OS version metadata.
- Key symbols/deps/risks/study: Generally inherited from base image; mainly Windows ecosystem.

### `sources/virtualization-containers/podman/docs/source/markdown/options/os-version.md`
- Purpose/integration: Manifest requirement OS version metadata.
- Key symbols/deps/risks/study: Rarely used compatibility annotation.

### `sources/virtualization-containers/podman/docs/source/markdown/options/os.md`
- Purpose/integration: Build output/base image OS override.
- Key symbols/deps/risks/study: Persists lookup behavior in local storage for same image reference.

### `sources/virtualization-containers/podman/docs/source/markdown/options/os.pull.md`
- Purpose/integration: Pull/create/run OS override.
- Key symbols/deps/risks/study: Similar host-override semantics for pull path.

### `sources/virtualization-containers/podman/docs/source/markdown/options/passwd-entry.md`
- Purpose/integration: `/etc/passwd` template entry customization when `--passwd` is used.
- Key symbols/deps/risks/study: Runtime vars `$USERNAME/$UID/$GID/$NAME/$HOME`; risk is malformed account entries.

### `sources/virtualization-containers/podman/docs/source/markdown/options/personality.md`
- Purpose/integration: Linux `personality(2)` execution domain setting.
- Key symbols/deps/risks/study: Niche compatibility setting; risk is unexpected syscall ABI behaviors.

### `sources/virtualization-containers/podman/docs/source/markdown/options/pid.container.md`
- Purpose/integration: Container PID namespace mode docs.
- Key symbols/deps/risks/study: `private` default, `host` insecure note, `container:` and `ns:` supported.

### `sources/virtualization-containers/podman/docs/source/markdown/options/pid.image.md`
- Purpose/integration: Build-time PID namespace handling.
- Key symbols/deps/risks/study: Mode affects `RUN` instruction execution environment.

### `sources/virtualization-containers/podman/docs/source/markdown/options/pid.pod.md`
- Purpose/integration: Pod PID mode option.
- Key symbols/deps/risks/study: Requires PID namespace sharing via `--share`; risk is ineffective config if share not enabled.

### `sources/virtualization-containers/podman/docs/source/markdown/options/pidfile.md`
- Purpose/integration: Container PID file path control.
- Key symbols/deps/risks/study: Remote unsupported; default storage path discoverable via inspect.

### `sources/virtualization-containers/podman/docs/source/markdown/options/pids-limit.md`
- Purpose/integration: Container process count cgroup limit.
- Key symbols/deps/risks/study: `-1` unlimited, default 2048 when controller exists.

### `sources/virtualization-containers/podman/docs/source/markdown/options/platform.md`
- Purpose/integration: Combined OS/ARCH image selection override.
- Key symbols/deps/risks/study: Conflicts with separate `--arch`/`--os`; affects subsequent local matching.

### `sources/virtualization-containers/podman/docs/source/markdown/options/pod-id-file.container.md`
- Purpose/integration: Attach new container to existing pod by ID file.
- Key symbols/deps/risks/study: Infra-container startup ordering noted.

### `sources/virtualization-containers/podman/docs/source/markdown/options/pod-id-file.pod.md`
- Purpose/integration: Pod lifecycle targeting by ID file.
- Key symbols/deps/risks/study: Repeatable file inputs.

### `sources/virtualization-containers/podman/docs/source/markdown/options/pod.run.md`
- Purpose/integration: Run/create container in existing or auto-created pod.
- Key symbols/deps/risks/study: `new:` prefix auto-creates pod; infra startup dependency.

### `sources/virtualization-containers/podman/docs/source/markdown/options/podman-args.md`
- Purpose/integration: Quadlet generator escape hatch for trailing podman args.
- Key symbols/deps/risks/study: Similar risk profile to `GlobalArgs=`: unsupported interactions.

### `sources/virtualization-containers/podman/docs/source/markdown/options/policy.md`
- Purpose/integration: Pull policy option for image pull/unit contexts.
- Key symbols/deps/risks/study: `always|missing|never|newer` semantics; risk is stale image use with permissive policies.

### `sources/virtualization-containers/podman/docs/source/markdown/options/preserve-fd.md`
- Purpose/integration: Explicit FD passthrough list.
- Key symbols/deps/risks/study: Crun-focused support and security warning; remote unsupported.

### `sources/virtualization-containers/podman/docs/source/markdown/options/preserve-fds.md`
- Purpose/integration: Passthrough count-based FD forwarding.
- Key symbols/deps/risks/study: Exposes extra descriptors (3+N); remote unsupported.

### `sources/virtualization-containers/podman/docs/source/markdown/options/privileged.md`
- Purpose/integration: Full-privilege container mode docs.
- Key symbols/deps/risks/study: Disables core confinement controls (caps, devices, LSM, seccomp, RO mounts); high-security-risk flag, especially rootful.

### `sources/virtualization-containers/podman/docs/source/markdown/options/publish-all.md`
- Purpose/integration: Publish all exposed ports to random host ports.
- Key symbols/deps/risks/study: Uses ephemeral range from kernel sysctl; discover mapping via `podman port`; risk is broad host exposure.

### `sources/virtualization-containers/podman/docs/source/markdown/options/publish.md`
- Purpose/integration: Explicit port publishing grammar and behavior.
- Key symbols/deps/risks/study: Range mapping rules, protocol support, random host port omission, rootless forwarding backend caveats; critical networking/security integration point.

### `sources/virtualization-containers/podman/docs/source/markdown/options/pull.image.md`
- Purpose/integration: Build-time image pull policy option.
- Key symbols/deps/risks/study: Same core policy set with build-specific default `missing`.

### `sources/virtualization-containers/podman/docs/source/markdown/options/pull.md`
- Purpose/integration: Create/run/unit pull policy docs.
- Key symbols/deps/risks/study: Mirrors `pull.image.md` semantics in runtime contexts.

### `sources/virtualization-containers/podman/docs/source/markdown/options/quiet.md`
- Purpose/integration: Suppress informational progress output.
- Key symbols/deps/risks/study: Leaves final result/error only; useful in scripts.

### `sources/virtualization-containers/podman/docs/source/markdown/options/rdt-class.md`
- Purpose/integration: Intel RDT class-of-service assignment.
- Key symbols/deps/risks/study: Requires root, resctrl setup, and currently `runc`; not rootless.

### `sources/virtualization-containers/podman/docs/source/markdown/options/read-only-tmpfs.md`
- Purpose/integration: Writable tmpfs behavior when rootfs read-only.
- Key symbols/deps/risks/study: Matrix for `--read-only` + `--read-only-tmpfs`; controls existence of writable paths; risk is app failures when fully RO mode selected.

### `sources/virtualization-containers/podman/docs/source/markdown/options/read-only.md`
- Purpose/integration: Root filesystem read-only mode.
- Key symbols/deps/risks/study: Core hardening flag; usually paired with writable mounts/tmpfs for app state.

### `sources/virtualization-containers/podman/docs/source/markdown/options/replace.md`
- Purpose/integration: Replace existing same-name container/pod.
- Key symbols/deps/risks/study: Destructive by design; useful for idempotent deploy scripts.

### `sources/virtualization-containers/podman/docs/source/markdown/options/requires.md`
- Purpose/integration: Container startup dependency declaration.
- Key symbols/deps/risks/study: Comma-separated name/ID list; risk is dependency cycles or missing dependency objects.

### `sources/virtualization-containers/podman/docs/source/markdown/options/restart.md`
- Purpose/integration: Container restart policy docs.
- Key symbols/deps/risks/study: `no|on-failure|always|unless-stopped`, system reboot semantics via `podman-restart.service`, guidance to prefer systemd restart in systemd units.

### `sources/virtualization-containers/podman/docs/source/markdown/options/retry-delay.md`
- Purpose/integration: Fixed retry delay for pull/push/build retries.
- Key symbols/deps/risks/study: Overrides exponential backoff behavior when set.

### `sources/virtualization-containers/podman/docs/source/markdown/options/retry.md`
- Purpose/integration: Retry count for registry transfer failures.
- Key symbols/deps/risks/study: Default 3; combine with retry-delay for deterministic retry strategy.

### `sources/virtualization-containers/podman/docs/source/markdown/options/rewrite-timestamp.md`
- Purpose/integration: Clamp file timestamps to SOURCE_DATE_EPOCH during layer generation.
- Key symbols/deps/risks/study: Reproducibility-focused option; risk is altered mtime-sensitive build behavior.

### `sources/virtualization-containers/podman/docs/source/markdown/options/rm.md`
- Purpose/integration: Remove intermediate build containers on success.
- Key symbols/deps/risks/study: Default true; differs from `--force-rm` failure cleanup behavior.

### `sources/virtualization-containers/podman/docs/source/markdown/options/rootfs.md`
- Purpose/integration: Run from exploded rootfs instead of image reference.
- Key symbols/deps/risks/study: Supports overlay `:O` and idmap mount options; SELinux labeling requirement; conflicts with `Image` in Quadlet; risk is external lifecycle/security management burden.

### `sources/virtualization-containers/podman/docs/source/markdown/options/runtime-flag.md`
- Purpose/integration: Pass global flags to OCI runtime during build.
- Key symbols/deps/risks/study: No leading `--` in value; default runtime flags may come from config; risk is runtime-specific incompatibility.

### `sources/virtualization-containers/podman/docs/source/markdown/options/runtime.md`
- Purpose/integration: Alternate OCI runtime path for build `RUN` commands.
- Key symbols/deps/risks/study: Env override `BUILDAH_RUNTIME`; risk is non-standard runtime behavior.

### `sources/virtualization-containers/podman/docs/source/markdown/options/save-stages.md`
- Purpose/integration: Keep intermediate stage images after multistage build.
- Key symbols/deps/risks/study: Useful for debugging/cache reuse; storage growth risk.

### `sources/virtualization-containers/podman/docs/source/markdown/options/sbom-image-output.md`
- Purpose/integration: Write SBOM into path inside output image (farm build).
- Key symbols/deps/risks/study: No default; part of SBOM output option family.

### `sources/virtualization-containers/podman/docs/source/markdown/options/sbom-image-purl-output.md`
- Purpose/integration: Extract and store PURL list into output image path.
- Key symbols/deps/risks/study: Depends on SBOM generation pipeline and PURL parsing.

### `sources/virtualization-containers/podman/docs/source/markdown/options/sbom-merge-strategy.md`
- Purpose/integration: Merge policy across multiple SBOM scanner outputs.
- Key symbols/deps/risks/study: Methods include concatenation and dedupe-by-name/version for CycloneDX/SPDX; ordering affects final merged document.

### `sources/virtualization-containers/podman/docs/source/markdown/options/sbom-output.md`
- Purpose/integration: Write generated SBOM to local filesystem path.
- Key symbols/deps/risks/study: No default; useful for CI artifacts.

### `sources/virtualization-containers/podman/docs/source/markdown/options/sbom-purl-output.md`
- Purpose/integration: Write extracted PURLs to local filesystem file.
- Key symbols/deps/risks/study: Complements sbom-output for dependency inventories.

### `sources/virtualization-containers/podman/docs/source/markdown/options/sbom-scanner-command.md`
- Purpose/integration: Scanner command template for SBOM generation.
- Key symbols/deps/risks/study: Text substitutions `{ROOTFS}`, `{CONTEXT}`, `{OUTPUT}`; risk is command templating errors.

### `sources/virtualization-containers/podman/docs/source/markdown/options/sbom-scanner-image.md`
- Purpose/integration: Scanner container image selection.
- Key symbols/deps/risks/study: Must pair with scanner command(s); supply-chain trust considerations apply.

### `sources/virtualization-containers/podman/docs/source/markdown/options/sbom.md`
- Purpose/integration: High-level SBOM preset option mapping to scanner image/commands/merge.
- Key symbols/deps/risks/study: Presets for syft/trivy and SPDX/CycloneDX; requires at least one sbom output destination option.

### `sources/virtualization-containers/podman/docs/source/markdown/options/sdnotify.md`
- Purpose/integration: systemd `NOTIFY_SOCKET` handling strategy for containers.
- Key symbols/deps/risks/study: Modes `container|conmon|healthy|ignore` with different MAINPID/READY semantics; risk is incorrect service readiness signaling.

### `sources/virtualization-containers/podman/docs/source/markdown/options/seccomp-policy.md`
- Purpose/integration: Policy selector for seccomp profile source.
- Key symbols/deps/risks/study: `image` policy reads image label `io.containers.seccomp.profile`; marked experimental.

### `sources/virtualization-containers/podman/docs/source/markdown/options/secret.image.md`
- Purpose/integration: Build-time secret injection (`RUN --mount=type=secret`).
- Key symbols/deps/risks/study: `id/src/env/type` forms; mounted at `/run/secrets/id` by default; secret content changes do not invalidate cache automatically.

### `sources/virtualization-containers/podman/docs/source/markdown/options/secret.md`
- Purpose/integration: Runtime secret exposure (mount or env).
- Key symbols/deps/risks/study: Secret options (`type,target,uid,gid,mode`), 512k limit note, managed via `podman secret`; risk is env-mode leakage through process listings/logging.

### `sources/virtualization-containers/podman/docs/source/markdown/options/security-opt.image.md`
- Purpose/integration: Build-time security options for `RUN`.
- Key symbols/deps/risks/study: AppArmor, SELinux label controls, no-new-privileges, seccomp profile options.

### `sources/virtualization-containers/podman/docs/source/markdown/options/security-opt.md`
- Purpose/integration: Runtime/pod security option matrix.
- Key symbols/deps/risks/study: Extensive controls (`apparmor`, SELinux labels, `mask/unmask`, seccomp, proc-opts, no-new-privileges, nested labels); high-impact hardening/compatibility surface with clear risk of over-relaxation.

### `sources/virtualization-containers/podman/docs/source/markdown/options/shm-size-systemd.md`
- Purpose/integration: Size for systemd-related tmpfs mounts.
- Key symbols/deps/risks/study: Unit parsing/defaults/`0` semantics (50% host memory).

### `sources/virtualization-containers/podman/docs/source/markdown/options/shm-size.md`
- Purpose/integration: `/dev/shm` size control for build/runtime/pod.
- Key symbols/deps/risks/study: Default 64m, `0` unlimited IPC memory, conflicts with `--ipc=host`.

### `sources/virtualization-containers/podman/docs/source/markdown/options/sig-proxy.md`
- Purpose/integration: Signal forwarding behavior for attach/run/start.
- Key symbols/deps/risks/study: Non-proxied signals listed; impacts interactive process control.

### `sources/virtualization-containers/podman/docs/source/markdown/options/sign-by-sigstore.md`
- Purpose/integration: Sigstore signing option using params file.
- Key symbols/deps/risks/study: Depends on `containers-sigstore-signing-params.yaml(5)` format.

### `sources/virtualization-containers/podman/docs/source/markdown/options/sign-by-sq-fingerprint.md`
- Purpose/integration: Simple-signing with Sequoia-PGP fingerprint.
- Key symbols/deps/risks/study: Remote unsupported on listed clients.

### `sources/virtualization-containers/podman/docs/source/markdown/options/sign-passphrase-file.md`
- Purpose/integration: Passphrase file for image signing workflows.
- Key symbols/deps/risks/study: Applies across sign-by mechanisms; risk is secret file handling permissions.

### `sources/virtualization-containers/podman/docs/source/markdown/options/signal.md`
- Purpose/integration: Signal selection for kill commands.
- Key symbols/deps/risks/study: Default SIGKILL; supports pods and containers.

### `sources/virtualization-containers/podman/docs/source/markdown/options/since.md`
- Purpose/integration: Log lower-bound time filter.
- Key symbols/deps/risks/study: Accepts Unix/date/go-duration based on client time.

### `sources/virtualization-containers/podman/docs/source/markdown/options/skip-unused-stages.md`
- Purpose/integration: Build optimization to skip irrelevant multistage steps.
- Key symbols/deps/risks/study: Default true; may surprise when side effects in skipped stages were expected.

### `sources/virtualization-containers/podman/docs/source/markdown/options/source-date-epoch.md`
- Purpose/integration: Reproducible build timestamp anchor.
- Key symbols/deps/risks/study: Sets image created times and affects outputs; conflicts with `--timestamp`; interacts with build arg `SOURCE_DATE_EPOCH`.

### `sources/virtualization-containers/podman/docs/source/markdown/options/source-policy-file.md`
- Purpose/integration: BuildKit-style source policy enforcement for base image refs.
- Key symbols/deps/risks/study: Rule actions `ALLOW|DENY|CONVERT`, selector match types, first-match-wins, precedence relative to build-context and registries.conf; key for governance/reproducibility, risk is policy lockouts.

### `sources/virtualization-containers/podman/docs/source/markdown/options/squash-all.md`
- Purpose/integration: Flatten full image (including inherited layers) into one layer.
- Key symbols/deps/risks/study: Strong distribution/perf tradeoffs; loses granular layer cache reuse.

### `sources/virtualization-containers/podman/docs/source/markdown/options/squash.md`
- Purpose/integration: Flatten only newly built layers.
- Key symbols/deps/risks/study: Preserves base layers; useful compromise vs `squash-all`.

### `sources/virtualization-containers/podman/docs/source/markdown/options/ssh.md`
- Purpose/integration: Build-time SSH agent/key exposure.
- Key symbols/deps/risks/study: Used with `RUN --mount=type=ssh`; risk is secret access in build stages and malformed `id=socket` syntax.

### `sources/virtualization-containers/podman/docs/source/markdown/options/stage-labels.md`
- Purpose/integration: Label all stage images in multistage builds.
- Key symbols/deps/risks/study: Requires `--save-stages`; labels include stage name/base source; aids debugging/traceability.

### `sources/virtualization-containers/podman/docs/source/markdown/options/stop-signal.md`
- Purpose/integration: Custom stop signal docs.
- Key symbols/deps/risks/study: Default SIGTERM; integrates with app shutdown expectations.

### `sources/virtualization-containers/podman/docs/source/markdown/options/stop-timeout.md`
- Purpose/integration: Graceful stop timeout setting.
- Key symbols/deps/risks/study: Default 10, local config influences remote defaults; quadlet note about staying below systemd unit timeout.

### `sources/virtualization-containers/podman/docs/source/markdown/options/subgidname.md`
- Purpose/integration: Named `/etc/subgid` mapping selection.
- Key symbols/deps/risks/study: Conflicts with userns/gidmap, can synthesize gidmap from named entry.

### `sources/virtualization-containers/podman/docs/source/markdown/options/subnet.md`
- Purpose/integration: Network subnet definition docs.
- Key symbols/deps/risks/study: Repeatable for multi-subnet; order-coupled with gateway/ip-range options.

### `sources/virtualization-containers/podman/docs/source/markdown/options/subuidname.md`
- Purpose/integration: Named `/etc/subuid` mapping selection.
- Key symbols/deps/risks/study: Conflicts with userns/uidmap, can synthesize uidmap.

### `sources/virtualization-containers/podman/docs/source/markdown/options/sysctl.md`
- Purpose/integration: Namespaced kernel param tuning (container/pod).
- Key symbols/deps/risks/study: IPC and network sysctl allowlists with host-mode restrictions; risk is unsupported keys or host namespace conflicts.

### `sources/virtualization-containers/podman/docs/source/markdown/options/systemd.md`
- Purpose/integration: Systemd mode behavior for container init integration.
- Key symbols/deps/risks/study: Mode `true|false|always`; changes mounts, stop signal, env var, cgroup writability; SELinux boolean `container_manage_cgroup` may be required.

### `sources/virtualization-containers/podman/docs/source/markdown/options/tag.md`
- Purpose/integration: Build output image naming.
- Key symbols/deps/risks/study: Defaults unqualified image to `localhost/` prefix.

### `sources/virtualization-containers/podman/docs/source/markdown/options/tail.md`
- Purpose/integration: Log trailing line count filter.
- Key symbols/deps/risks/study: `-1` means all lines.

### `sources/virtualization-containers/podman/docs/source/markdown/options/target.md`
- Purpose/integration: Build target stage selection in multistage Containerfiles.
- Key symbols/deps/risks/study: Skips commands after target stage; risk is missing expected final-stage artifacts.

### `sources/virtualization-containers/podman/docs/source/markdown/options/time.md`
- Purpose/integration: Stop timeout before force-kill for stop/rm/restart flows.
- Key symbols/deps/risks/study: `-1` infinite wait; affects operational reliability.

### `sources/virtualization-containers/podman/docs/source/markdown/options/timeout.md`
- Purpose/integration: Hard runtime max duration (conmon kill after limit).
- Key symbols/deps/risks/study: Distinct from stop-timeout; risk is unexpected forced termination.

### `sources/virtualization-containers/podman/docs/source/markdown/options/timestamp.md`
- Purpose/integration: Deterministic build timestamp setter.
- Key symbols/deps/risks/study: Fixes manifest/layer times; no effect on `FROM`-only file; overlaps conceptually with source-date-epoch.

### `sources/virtualization-containers/podman/docs/source/markdown/options/timestamps.md`
- Purpose/integration: Include timestamps in log output.
- Key symbols/deps/risks/study: Default false presentation flag.

### `sources/virtualization-containers/podman/docs/source/markdown/options/tls-verify.md`
- Purpose/integration: Registry TLS verification toggle.
- Key symbols/deps/risks/study: Default true unless registry marked insecure in registries.conf; security-critical option across many commands.

### `sources/virtualization-containers/podman/docs/source/markdown/options/tmpfs.md`
- Purpose/integration: Tmpfs mount docs for runtime containers.
- Key symbols/deps/risks/study: Default mount opts and `tmpcopyup/notmpcopyup` behavior, including interactions inside parent volume/bind mounts.

### `sources/virtualization-containers/podman/docs/source/markdown/options/tty.md`
- Purpose/integration: Allocate pseudo-TTY option.
- Key symbols/deps/risks/study: Combines stdout/stderr and can break pipes; docs advise `-i` without `-t` for non-interactive pipelines.

### `sources/virtualization-containers/podman/docs/source/markdown/options/tz.md`
- Purpose/integration: Container timezone setting.
- Key symbols/deps/risks/study: Supports zone names, GMT, `local`; remote defaults come from local config.

### `sources/virtualization-containers/podman/docs/source/markdown/options/uidmap.container.md`
- Purpose/integration: Full container UID mapping reference doc.
- Key symbols/deps/risks/study: Covers rootful/rootless two-step mapping, `@` host-id lookup, `+` extension flag, `u/g` selective copy flags, pod incompatibility, and subuid dependencies; high-complexity area with strong security/isolation implications.

### `sources/virtualization-containers/podman/docs/source/markdown/options/uidmap.pod.md`
- Purpose/integration: Pod-level UID mapping docs.
- Key symbols/deps/risks/study: Repeatable ranges; conflicts with userns/subuidname; applies to all pod containers.

### `sources/virtualization-containers/podman/docs/source/markdown/options/ulimit.image.md`
- Purpose/integration: Build-time `RUN` process resource limits.
- Key symbols/deps/risks/study: Multi-type soft/hard limit list mirrors shell ulimit classes.

### `sources/virtualization-containers/podman/docs/source/markdown/options/ulimit.md`
- Purpose/integration: Runtime/update ulimit control.
- Key symbols/deps/risks/study: Soft/hard syntax, `host` shortcut, default nofile/nproc handling, warning against using `nproc` for container process limits (prefer `--pids-limit`).

### `sources/virtualization-containers/podman/docs/source/markdown/options/umask.md`
- Purpose/integration: Set process umask inside container.
- Key symbols/deps/risks/study: Default `0022`; remote uses local config defaults.

### `sources/virtualization-containers/podman/docs/source/markdown/options/unsetannotation.md`
- Purpose/integration: Remove inherited image annotations.
- Key symbols/deps/risks/study: Build metadata cleanup control.

### `sources/virtualization-containers/podman/docs/source/markdown/options/unsetenv-all.md`
- Purpose/integration: Remove all default env vars for container.
- Key symbols/deps/risks/study: Clears Podman/image/config-provided envs; risk is app startup failures due to missing expected defaults.

### `sources/virtualization-containers/podman/docs/source/markdown/options/unsetenv.image.md`
- Purpose/integration: Remove env vars from final built image.
- Key symbols/deps/risks/study: Complements `--env` for deterministic image env surface.

### `sources/virtualization-containers/podman/docs/source/markdown/options/unsetenv.md`
- Purpose/integration: Unset selected default runtime env vars.
- Key symbols/deps/risks/study: Targets Podman/image/config-origin vars.

### `sources/virtualization-containers/podman/docs/source/markdown/options/unsetenv.update.md`
- Purpose/integration: Remove container env vars via `podman update`.
- Key symbols/deps/risks/study: Effective on next start, not immediate.

### `sources/virtualization-containers/podman/docs/source/markdown/options/unsetlabel.md`
- Purpose/integration: Remove inherited image labels during build.
- Key symbols/deps/risks/study: Metadata hygiene and policy compliance aid.

### `sources/virtualization-containers/podman/docs/source/markdown/options/until.md`
- Purpose/integration: Log upper-bound time filter.
- Key symbols/deps/risks/study: Same timestamp formats as `--since`, computed relative to client time.

### `sources/virtualization-containers/podman/docs/source/markdown/options/update-connection.md`
- Purpose/integration: Machine init/start option to set default system connection.
- Key symbols/deps/risks/study: Tri-state behavior (`true/false/unset with prompt`), TTY-sensitive prompting; risk is unintended default connection switch in automation.

### `sources/virtualization-containers/podman/docs/source/markdown/options/user-mode-networking.md`
- Purpose/integration: Podman machine networking mode switch mainly for WSL backend.
- Key symbols/deps/risks/study: Mostly ignored outside WSL where user-mode is already true; WSL toggle affects all distros sharing kernel/network stack; useful VPN workaround with broad system impact.

### `sources/virtualization-containers/podman/docs/source/markdown/options/user.md`
- Purpose/integration: Runtime user/group selection for process execution.
- Key symbols/deps/risks/study: Symbolic/numeric user:group, interaction with image `USER` and user namespaces.

### `sources/virtualization-containers/podman/docs/source/markdown/options/userns-gid-map-group.md`
- Purpose/integration: Build-time GID mapping by `/etc/subgid` group name.
- Key symbols/deps/risks/study: Couples with `--userns-uid-map-user`; rootless mappings relative to rootless namespace.

### `sources/virtualization-containers/podman/docs/source/markdown/options/userns-gid-map.md`
- Purpose/integration: Direct build-time GID map specification.
- Key symbols/deps/risks/study: Overrides storage.conf remap-gids and can inherit global mapping; defaulting rules tied to UID map options.

### `sources/virtualization-containers/podman/docs/source/markdown/options/userns-uid-map-user.md`
- Purpose/integration: Build-time UID map by `/etc/subuid` user name.
- Key symbols/deps/risks/study: Symmetric dependency behavior with gid map group option.

### `sources/virtualization-containers/podman/docs/source/markdown/options/userns-uid-map.md`
- Purpose/integration: Direct build-time UID mapping.
- Key symbols/deps/risks/study: Overrides storage remap-uids; can derive from gid map if UID map not provided.

### `sources/virtualization-containers/podman/docs/source/markdown/options/userns.container.md`
- Purpose/integration: Full runtime container user namespace mode reference.
- Key symbols/deps/risks/study: Default resolution chain (`--pod`, env, config, host), modes (`auto`, `host`, `keep-id`, `nomap`, `container:`, `ns:`), auto options and `@` host-id mapping; conflicts with uid/gid/subuid/subgid mappings; high-risk for isolation and file-ownership semantics.

### `sources/virtualization-containers/podman/docs/source/markdown/options/userns.image.md`
- Purpose/integration: Build-time user namespace mode for `RUN`.
- Key symbols/deps/risks/study: Supports empty/container, host, ns path modes.

### `sources/virtualization-containers/podman/docs/source/markdown/options/userns.pod.md`
- Purpose/integration: Pod-wide userns mode docs.
- Key symbols/deps/risks/study: Rootless mapping table and auto options; differs from container-level defaults and constraints.

### `sources/virtualization-containers/podman/docs/source/markdown/options/uts.container.md`
- Purpose/integration: Runtime UTS namespace mode docs.
- Key symbols/deps/risks/study: `host|private|ns:path|container:id`; affects hostname domain isolation.

### `sources/virtualization-containers/podman/docs/source/markdown/options/uts.md`
- Purpose/integration: Build-time UTS namespace handling.
- Key symbols/deps/risks/study: `RUN` namespace reuse/creation/path join settings.

### `sources/virtualization-containers/podman/docs/source/markdown/options/uts.pod.md`
- Purpose/integration: Pod-level UTS mode option.
- Key symbols/deps/risks/study: Supports host/private/ns path.

### `sources/virtualization-containers/podman/docs/source/markdown/options/variant.build.md`
- Purpose/integration: Build architecture variant override.
- Key symbols/deps/risks/study: Affects both built image and pulled base selection.

### `sources/virtualization-containers/podman/docs/source/markdown/options/variant.container.md`
- Purpose/integration: Pull/create/run architecture variant selection.
- Key symbols/deps/risks/study: Important for ARM variant-specific images.

### `sources/virtualization-containers/podman/docs/source/markdown/options/variant.manifest.md`
- Purpose/integration: Manifest entry variant annotation.
- Key symbols/deps/risks/study: Distinguishes same-arch different ISA entries.

### `sources/virtualization-containers/podman/docs/source/markdown/options/volume.image.md`
- Purpose/integration: Build-time host mount (`-v`) semantics for `RUN`.
- Key symbols/deps/risks/study: Extensive coverage of rw/ro, SELinux relabel (`z/Z`), ownership (`U`), overlay `O`, propagation flags, and Quadlet volume-unit linkage; high integration and security/performance risk area.

