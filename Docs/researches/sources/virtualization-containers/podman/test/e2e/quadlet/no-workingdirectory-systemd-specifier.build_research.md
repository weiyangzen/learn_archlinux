# Research: sources/virtualization-containers/podman/test/e2e/quadlet/no-workingdirectory-systemd-specifier.build

Source group: `group-034851-0712b3e31e9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `a.network.reuse.container`
Purpose: validates container-network reuse via another Quadlet container. Key config: `Network=basic.container` -> `--network container:systemd-basic`. Dependencies/integration: unit `Requires/After=basic.service`. Risks/study: service-name resolution must stay stable.

### `a.network.reuse.name.container`
Purpose: same reuse-path but for named container service mapping. Key config: `Network=name.container` -> `container:foobar`. Dependencies/integration: `Requires/After=name.service`. Risks/study: custom `ContainerName` mapping must not regress.

### `absolute.path.kube`
Purpose: kube-play from absolute YAML path. Key config: `Yaml=/opt/k8s/deployment.yml`, `--replace`, `--service-container=true`, stop uses `kube down`. Dependencies/integration: systemd notify service wiring (`Type=notify`, `KillMode=mixed`, env `PODMAN_SYSTEMD_UNIT`). Risks/study: absolute path handling + teardown symmetry.

### `all-tags.image`
Purpose: image pull/build path with all tags. Key config: `AllTags=yes` -> `--all-tags`. Dependencies/integration: none beyond image command. Risks/study: registry tag fan-out can be heavy.

### `annotation.build`
Purpose: build-time annotation parsing with multiline/quoted values. Key config: repeated `Annotation=...` produces multiple `--annotation`; `SetWorkingDirectory=unit`; tag set. Dependencies/integration: build command argument ordering. Risks/study: quoting/continuation parser edge cases.

### `annotation.container`
Purpose: runtime annotation mapping. Key config: repeated/multiline `Annotation=` -> multiple `--annotation`. Dependencies/integration: container run args only. Risks/study: escaping and duplicate-key behavior.

### `apparmor.container`
Purpose: AppArmor profile mapping. Key config: `AppArmor=someprofilename` -> `--security-opt apparmor=...`. Dependencies/integration: Linux security stack. Risks/study: host profile availability.

### `arch-os.image`
Purpose: image platform selection. Key config: `OS=windows`, `Arch=arm64` -> `--os`, `--arch`. Dependencies/integration: image command platform filters. Risks/study: manifest availability by platform.

### `arch.build`
Purpose: build architecture flag mapping. Key config: `Arch=aarch64` -> `--arch`. Dependencies/integration: build backend/platform support. Risks/study: cross-build prerequisites.

### `arch.image`
Purpose: image arch pull selection. Key config: `Arch=aarch64`. Dependencies/integration: registry manifest selection. Risks/study: missing arch manifests.

### `artifact-mount.container`
Purpose: artifact mount as container filesystem input. Key config: `Mount=type=artifact,...`; default container service contract (`--rm --replace -d --sdnotify=conmon`). Dependencies/integration: network-online deps and standard stop/rm lifecycle. Risks/study: artifact source validity and cleanup semantics.

### `auth.image`
Purpose: image auth file forwarding. Key config: `AuthFile=/etc/certs/auth.json` -> `--authfile`. Dependencies/integration: registry auth. Risks/study: secret file permissions.

### `authfile.build`
Purpose: build auth file forwarding. Key config: build `AuthFile=...` -> `--authfile`. Dependencies/integration: build pull auth. Risks/study: secret leakage in logs.

### `autoupdate.container`
Purpose: container auto-update label injection. Key config: `AutoUpdate=registry` -> label `io.containers.autoupdate=registry`. Dependencies/integration: consumed by auto-update tooling/timers. Risks/study: unintended rolling updates.

### `autoupdate.kube`
Purpose: kube auto-update annotations. Key config: global + per-container style (`registry`, `foobar/local`). Dependencies/integration: kube play annotation handling. Risks/study: key format (`/name`) correctness.

### `basepodman.container`
Purpose: baseline minimal `podman run` generation. Key config: disables defaults (`NoNewPrivileges=no`, empty `DropCapability`, `VolatileTmp=no`, empty `Timezone`). Dependencies/integration: regression guard for hidden defaults. Risks/study: default-policy changes can break expectation.

### `basic.artifact`
Purpose: baseline artifact pull unit generation. Key config: `Artifact=...`; oneshot + `RemainAfterExit=yes`. Dependencies/integration: network-online dependency defaults. Risks/study: artifact command lifecycle consistency.

### `basic.build`
Purpose: baseline build unit generation. Key config: `ImageTag`, `SetWorkingDirectory=unit`; `Type=oneshot`, working dir set, no `RemainAfterExit`. Dependencies/integration: `%t/containers` mount + network deps. Risks/study: working-directory resolution drift.

### `basic.container`
Purpose: canonical container Quadlet conversion. Key config: run defaults (`--name systemd-%N`, `--replace --rm -d`, split cgroups, sdnotify). Dependencies/integration: standard systemd service fields and stop/remove hooks. Risks/study: lifecycle hooks are critical contract.

### `basic.image`
Purpose: canonical image pull unit conversion. Key config: `Image=...`; oneshot + remain-after-exit. Dependencies/integration: network and container storage mounts. Risks/study: default unit deps and idempotency.

### `basic.kube`
Purpose: canonical kube-play conversion. Key config: `Yaml=deployment.yml` -> resolved path; replace/service-container; stop-post kube down. Dependencies/integration: notify service defaults. Risks/study: play/down path symmetry.

### `basic.network`
Purpose: canonical network unit creation. Key config: `podman network create --ignore systemd-basic`. Dependencies/integration: oneshot remain-after-exit service. Risks/study: generated default naming (`systemd-...`) stability.

### `basic.pod`
Purpose: canonical pod lifecycle unit. Key config: create/start/stop/rm exec chain; infra pidfile/name defaults. Dependencies/integration: `Type=forking`, `Restart=on-failure`. Risks/study: pod PID/exit-policy assumptions.

### `basic.volume`
Purpose: canonical volume creation unit. Key config: `podman volume create --ignore systemd-basic`. Dependencies/integration: oneshot remain-after-exit. Risks/study: naming contract.

### `build-not-found.quadlet.volume`
Purpose: negative test for missing referenced build unit. Key config: `Driver=image`, `Image=not-found.build`. Dependencies/integration: Quadlet cross-unit lookup. Risks/study: error clarity must remain.

### `build.multiple-tags.container`
Purpose: verify `.build` reference resolves to expected default tag. Key config: `Image=multiple-tags.build` -> final arg `...:v1`. Dependencies/integration: Build unit output selection logic. Risks/study: multi-tag precedence.

### `build.quadlet.servicename.volume`
Purpose: volume image driver referencing build with custom service-name mapping. Key config: `Image=service-name.build` -> `--opt image=localhost/imagename`. Dependencies/integration: `Requires/After=basic.service`. Risks/study: service alias resolution.

### `build.quadlet.volume`
Purpose: volume image driver referencing build unit by filename. Key config: `Image=basic.build` -> image opt set. Dependencies/integration: `Requires/After=basic-build.service`. Risks/study: service-name normalization (`.` to `-`).

### `buildarg.build`
Purpose: multiple build args parsing incl line continuation. Key config: repeated/multivalue `BuildArg=` -> repeated `--build-arg`. Dependencies/integration: build arg tokenizer. Risks/study: whitespace/continuation correctness.

### `capabilities.container`
Purpose: add Linux capabilities without implicit drop-all. Key config: `AddCapability=...` -> repeated `--cap-add`; explicit no `--cap-drop all`. Dependencies/integration: runtime security options. Risks/study: capability casing/normalization.

### `capabilities2.container`
Purpose: drop selected capabilities. Key config: `DropCapability=...` -> repeated `--cap-drop`, not `all`. Dependencies/integration: runtime security options. Risks/study: selective drop behavior.

### `certs.image`
Purpose: cert directory option propagation for image command. Key config: `CertDir=...` -> `--cert-dir`. Dependencies/integration: registry TLS trust path. Risks/study: path validity.

### `cgroups-mode.container`
Purpose: non-default cgroups mode mapping. Key config: `CgroupsMode=no-conmon` -> `--cgroups no-conmon`. Dependencies/integration: container runtime cgroup behavior. Risks/study: host compatibility.

### `comment-with-continuation.container`
Purpose: parser robustness with commented continuation-like lines. Key config: active `Image`, `ContainerName`, env/volumes/port; commented alternatives ignored. Dependencies/integration: INI/comment parser correctness. Risks/study: comment parsing regressions can alter command materially.

### `configmap.kube`
Purpose: kube configmap args for relative + absolute paths. Key config: multiple `ConfigMap=...` -> repeated `--configmap`; relative path resolved in test workspace. Dependencies/integration: kube play arg expansion. Risks/study: path resolution precedence.

### `containersconfmodule.*` (build/container/image/kube/network/volume)
Purpose: verify `ContainersConfModule=` maps to podman global `--module=...` across all resource types. Key config: repeated module entries. Dependencies/integration: global-arg insertion before subcommands (`build/run/image/kube/network/volume`). Risks/study: command-specific global-arg plumbing.

### `creds.image`
Purpose: registry credentials inline mapping. Key config: `Creds=user:pass` -> `--creds`. Dependencies/integration: image pull auth path. Risks/study: sensitive data exposure.

### `decrypt.image`
Purpose: decryption key propagation for encrypted images. Key config: `DecryptionKey=...` -> `--decryption-key`. Dependencies/integration: image transport/decryption. Risks/study: key material handling.

### `delete.network`
Purpose: remove network on service stop. Key config: `NetworkDeleteOnStop=true` adds stop-post `network rm test-network`. Dependencies/integration: teardown lifecycle. Risks/study: destructive behavior if shared network reused.

### `dependent.*` (build/container/image/kube/network/pod/volume)
Purpose: cross-unit dependency translation from `.build/.container/...` references in `[Unit]`. Key config: `After=`/`Requires=` list expands to service units; container variant also checks `PropagatesStopTo`. Dependencies/integration: central dependency resolver, includes network-online defaults. Risks/study: duplicate entries and ordering consistency.

### `dependent.error.container`
Purpose: failure path when dependency translation is invalid/unresolvable. Key config: `After=basic.container` + `Requires=basic.container` expected error. Dependencies/integration: resolver validation. Risks/study: diagnostics quality.

### `device-bind.volume`
Purpose: bind-backed volume driver options. Key config: `Device`, `Type=bind`, `Copy=no` -> `--opt type=bind --opt device=... --opt nocopy`; adds `RequiresMountsFor` device path. Dependencies/integration: volume create option composer. Risks/study: mount path escaping.

### `device-copy.volume`
Purpose: volume copy behavior + uid/gid/options composition. Key config: `User`, `Group`, `Device`, `Type`, `Options`, `Copy=yes`. Dependencies/integration: `--opt o=uid=...,gid=...,<opts>` generation. Risks/study: username->uid translation.

### `device.volume`
Purpose: same as above but `Copy=no` (`nocopy`). Key config: uid/gid/options/device/type. Dependencies/integration: option composer. Risks/study: copy flag inversion bugs.

### `devices.container`
Purpose: `AddDevice=` handling including optional device entries with `-` prefix. Key config: required devices included; missing optional devices omitted. Dependencies/integration: host device existence checks. Risks/study: optional-device semantics are easy to regress.

### `disable-dns.network`
Purpose: network DNS disable flag mapping. Key config: `DisableDNS=yes` -> `--disable-dns`. Dependencies/integration: network create args. Risks/study: DNS behavior impacts service discovery.

### `disableselinux.container`
Purpose: disable SELinux labeling. Key config: `SecurityLabelDisable=true` -> `--security-opt label=disable`. Dependencies/integration: SELinux host mode. Risks/study: security posture downgrade.

### `dns-option.*` (pod/build/container)
Purpose: repeated DNS options propagation. Key config: multiple `DNSOption=` -> repeated `--dns-option`; pod uses pre-create args. Dependencies/integration: arg placement differs by resource type. Risks/study: command phase mismatch.

### `dns-search.*` (build/container/pod)
Purpose: repeated DNS search domains mapping. Key config: `DNSSearch=` -> repeated `--dns-search`. Dependencies/integration: pod pre-args vs run/build args. Risks/study: ordering/duplication behavior.

### `dns.*` (build/container/network/pod)
Purpose: repeated DNS server mapping. Key config: `DNS=` -> repeated `--dns`. Dependencies/integration: applies across resource kinds with phase differences. Risks/study: IPv4/IPv6 validation is external.

### `downforce.kube`
Purpose: forceful kube down on stop-post. Key config: `KubeDownForce=true` -> `kube down --force`. Dependencies/integration: teardown flow. Risks/study: forced deletion side effects.

### `driver.network`
Purpose: network driver selection. Key config: `Driver=macvlan` -> `--driver`. Dependencies/integration: network backend plugin support. Risks/study: host kernel/network constraints.

### `emptyline.container`
Purpose: parser edge case with trailing continuation + blank line; expects missing image error. Key config: only `Exec=true \` without image/rootfs. Dependencies/integration: parser + validation ordering. Risks/study: continuation swallowing next lines.

### `entrypoint-empty.container`
Purpose: explicit empty entrypoint support. Key config: `Entrypoint=` -> `--entrypoint=`. Dependencies/integration: runtime command override. Risks/study: empty-value preservation.

### `entrypoint.container`
Purpose: normal entrypoint mapping. Key config: `Entrypoint=top -b` -> `--entrypoint=top -b`. Dependencies/integration: argument quoting logic. Risks/study: spaces/escaping.

### `env-file.container`
Purpose: multiple env-file path modes (abs/rel/specifier). Key config: repeated `EnvironmentFile=`; relative resolved; `%h` preserved. Dependencies/integration: path resolver + systemd specifier pass-through. Risks/study: accidental expansion timing differences.

### `env-host*.container`
Purpose: toggle host env import. Key config: `EnvironmentHost=yes/no` -> `--env-host` or `--env-host=false`. Dependencies/integration: runtime environment inheritance. Risks/study: secret leakage from host env.

### `env.build` / `env.container`
Purpose: environment tokenization with quotes, escapes, overrides, and valueless keys (`FOO5`). Key config: repeated `Environment=` lines; later `REPLACE` wins. Dependencies/integration: shared parser for build/run env args. Risks/study: newline escape handling (`foo\nfoo` literal).

### `escapes.container`
Purpose: exhaustive `Exec=` escape/quote decoding test. Key config: mixed quoted/unquoted/octal escapes. Dependencies/integration: command parser correctness. Risks/study: unsupported escapes and shell-vs-literal ambiguity.

### `exec-unsupported-escape.container`
Purpose: ensure unsupported escape in `Exec` does not break generation. Key config: `Exec='test\.com'`; final image arg remains valid. Dependencies/integration: tolerant parser behavior. Risks/study: silent misparse possibilities.

### `exec.container`
Purpose: multiline exec command parsing. Key config: continued `Exec="...file" --arg1 "arg 2"`. Dependencies/integration: final command appending after image. Risks/study: continuation whitespace.

### `exit_code_propagation.kube`
Purpose: kube service exit-code propagation option. Key config: `ExitCodePropagation=all` -> `--service-exit-code-propagation=all`. Dependencies/integration: podman kube play behavior. Risks/study: service restart policy interactions.

### `file-abs.build`
Purpose: absolute Containerfile path support. Key config: `File=/etc/.../Containerfile` -> `--file` abs path. Dependencies/integration: build context rules. Risks/study: file/context mismatch.

### `file-https.build`
Purpose: remote HTTP(S) Containerfile support. Key config: `File=https://.../Containerfile`. Dependencies/integration: remote fetch behavior. Risks/study: network availability/trust.

