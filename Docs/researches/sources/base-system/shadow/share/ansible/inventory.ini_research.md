# Research: sources/base-system/shadow/share/ansible/inventory.ini

Source group: `group-004539-54a9445be42a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/share/ansible/inventory.ini`

### Purpose
Defines two static Ansible inventory hosts used as Podman container targets for builds/tests.

### Important symbols / configuration
- `builder ansible_connection=containers.podman.podman`
- `builder-privileged ansible_connection=containers.podman.podman`
- Key setting: `ansible_connection=containers.podman.podman` routes task execution through Ansible’s Podman container connection plugin rather than SSH.

### Dependencies
- Ansible collection/plugin providing `containers.podman.podman`.
- Local Podman runtime and container availability matching host names.

### Integration role
Provides canonical hostnames referenced by playbook logic (`builder` vs `builder-privileged`) and aligns with runtime host registration in `playbook.yml`.

### Risks
- Plugin/collection missing or version mismatch breaks all container-targeted plays.
- Hostname drift between inventory and dynamically added hosts can cause split targeting/confusion.

### Study notes
- Confirm whether this static inventory is primarily fallback/documentation, since `playbook.yml` also adds runtime hosts dynamically.
- Check where `privileged_mode` is set to understand when each host is expected.

---

## FILE: `sources/base-system/shadow/share/ansible/playbook.yml`

### Purpose
Orchestrates end-to-end CI flow:
1. Start either privileged or unprivileged build container.
2. Register that container as an Ansible target.
3. Run CI role inside container.
4. Run system tests from localhost with mode-specific config.

### Important symbols / configuration
- `privileged_mode | default(false) | bool`: central mode switch.
- `container_name`: resolves to `builder` or `builder-privileged`.
- `image` map (`fedora`, `alpine`, `debian`, `opensuse`) defines candidate base images; usage not shown here (likely consumed by `build_container` role).
- `ansible.builtin.add_host` creates `build_target` group dynamically with Podman connection.
- Roles:
  - `build_container` with vars `privileged`, `name`
  - `ci_run` on `build_target`
  - `run_system_tests` with `mhc` file switch (`mhc.yaml` vs `mhc-privileged.yaml`)

### Dependencies
- Roles: `build_container`, `ci_run`, `run_system_tests` must exist and accept provided vars.
- Ansible built-in `add_host`.
- Podman connection plugin and local container engine.
- External config files referenced via `mhc` variable.

### Integration role
Acts as CI/test pipeline coordinator, linking container lifecycle, in-container CI execution, and host-driven system test execution under one mode-aware flow.

### Risks
- If `build_container` fails to create expected container name, `ci_run` targeting `build_target` will fail.
- `gather_facts: false` in CI run may break tasks that implicitly rely on facts.
- `image` map appears defined but not directly referenced in this file; risk of dead config or hidden coupling via role defaults/vars.
- Privileged mode toggling affects both container behavior and test config; inconsistent handling across roles can produce false positives/negatives.

### Study notes
- Inspect role internals to confirm:
  - how `image` is consumed,
  - whether container teardown/cleanup is handled,
  - required vars/defaults for each role.
- Trace where `privileged_mode` is injected (CLI extra vars, CI pipeline vars, or inventory/group vars).
- Validate `mhc*.yaml` schemas and behavioral differences to understand privileged test deltas.

