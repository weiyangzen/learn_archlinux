# Research: sources/virtualization-containers/buildah/docs/buildah.1.md

Source group: `group-027255-71f6e51dbc7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/docs/buildah.1.md`

### Purpose
Top-level man page for the `buildah` CLI. It defines global behavior (what Buildah does, global flags, env handling), then serves as an index into subcommand-specific man pages.

### Important symbols / configuration
- Core invocation: `buildah [OPTIONS] COMMAND [ARG...]`.
- Global runtime/storage controls:
  - `--cgroup-manager` (`systemd`/`cgroupfs`) with compatibility caveat across previously created containers.
  - Storage paths: `--root`, `--runroot`, `--imagestore`, `--transient-store`.
  - Driver tuning: `--storage-driver`, `--storage-opt` (overrides defaults and can nullify `storage.conf` defaults unless re-specified).
- Registry/name resolution controls:
  - `--registries-conf`, `--registries-conf-dir`, `--short-name-alias-conf`.
- User namespace ID mapping:
  - `--userns-uid-map`, `--userns-gid-map`, with rootless-relative mapping semantics noted.
- Logging/version/help:
  - `--log-level`, `--help/-h`, `--version/-v`.
- Env behavior:
  - Variables from `containers.conf(5)` `[engine].env`, overridable by shell env at command invocation.

### Dependencies and related files
- Config/manpage ecosystem dependencies:
  - `containers.conf(5)`, `containers-storage.conf(5)`, `containers-registries.conf(5)`, `containers-mounts.conf(5)`.
  - Host files/dirs: `/etc/containers/storage.conf`, `/etc/containers/registries.conf`, `/etc/containers/registries.d`, `/usr/share/containers/mounts.conf`, optional `/etc/containers/mounts.conf`.
  - UID/GID mapping tools: `newuidmap(1)`, `newgidmap(1)`.
- Command surface links to many subordinate docs (`buildah-build(1)`, `buildah-run(1)`, etc.), making this page a hub.

### Integration role
- Entry-point documentation for users and automation invoking Buildah.
- Establishes global option semantics inherited across subcommands.
- Connects Buildah behavior to shared `containers/*` configuration, which is important in mixed-tool environments (Podman/Buildah/Skopeo using shared storage/config patterns).

### Risks / gotchas
- Option override precedence is easy to misapply:
  - `--storage-driver` can invalidate configured storage options unless `--storage-opt` is also provided.
  - CLI registry/config path overrides can bypass system policy unintentionally.
- Cgroup manager mismatch can break commands on existing containers.
- Rootless UID/GID mapping interpretation differs from rootful; high risk of ownership surprises.
- `--transient-store` implies reboot-time cleanup requirements; can leave metadata lifecycle issues if misunderstood.
- `mounts.conf` note: content is copied into container storage (not direct bind mount), which may surprise users expecting live host linkage.

### Study notes
- Read this file first, then drill into command-specific man pages by workflow (`from` → `run`/`copy` → `commit`/`build` → `push`).
- Keep a mental model of config precedence: system config → env vars → CLI flags.
- For troubleshooting, prioritize inspecting storage/cgroup/userns flags because they affect most subcommands globally.