### `file-rel-no-wd.build`
Purpose: enforce requirement for working directory when `File` is relative. Key config: relative `File=Containerfile` without `SetWorkingDirectory` fails. Dependencies/integration: validator. Risks/study: confusing UX if error changes.

### `file-rel.build`
Purpose: valid relative File with working directory. Key config: `SetWorkingDirectory=.` + `File=Containerfile`. Dependencies/integration: relative path resolution. Risks/study: cwd semantics.

### `force-rm.build`
Purpose: build force-rm toggle. Key config: `ForceRM=no` -> `--force-rm=false`. Dependencies/integration: build backend cleanup mode. Risks/study: leftover intermediate containers.

### `gateway*.network` + `range*.network` + `subnet-trio*` + `subnets.network`
Purpose: network subnet/gateway/ip-range validation and pairing rules. Key config: aligned counts succeed; extra gateway/range or missing subnet fails. Dependencies/integration: network argument composer with positional trio pairing. Risks/study: count-mismatch bugs can produce invalid networks.

### `globalargs.*` (build/container/image/kube/network/volume)
Purpose: user-provided podman global flags propagation across start/stop/stop-post where relevant. Key config: repeated `GlobalArgs=`. Dependencies/integration: command builder must inject globals consistently on all lifecycle commands. Risks/study: missed propagation on stop paths.

