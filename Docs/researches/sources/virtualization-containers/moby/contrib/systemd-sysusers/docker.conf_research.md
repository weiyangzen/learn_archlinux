# Research: sources/virtualization-containers/moby/contrib/systemd-sysusers/docker.conf

Source group: `group-032383-ca3ef7abb7d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/contrib/systemd-sysusers/docker.conf`

**Purpose**
- Defines a `systemd-sysusers` rule to create/ensure the `docker` Unix group exists.

**Important symbols / configuration**
- `g docker -`
  - `g`: create/manage a group entry.
  - `docker`: group name.
  - `-`: no fixed GID requested (allocator/default policy decides).

**Dependencies**
- Consumed by `systemd-sysusers` tooling during package install/boot-time user/group setup.
- Security meaning depends on Docker daemon socket permissions and host policy (as referenced in the in-file Docker docs links).

**Integration role**
- Supports Docker packaging/system integration by guaranteeing the expected `docker` group is present for non-root daemon access patterns.
- Works with socket/file ownership settings elsewhere (not shown here) that grant group members access to Docker daemon APIs.

**Risks**
- Explicitly high privilege: membership in `docker` is effectively root-equivalent on many systems.
- Over-broad group assignment can become a host-compromise path.

**Study notes**
- Treat this as a security-sensitive identity primitive, not a convenience-only group.
- Follow-up audit targets: who gets added to `docker`, how `/var/run/docker.sock` is owned/mode-set, and whether rootless Docker is used as a safer alternative.

