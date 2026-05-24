# Research: sources/base-system/shadow/share/ansible/roles/build_container/tasks/main.yml

Source group: `group-004541-7cfeb443460a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/share/ansible/roles/build_container/tasks/main.yml`

### Purpose
Defines a minimal Ansible task sequence to provision a Podman-based build container and copy the Shadow source tree into it at `/usr/local/src/shadow`.

### Important symbols / configuration
- `image[distribution]`: image selector keyed by distro; used both for pull and container creation.
- `container_name | default('builder')`: target container identity across all steps.
- `privileged | default(false)`: controls container privilege mode and task label text.
- Hardcoded in-container paths:
  - `/usr/local/src`
  - `/usr/local/src/shadow`
- Runtime command: `sleep 1d` keeps container alive for later exec/copy operations.

### Dependencies
- Ansible collections/modules:
  - `containers.podman.podman_image`
  - `containers.podman.podman_container`
  - `ansible.builtin.shell`
- Host tooling assumed by shell step:
  - `podman` CLI available in PATH.
- Variable inventory/group_vars expected:
  - `image`
  - `distribution`
  - optional `container_name`, `privileged`.

### Integration role
Acts as the setup phase of a larger build workflow:
1. Ensures the build image exists locally.
2. Starts a long-lived builder container.
3. Replaces source in container with host repo content (`podman cp ../../ ...`), enabling subsequent compile/package tasks to run inside a controlled environment.

### Risks / caveats
- Uses `shell` with direct `podman` commands instead of native Ansible modules for file sync; weaker idempotency and error granularity.
- `rm -rf /usr/local/src/shadow` is destructive by design.
- Relative path `../../` is context-sensitive to execution directory; easy to break if role invocation context changes.
- Long-running `sleep 1d` container may linger if cleanup is not handled elsewhere.
- Privileged mode toggle can materially expand attack surface when enabled.

### Study notes
- Verify where `image`/`distribution` are defined and valid keys for all target distros.
- Check follow-on tasks for container cleanup and build execution entrypoints.
- Consider whether `podman cp ../../` intentionally copies full repo parent content vs expected source root.
- If reliability matters, evaluate replacing shell copy logic with a more idempotent Ansible pattern.