### `group-add.build` / `group-add.container`
Purpose: supplemental group mapping. Key config: repeated `GroupAdd=` -> repeated `--group-add`. Dependencies/integration: build/run option parity. Risks/study: platform differences.

### `group.container`
Purpose: validation that `Group` requires `User` in container section. Key config: `Group=foobar` alone fails. Dependencies/integration: config validator. Risks/study: user/group ambiguity.

### `health-cmd-shell-quotes.container` / `health.container`
Purpose: healthcheck argument coverage, quoting, timings, retries, startup-health variants. Key config: `HealthCmd`, `HealthInterval`, `HealthOnFailure`, startup keys, etc. Dependencies/integration: maps to podman `--health-*` flags. Risks/study: quote preservation and JSON-like literals.

### `host.container` / `host.pod`
Purpose: `/etc/hosts` additions. Key config: repeated `AddHost=` -> repeated `--add-host`; pod uses pre-args. Dependencies/integration: network namespace startup args. Risks/study: malformed host entries.

### `hostname.container` / `hostname.pod`
Purpose: hostname override mapping. Key config: `HostName=` -> `--hostname`. Dependencies/integration: pod precreate vs container run. Risks/study: collision with Kubernetes semantics.

### `httpproxy-true/false.container`
Purpose: http proxy inheritance toggle. Key config: `HttpProxy=true|false` -> `--http-proxy` / `--http-proxy=false`. Dependencies/integration: environment handling. Risks/study: unexpected proxy use.

