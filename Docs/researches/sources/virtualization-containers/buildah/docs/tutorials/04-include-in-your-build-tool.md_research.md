# Research: sources/virtualization-containers/buildah/docs/tutorials/04-include-in-your-build-tool.md

Source group: `group-027259-caad22270217`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/docs/tutorials/01-intro.md`
- **Purpose:** Introductory, end-to-end Buildah workflow for building OCI images from base images, from `scratch`, and from Dockerfiles/Containerfiles; also demonstrates portability to Podman and Docker.
- **Important symbols/config:** `buildah from/run/mount/copy/config/commit/push/inspect`; shell vars `container`, `newcontainer`, `scratchmnt`; rootless caveat with `buildah unshare`; special source `scratch`; Docker transport target `docker-daemon:`.
- **Dependencies:** Buildah plus `containers/image` and `containers/storage`; optional Podman, Docker daemon, CRI-O mention; distro package manager assumptions (`dnf`, Fedora/RHEL releasever examples).
- **Integration role:** Baseline tutorial that introduces concepts reused by later docs (registry push/pull, ONBUILD context, rootless constraints, Dockerfile compatibility).
- **Risks/limitations:** Examples are distro/version-sensitive (`--releasever`); rootless mount fails without namespace setup; disables best-practice minimalism if blindly copying package-manager steps into prod images; Docker daemon steps are demo-only and can mislead architecture choices.
- **Study notes:** Distinguish “working container” vs committed image; understand when `buildah run` needs explicit command vs image `CMD`; inspect metadata changes before/after `buildah config` + `commit`.

## `sources/virtualization-containers/buildah/docs/tutorials/02-registries-repositories.md`
- **Purpose:** Shows image movement between local storage and registries (local private registry and Docker Hub), then validation with Skopeo and Docker.
- **Important symbols/config:** `buildah push` with `docker://...`; `--tls-verify=false` for insecure local registry; `--creds` for auth; `buildah from` with alternate transports (`docker-daemon:`); `--pull-always`; local registry on `localhost:5000`.
- **Dependencies:** Buildah, Skopeo, optional Docker daemon, registry image (`registry`), local systemd for Docker start/stop.
- **Integration role:** Expands tutorial 1 by adding distribution workflows and transport syntax; demonstrates shared ecosystem of containers/* tools.
- **Risks/limitations:** Insecure TLS bypass in examples; credential exposure risk via CLI flags and shell history; old sample digests/timestamps are illustrative only; requires daemon management if validating via Docker.
- **Study notes:** Focus on transport prefixes and trust model differences; compare storage backends behavior before/after `rmi` and pull; practice least-privilege credential handling alternatives.

## `sources/virtualization-containers/buildah/docs/tutorials/03-on-build.md`
- **Purpose:** Explains ONBUILD behavior in Buildah and when it applies to derived images.
- **Important symbols/config:** ONBUILD via Dockerfile (`ONBUILD RUN ...`) and via `buildah config --onbuild=...`; mandatory Docker image format for ONBUILD (`--format=docker` or `BUILDAH_FORMAT=docker`); verification with `buildah inspect '{{.Docker.Config.OnBuild}}'`.
- **Dependencies:** Buildah, Fedora base images, optional Podman mention; reuse of `runecho.sh` from tutorial 1.
- **Integration role:** Adds advanced image-templating semantics on top of prior build fundamentals; ties Buildah CLI to Dockerfile-compatible metadata behavior.
- **Risks/limitations:** Key compatibility gotcha: OCI images do not carry ONBUILD; hidden build-time side effects in derived images can reduce transparency; multi-step ONBUILD chains can complicate debugging/reproducibility.
- **Study notes:** Track exactly when ONBUILD triggers (during `FROM` of child build); compare Dockerfile-driven vs imperative Buildah flow for same result.

## `sources/virtualization-containers/buildah/docs/tutorials/04-include-in-your-build-tool.md`
- **Purpose:** Developer-facing guide for embedding Buildah as a Go library in custom build tooling.
- **Important symbols/config:** Core APIs: `buildah.NewBuilder`, `Builder.Add`, `Builder.Run`, `Builder.SetCmd`, `Builder.Commit`; storage setup via `storage.DefaultStoreOptions/GetStore`; parse image refs via `image/v5/storage`; rootless bootstrap with `buildah.InitReexec()` and `unshare.MaybeReexecUsingUserNamespace(false)`; run defaults from `config.Default()` and `parse.IsolationOption("")`.
- **Dependencies:** Go modules plus native libs (`btrfs`, `gpgme`, `passt` packages vary by distro); `go.podman.io/*` modules (`buildah`, `storage`, `common`, `image`).
- **Integration role:** Bridges CLI concepts into programmable API usage for internal build systems/CI tools.
- **Risks/limitations:** Sample uses older base image tag (`node:12-alpine`); panic-based error handling is tutorial-grade only; rootless/reexec behavior can break if omitted; distro-specific dev package names can block setup.
- **Study notes:** Map each API call to equivalent CLI command; ensure lifecycle cleanup (`defer builder.Delete()`, store shutdown); validate isolation/capabilities defaults before production use.

## `sources/virtualization-containers/buildah/docs/tutorials/05-openshift-rootless-build.md`
- **Purpose:** Operational tutorial for running Buildah rootlessly inside OpenShift to build/push images.
- **Important symbols/config:** OpenShift objects (`ImageStream`, `ServiceAccount`, `ReplicationController`); SCC assignment `anyuid`; container tweaks for rootless (`/etc/subuid`,`/etc/subgid`, `BUILDAH_ISOLATION=chroot`, overlay storage config, `emptyDir` mount at containers storage path); registry auth via `oc whoami -t | buildah login`.
- **Dependencies:** OpenShift CLI/API, OpenShift internal/external registry, Buildah stable image, proper SCC permissions, volume support.
- **Integration role:** Connects Buildah build mechanics with cluster-native CI/build environments and security context constraints.
- **Risks/limitations:** `anyuid` broadens privileges; `--tls-verify=false` weakens transport security; tutorial pins tested versions (OpenShift 4.16 / Buildah 1.36.0) so drift is likely; uses deprecated-style RC instead of newer controllers.
- **Study notes:** Verify pod SCC annotation and `buildah info` storage driver/rootless flags; understand why `chroot` isolation is set; treat mounted output/script volumes as key pattern for controlled build IO.

## `sources/virtualization-containers/buildah/docs/tutorials/README.md`
- **Purpose:** Index page linking the tutorial sequence and summarizing each topic.
- **Important symbols/config:** Relative links to `01`–`05` tutorial files and key anchor links.
- **Dependencies:** Depends on consistency and availability of the linked tutorial docs.
- **Integration role:** Entry point/navigation layer for the tutorial set; establishes learning progression from basics to registries, ONBUILD, library embedding, and OpenShift rootless builds.
- **Risks/limitations:** Link rot risk if files/anchors change; summary text can lag behind detailed tutorials.
- **Study notes:** Use as curriculum map; read in listed order for conceptual continuity.

