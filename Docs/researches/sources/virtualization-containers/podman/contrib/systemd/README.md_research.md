# Research: sources/virtualization-containers/podman/contrib/systemd/README.md

Source group: `group-034607-83d0824decb0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/contrib/systemd/README.md`

### Purpose
Documents how to configure Podman’s API service with `systemd` socket activation in two modes:
- system-wide (`root`)
- per-user/rootless (`--user`)

### Important symbols / configuration
- Unit files: `podman.service`, `podman.socket`
- System unit path: `/etc/systemd/system`
- User unit path: `~/.config/systemd/user`
- Activation flow:
  - `systemctl daemon-reload` (system mode)
  - `systemctl enable ...socket`
  - `systemctl start ...socket`
  - `systemctl status ...socket ...service`
- Socket endpoints:
  - Root: `/run/podman/podman.sock`
  - Rootless: `/run/user/$(id -u)/podman/podman.sock`
- Template placeholder: `@@PODMAN@@` in `podman.service` must be replaced with real binary path (example: `/usr/bin/podman`)
- References external sample unit files in upstream Podman repo.

### Dependencies
- `systemd` (system and user managers)
- Podman binary present and path-resolvable
- Valid unit files (`podman.service` / `podman.socket`)
- Host support for Unix domain sockets at the expected runtime paths

### Integration role
Acts as operational glue between Podman’s APIv2 service (libpod API endpoint) and `systemd` socket activation. It enables on-demand startup and stable socket location for clients that talk to Podman’s API.

### Risks / pitfalls
- Forgetting `daemon-reload` after unit file install (system mode)
- Not replacing `@@PODMAN@@` with actual binary path
- Installing units in wrong directory (`system` vs `user`)
- Assuming service readiness without checking `systemctl status`
- Client misconfiguration if using wrong socket path for root vs rootless mode

### Study notes
- Distinguish lifecycle commands for system manager vs user manager (`systemctl` vs `systemctl --user`).
- Track root/rootless socket path differences; they are central for API client connectivity.
- This README is procedural and intentionally minimal; detailed unit semantics live in the linked upstream sample files.