### `idmapping-with-remap.container` / `subidmapping-with-remap.container` / `userns-with-remap.container`
Purpose: reject mixed deprecated remap keys with explicit mapping/userns keys. Key config: explicit maps + `RemapUsers=auto` (or `UserNS`) fail. Dependencies/integration: validator conflict detection. Risks/study: backwards-compat migration pitfalls.

### `idmapping.container`
Purpose: explicit uid/gid map passthrough. Key config: repeated `UIDMap`/`GIDMap` -> repeated `--uidmap`/`--gidmap`. Dependencies/integration: user namespace mapping. Risks/study: invalid map formats.

### `ignorefile.build`
Purpose: build ignorefile override. Key config: `IgnoreFile=/path/to/.customignore` -> `--ignorefile`. Dependencies/integration: build context filtering. Risks/study: accidental file inclusion/exclusion.

### `image-no-image.volume` / `image-not-found.quadlet.volume`
Purpose: image-driver volume validation failures. Key config: `Driver=image` requires valid `Image` key and resolvable Quadlet source. Dependencies/integration: cross-unit lookup + schema validation. Risks/study: error messaging clarity.

### `image.container`
Purpose: minimal container with explicit image. Key config: `Image=localhost/imagename`. Dependencies/integration: baseline for many dependent tests. Risks/study: fully-qualified image enforcement elsewhere.

### `image.quadlet.*.volume` / `image.volume`
Purpose: volume `Driver=image` with direct image or referenced `.image` unit/service-name alias. Key config: `--driver image --opt image=...`; requires referenced service unit when quadlet ref used. Dependencies/integration: dependency resolver + image extraction. Risks/study: service-name normalization.

### `install.container`
Purpose: `[Install]` section symlink generation for aliases/wants/requires/upholds. Key config: multiline `Alias`, `WantedBy`, `RequiredBy`, `UpheldBy`. Dependencies/integration: systemd install-tree generation. Risks/study: relative symlink target correctness.

### `interface-name.network`
Purpose: network interface-name option mapping. Key config: `InterfaceName=enp1` -> `--interface-name`. Dependencies/integration: network backend support. Risks/study: host NIC naming constraints.

### `internal.network`
Purpose: internal network flag mapping. Key config: `Internal=yes` -> `--internal`. Dependencies/integration: podman network isolation. Risks/study: blocked external connectivity.

