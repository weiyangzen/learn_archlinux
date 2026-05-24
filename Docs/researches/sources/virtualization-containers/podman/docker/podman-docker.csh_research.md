# Research: sources/virtualization-containers/podman/docker/podman-docker.csh

Source group: `group-034615-af1cdbaac790`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/docker/docker.in`

**Purpose**
- Tiny Docker CLI shim: prints a one-time-ish compatibility notice, then hands all args to `podman`.

**Important symbols/configuration**
- `ETCDIR`: checked for `${ETCDIR}/containers/nodocker` to suppress warning.
- `XDG_CONFIG_HOME` / `$HOME/.config`: user-level `containers/nodocker` also suppresses warning.
- `BINDIR`: used to `exec ${BINDIR}/podman "$@"`.
- `"$@"`: preserves original Docker CLI arguments.

**Dependencies**
- POSIX `sh`.
- Runtime presence of Podman binary at `${BINDIR}/podman`.
- Shell env variables injected by packaging/build system (`ETCDIR`, `BINDIR`).

**Integration role**
- Acts as `/usr/bin/docker`-style entrypoint in `podman-docker` compatibility packages.
- Moves users/tools from Docker CLI invocation style to Podman backend with minimal friction.

**Risks**
- If `ETCDIR`/`BINDIR` are unset or wrong, warning path or exec target can break.
- Warning suppression relies on sentinel files; automation may see noisy stderr if not configured.
- Behavioral mismatch between Docker and Podman CLI can still surface despite shim.

**Study notes**
- `.in` indicates template substitution during build/install.
- `exec` replaces shell process, so exit code/signals should reflect Podman directly.

---

## `sources/virtualization-containers/podman/docker/podman-docker.csh`

**Purpose**
- `csh`/`tcsh` init snippet to set `DOCKER_HOST` for Docker-compatible clients to Podman socket.

**Important symbols/configuration**
- Early exit if `DOCKER_HOST` already set: `if ($?DOCKER_HOST) exit`.
- Root path: `unix:///run/podman/podman.sock` when `"$euid" == 0`.
- Rootless path: `unix://$XDG_RUNTIME_DIR/podman/podman.sock` when `XDG_RUNTIME_DIR` exists.

**Dependencies**
- C-shell environment and startup sourcing path.
- Podman socket activation/location conventions.
- `euid` and `XDG_RUNTIME_DIR` shell variables.

**Integration role**
- Complements the CLI shim by ensuring Docker API clients (not just CLI invocations) point at Podman service.

**Risks**
- Uses `exit`; if sourced in an unexpected context it may terminate current shell/script flow.
- Assumes `euid` is available and comparable as used in this shell.
- If rootless socket not active, clients still fail even with variable set.

**Study notes**
- Mirrors logic in `podman-docker.sh`; shell-specific parity is intentional for multi-shell environments.

---

## `sources/virtualization-containers/podman/docker/podman-docker.sh`

**Purpose**
- Bourne-shell init snippet that sets `DOCKER_HOST` only when unset, targeting Podman socket.

**Important symbols/configuration**
- Guard: `if [ -z "${DOCKER_HOST-}" ]; then ... fi`.
- Root user (`id -u == 0`): `DOCKER_HOST=unix:///run/podman/podman.sock`.
- Non-root with `XDG_RUNTIME_DIR`: `DOCKER_HOST=unix://$XDG_RUNTIME_DIR/podman/podman.sock`.
- Uses `export` so child processes inherit value.

**Dependencies**
- POSIX/Bourne-compatible shell.
- `id` command.
- Podman socket at standard root/rootless paths.

**Integration role**
- Environment bootstrap for Docker-compatible tooling (`docker-compose`, SDK clients, etc.) to talk to Podman API socket.

**Risks**
- Silent no-op for non-root users lacking `XDG_RUNTIME_DIR`; clients may default elsewhere and fail.
- If socket path conventions change, hardcoded URIs become stale.
- Does not verify socket existence before export.

**Study notes**
- Conservative design: does not override an explicit `DOCKER_HOST`, allowing user/site policy precedence.
- Together with shim scripts, this forms the core of Podman’s Docker-compat UX layer.