### `ip.container` / `ip.pod`
Purpose: fixed IPv4/IPv6 assignment options. Key config: `IP`, `IP6` -> `--ip`, `--ip6`. Dependencies/integration: network mode requirements external to file. Risks/study: invalid/static address conflicts.

### `ipam-driver.network`
Purpose: IPAM backend selection. Key config: `IPAMDriver=dhcp` -> `--ipam-driver`. Dependencies/integration: network plugin capabilities. Risks/study: environment-specific support.

### `ipv6.network`
Purpose: enable IPv6 and verify service-section overrides remain honored. Key config: `IPv6=yes` -> `--ipv6`; custom `[Service]` keys override defaults. Dependencies/integration: unit merge precedence. Risks/study: override merge regressions.

### `label-unsupported-escape.container`
Purpose: tolerate label value containing backslash/question-mark regex-like chars. Key config: `Label=regex=^foo(\?.*)?$`. Dependencies/integration: label parser pass-through. Risks/study: escape collapsing.

### `label.*` (build/container/network/pod/volume)
Purpose: repeated label parsing across resources, including multiline continuation for values with spaces. Key config: multiple `Label=` -> repeated label flags. Dependencies/integration: per-command insertion (`pod` pre-args, `volume` execstart string). Risks/study: quoting and split behavior.

### `line-continuation-whitespace.container`
Purpose: ensure trailing whitespace after `\` in continuation line doesn’t corrupt parse. Key config: `Exec=... \ ` then next line arg. Dependencies/integration: tokenizer whitespace trimming. Risks/study: parser portability.

### `logdriver.container` / `logdriver.kube`
Purpose: log driver mapping. Key config: `LogDriver=journald` -> `--log-driver`. Dependencies/integration: runtime logging stack. Risks/study: unsupported driver in environment.

### `logopt.container` / `logopt.kube`
Purpose: repeated log options (including templated braces) pass-through. Key config: multiple `LogOpt=...` -> repeated `--log-opt`. Dependencies/integration: parser should preserve braces/quotes. Risks/study: quoting bug (`{{.ImageName}}`).

### `mask.container` / `unmask.container`
Purpose: security mask/unmask mappings. Key config: repeated `Mask=`/`Unmask=` -> repeated `--security-opt mask=...` / `unmask=...`. Dependencies/integration: kernel mount masking behavior. Risks/study: over-broad unmask undermines isolation.

### `memory.container`
Purpose: memory limit mapping. Key config: `Memory=20g` -> `--memory 20g`. Dependencies/integration: cgroup limits. Risks/study: unit parsing.

### `merged.container` / `merged-override.container`
Purpose: verifies merged drop-in behavior and override precedence for env keys. Key config: base `Environment=MAIN=...`; expected added/overridden vars differ between files. Dependencies/integration: file-merge layer outside snippet. Risks/study: include/override order sensitivity.

### `mount-options.volume`
Purpose: mount options `o=` composition with uid/gid from user/group keys. Key config: `User=root`, `Group=11`, `Options=rw,compress=zstd`. Dependencies/integration: volume option builder. Risks/study: name->uid lookup failures.

### `mount-source-missing.container`
Purpose: validation for `type=image` mounts requiring `source`. Key config: missing source triggers failure. Dependencies/integration: mount parser validator. Risks/study: must fail early with precise error.

### `mount.container`
Purpose: broad mount grammar matrix (bind/volume/tmpfs/image/artifact/devpts, aliases `src/dst`, relative paths, escaped fields, idmap, read-only forms, Quadlet refs). Key config: many `Mount=` variants plus cross-unit deps (`basic.volume/image/artifact`). Dependencies/integration: central mount parser + dependency translator + path resolver. Risks/study: highest parser complexity hotspot.

### `mount.servicename.container`
Purpose: volume mount using service-name based Quadlet volume reference. Key config: `source=service-name.volume` resolves to `test-volume`; adds `Requires/After=basic.service`. Dependencies/integration: service alias resolver. Risks/study: alias mismatch.

### `multiple-tags.build`
Purpose: multiple image tag emission for build. Key config: repeated `ImageTag=` -> repeated `--tag`. Dependencies/integration: build tag list ordering. Risks/study: “primary” tag selection by downstream refs.

### `multiple-yaml.kube` / `multiple-yaml-set-working-dir-yaml.kube`
Purpose: multi-YAML kube play support and related restriction for `SetWorkingDirectory=yaml`. Key config: multiple `Yaml=` accepted; with `SetWorkingDirectory=yaml` must be single file (failure otherwise). Dependencies/integration: kube path and working-dir derivation logic. Risks/study: edge-case validator.

### `name.*` (container/network/pod/volume)
Purpose: custom resource naming options. Key config: `ContainerName`, `NetworkName`, `PodName`, `VolumeName`. Dependencies/integration: generated command args (`--name`, infra-name for pod). Risks/study: naming collisions.

### `neither-workingdirectory-nor-file.build`
Purpose: enforce build source specification requirement. Key config: has `ImageTag` only; fails if both `SetWorkingDirectory` and `File` absent. Dependencies/integration: schema validation. Risks/study: user guidance clarity.

### `nestedselinux.container`
Purpose: nested label mode mapping. Key config: `SecurityLabelNested=true` -> `--security-opt label=nested`. Dependencies/integration: SELinux runtime behavior. Risks/study: host policy compatibility.

### `network-alias.container` / `network-alias.pod`
Purpose: repeated network alias mapping. Key config: multiple `NetworkAlias=`. Dependencies/integration: pod pre-args vs container run args. Risks/study: alias duplication rules.

### `network.build` / `network.container` / `network.kube` / `network.pod`
Purpose: direct network mode/name wiring for each resource type. Key config: `Network=host|basic`; pod file also tests publish with network pre-args. Dependencies/integration: command-phase placement differs. Risks/study: host mode + publish compatibility.

### `network.quadlet.*` and `network.quadlet.servicename.*`
Purpose: network reference to Quadlet network units (`basic.network` or `service-name.network`) with dependency injection. Key config: maps to `systemd-basic` or custom `test-network`; adds `Requires/After` on resolved service. Dependencies/integration: cross-unit resolver shared across build/container/kube/pod. Risks/study: reference normalization.

### `network.reuse.container` / `network.reuse.name.container`
Purpose: alias of earlier `a.network.*` tests verifying `container:<name>` network reuse via Quadlet references. Key config/deps match earlier pair. Risks/study: duplicate coverage guards against filename/path-specific regressions.

### `network.servicename.quadlet.pod`
Purpose: pod variant for service-name-based network reference. Key config: `Network=service-name.network` -> pre-arg `test-network`; deps on `basic.service`. Dependencies/integration: resolver + pod pre-args. Risks/study: consistency with non-pod variants.

### `no-image.image` / `noimage.container` / `no-imagetag.build`
Purpose: required-key validation negatives (`Image`, `Image|Rootfs`, `ImageTag`). Dependencies/integration: parser validation layer. Risks/study: error text stability used by tests.

### `no-workingdirectory-systemd-specifier.build`
Purpose: accepts build using `File=%h/...` without explicit working directory. Key config: systemd specifier path in `File`. Dependencies/integration: specifier pass-through handling. Risks/study: expansion timing relative to validation.

### `no_deps.*` (build/container/image)
Purpose: disable default systemd dependency injection. Key config: `[Quadlet] DefaultDependencies=no` with asserts empty `Wants/After/Before`. Dependencies/integration: unit generator default-deps switch. Risks/study: startup ordering becomes user responsibility.

### `notify.container` / `notify-healthy.container`
Purpose: sdnotify mode mapping. Key config: `Notify=yes` -> `--sdnotify=container`; `Notify=healthy` -> `--sdnotify=healthy`. Dependencies/integration: service readiness semantics. Risks/study: health readiness requires healthcheck support.

### `oneshot.container` / `oneshot.kube`
Purpose: behavior when service type is oneshot. Key config: `[Service] Type=oneshot` suppresses sdnotify flags for container; kube variant keeps kube args but unit type oneshot. Dependencies/integration: systemd type influences generated command flags. Risks/study: readiness/teardown semantics differ.

### `options.artifact`
Purpose: artifact pull advanced options coverage. Key config: auth/certs/quiet/retry/TLSVerify map to podman flags. Dependencies/integration: artifact command option plumbing + default network deps. Risks/study: TLS=false security risk.

### `options.network` / `options.multiple.network`
Purpose: network `Options=` passthrough as repeated `--opt`. Dependencies/integration: network create arg composer. Risks/study: option validation delegated to podman.

### `os.image`
Purpose: image OS selection. Key config: `OS=windows` -> `--os windows`. Dependencies/integration: manifest platform matching. Risks/study: missing OS variants.

### `other-sections.container`
Purpose: ensure non-Quadlet sections are preserved (`Unit` custom key) and `[Container]` appears as translated `X-Container` metadata. Dependencies/integration: section pass-through/renaming behavior. Risks/study: custom unit keys must not be dropped.

### `pids-limit.container`
Purpose: pids cgroup limit mapping. Key config: `PidsLimit=8765432` -> `--pids-limit`. Dependencies/integration: cgroup runtime. Risks/study: huge values and kernel limits.

### `pod.non-quadlet.container` / `pod.not-found.container`
Purpose: validate `Pod=` reference constraints (must exist and be Quadlet-based). Dependencies/integration: pod reference resolver. Risks/study: clear diagnostics for misconfiguration.

### `podmanargs.*` (build/container/kube/network/pod/volume)
Purpose: raw `PodmanArgs=` passthrough with multiline and spaced values. Dependencies/integration: resource-specific insertion points (pod pre-args). Risks/study: bypasses schema safety; user can inject conflicting flags.

### `policy.image`
Purpose: image pull policy mapping. Key config: `Policy=always` -> `--policy always`. Dependencies/integration: image command semantics. Risks/study: unexpected pull behavior.

### `ports.container` / `ports.kube`
Purpose: broad publish/expose syntax matrix (host IP optional, ranges, protocol suffixes, variable expansion). Key config: many `PublishPort=` and `ExposeHostPort=` forms. Dependencies/integration: port parser; kube uses same publish mapping. Risks/study: parser ambiguity and IPv4/empty-host edge cases.

### `ports_ipv6.container` / `ports_ipv6.kube`
Purpose: IPv6 bracketed publish syntax handling, including explicit addresses and protocol suffixes. Dependencies/integration: publish parser IPv6 path. Risks/study: case/format normalization for IPv6 literals.

### `pull.build` / `pull.container`
Purpose: pull policy mapping in build/run contexts. Key config: `Pull=never` -> `--pull=never` (build) / `--pull never` (run). Dependencies/integration: command-specific flag style. Risks/study: subtle CLI syntax differences.

### `quotes.container`
Purpose: quote stripping/escaping behavior for key values. Key config: quoted `Image` and tricky `ContainerName` with embedded quote. Dependencies/integration: INI lexer and unquoting rules. Risks/study: malformed quoting can silently alter values.

### `readonly*.container` + `readwrite-notmpfs.container` + `volatiletmp-*`
Purpose: interplay of `ReadOnly`, `ReadOnlyTmpfs`, and `VolatileTmp`. Key config: toggles generate/omit `--read-only`, `--read-only-tmpfs`, and tmpfs `/tmp` mount. Dependencies/integration: default tmpfs policy logic. Risks/study: confusing combinatorial behavior.

### `reloadboth.container` / `reloadcmd*` / `reloadsignal.container`
Purpose: container reload behavior and mutual exclusivity rules. Key config: `ReloadCmd` generates `podman exec`; `ReloadSignal` generates `podman kill --signal`; both together fail. Dependencies/integration: systemd `ExecReload` generation path. Risks/study: quoting in reload command, unsupported escapes.

### `remap-*` / `subidmapping.container` / `userns.container`
Purpose: user namespace mapping modes across container/pod/kube (auto, keep-id, manual, explicit uid/gid maps, subuid/subgid names). Key config: `RemapUsers`, `RemapUid/Gid`, `RemapUidSize`, `UserNS`, `SubUIDMap/SubGIDMap`. Dependencies/integration: per-resource support differs (`manual` unsupported for kube). Risks/study: compatibility matrix is complex; high regression risk.

### `restart.pod`
Purpose: verify pod service restart policy override. Key config: `[Service] Restart=always` with default pod forking type. Dependencies/integration: systemd policy merge. Risks/study: restart loops with failing pods.

### `retry.*` (build/container/image)
Purpose: retry controls mapping. Key config: `Retry=5`, `RetryDelay=10s` -> respective flags. Dependencies/integration: pull/build/image transfer retries. Risks/study: duration parsing.

### `rootfs.container`
Purpose: rootfs-based container run without image. Key config: `Rootfs=/var/lib/foobar` -> `--rootfs`. Dependencies/integration: validator accepts rootfs alternative. Risks/study: host path correctness.

### `seccomp.container`
Purpose: seccomp profile mapping. Key config: `SeccompProfile=unconfined` -> `--security-opt seccomp=...`. Dependencies/integration: runtime security profile selection. Risks/study: unconfined weakens isolation.

### `secrets.build` / `secrets.container`
Purpose: secret flag passthrough in build/run modes. Key config: multiple `Secret=` forms (`id=`, `source=...,type=...`). Dependencies/integration: secret parser pass-through. Risks/study: secret source/type validation delegated downstream.

### `selinux.container`
Purpose: SELinux label subkeys mapping. Key config: `SecurityLabelType`, `SecurityLabelFileType`, `SecurityLabelLevel` -> corresponding `label=` opts. Dependencies/integration: SELinux enforcing environments. Risks/study: invalid label strings fail at runtime.

### `service-dynamicuser.*` / `service-group.container` / `service-user.container`
Purpose: reject unsupported `[Service]` keys (`DynamicUser`, `Group`, `User`) while allowing container-section user/group where appropriate. Dependencies/integration: service-key allowlist validation. Risks/study: strictness vs user expectations.

### `service-environment.pod`
Purpose: ensure user `Service Environment=` entries merge with required `PODMAN_SYSTEMD_UNIT=%n`. Dependencies/integration: environment merge in generated service unit. Risks/study: accidental override/removal of required env.

### `service-name.*` (build/container/image/kube/network/pod/volume)
Purpose: custom service unit basename support across Quadlet kinds. Key config: `ServiceName=basic` influences unit identity while functional args remain correct. Dependencies/integration: naming layer used by cross-file references. Risks/study: collisions between units.

### `setworkingdirectory-*` (abs/archive/file/git/github/https-git/rel)
Purpose: build context source resolution across local paths, remote git URLs, archive URLs, and `file` mode derivation. Key config: `SetWorkingDirectory=` variants + optional `File=`. Dependencies/integration: build context resolver + `Service WorkingDirectory` derivation. Risks/study: remote context fetch trust/reproducibility.

### `shmsize.container` / `shmsize.pod`
Purpose: shared-memory size mapping. Key config: `ShmSize=5g` -> `--shm-size`. Dependencies/integration: container/pod pre-arg differences. Risks/study: unit parsing/host limits.

### `shortname.container`
Purpose: enforce fully-qualified image naming policy. Key config: `Image=shortname` warns/errors. Dependencies/integration: image validation policy. Risks/study: user friction if policy strictness changes.

### `startwithpod.*` (pod + containers)
Purpose: validate `StartWithPod` semantics and template-instance behavior. Key config: pod unit gains `Wants/Before` only for eligible container units; containers bind `After/BindsTo` pod service. Dependencies/integration: pod-container orchestration graph. Risks/study: template unit edge cases.

### `stopsignal.container` / `stoptimeout.container` / `stoptimeout.pod`
Purpose: stop behavior customization. Key config: `StopSignal=SIGKILL`, `StopTimeout=20` (container uses `--stop-timeout`; pod stop uses `--time=20`). Dependencies/integration: shutdown lifecycle commands. Risks/study: aggressive signal may skip graceful shutdown.

### `sysctl.container`
Purpose: multiple sysctl assignments mapping. Key config: space-separated and repeated `Sysctl=` -> repeated `--sysctl`. Dependencies/integration: runtime kernel tunables. Risks/study: disallowed sysctls in unprivileged contexts.

### `syslog.identifier.kube`
Purpose: user override of service syslog identifier. Key config: `[Service] SyslogIdentifier=mytest`. Dependencies/integration: service section override precedence over defaults. Risks/study: log routing/grep expectations.

### `target.build`
Purpose: build stage target selection. Key config: `Target=my-app` -> `--target`. Dependencies/integration: multi-stage Containerfile builds. Risks/study: missing stage names.

### `template-dependency@.container` / `template-dependency@.network` / `template-dependency@.volume`
Purpose: template-unit dependency and `%i` propagation across referenced network/volume mounts. Key config: `source=template-dependency@.volume`, `Network=template-dependency@.network`. Dependencies/integration: instance-aware service dependency translation (`@.service` units). Risks/study: instance token substitution correctness.

### `template@.container` / `template@instance.container`
Purpose: templated container unit behavior, default instance install symlinking, and instance-specific override merge. Key config: `DefaultInstance=default`; expected `--name systemd-%p_%i`; instance file modified by drop-in. Dependencies/integration: systemd template install + Quadlet merge order. Risks/study: drop-in precedence.

### `timezone.container`
Purpose: timezone option mapping. Key config: `Timezone=foo` -> `--tz foo`. Dependencies/integration: runtime tz configuration. Risks/study: invalid timezone strings.

### `tls-verify.build` / `tls-verify.image`
Purpose: TLS verification toggle for build/image pulls. Key config: `TLSVerify=no` -> `--tls-verify=false`. Dependencies/integration: registry transport security. Risks/study: insecure transport acceptance.

### `uid.volume` / `volume-uid-gid.volume`
Purpose: volume ownership option mapping via `User/Group` or explicit `UID/GID`; also service override behavior in `uid.volume`. Dependencies/integration: volume create execstart string builder + service merge. Risks/study: name resolution portability.

### `ulimit.container`
Purpose: repeated ulimit mapping. Key config: `Ulimit=nproc=...`, `cpu=...` -> repeated `--ulimit`. Dependencies/integration: runtime resource limits. Risks/study: host kernel enforcement differences.

### `unit-after-override.container` / `unit-after-override.image`
Purpose: clearing default `After=` by explicit empty assignment. Key config: `[Unit] After=` results in empty final key. Dependencies/integration: unit-merge semantics for empty override. Risks/study: ordering can unintentionally break startup deps.

### `user.container`
Purpose: user/group runtime mapping. Key config: `User=998`, `Group=999` -> `--user 998:999`. Dependencies/integration: run user identity. Risks/study: nonexistent IDs in image.

### `variant.build` / `variant.image`
Purpose: architecture variant selection. Key config: `Variant=arm/v7|arm/v5` -> `--variant`. Dependencies/integration: platform manifest selection/build targetting. Risks/study: unsupported variant names.

### `volume.build` / `volume.container` / `volume.pod`
Purpose: volume short syntax coverage with abs/rel paths, named volumes, Quadlet volume refs, empty-source form, specifier `%h`. Dependencies/integration: path resolution + quadlet dependency linking (`basic.volume` -> `systemd-basic`). Risks/study: relative path and SELinux suffix parsing.

### `volume.quadlet.build` / `volume.quadlet.servicename.build` / `volume.servicename.container` / `volume.servicename.pod`
Purpose: Quadlet volume reference resolution in build/container/pod, including service-name aliasing. Key config: `basic.volume` -> `systemd-basic`; `service-name.volume` -> `test-volume`; adds `Requires/After` on owning service. Dependencies/integration: cross-unit resolver. Risks/study: alias-to-resource-name drift.

### `workingdir-service.kube` / `workingdir-unit.kube` / `workingdir-yaml-abs.kube` / `workingdir-yaml-rel.kube`
Purpose: kube service working-directory resolution and precedence. Key config: explicit `[Service] WorkingDirectory` override, `SetWorkingDirectory=unit|yaml` deriving from unit dir or YAML parent path. Dependencies/integration: kube play execution cwd control. Risks/study: precedence between Service and Kube sections.

### `workingdir.container`
Purpose: container runtime working directory option mapping. Key config: `WorkingDir=%h` -> `--workdir %h`. Dependencies/integration: specifier pass-through to runtime arg. Risks/study: expansion timing and path validity.

---

**Cross-cut study notes for this group**
- Most files are translation-contract tests from Quadlet INI keys to podman CLI/systemd unit fields; strongest hotspots are parsers (quoting, continuation, escapes), cross-unit dependency resolution (`*.network|*.volume|*.build|*.image|*.pod`), and lifecycle command parity (`start/stop/stop-post/reload`).
- Negative tests are as important as positive ones: they lock schema constraints and high-quality diagnostics that users depend on.
- If expanding coverage, prioritize combinatorial areas: mount grammar, remap/userns conflicts, template-instance dependencies, and working-directory/file/yaml path derivation.

