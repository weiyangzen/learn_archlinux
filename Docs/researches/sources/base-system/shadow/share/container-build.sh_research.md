# Research: sources/base-system/shadow/share/container-build.sh

Source group: `group-004538-9ef5c416f46b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/share/.gitignore`

- **Purpose**: Excludes `ansible/build-out/` from version control, likely a generated output directory from the Ansible/container build workflow.
- **Important symbols/config**: Single ignore pattern `ansible/build-out/` (directory-scoped, relative to this `.gitignore` location).
- **Dependencies**: Implicitly tied to scripts/playbooks that write build artifacts under `share/ansible/build-out/`.
- **Integration role**: Keeps repository clean during repeated local/CI image/build runs by preventing transient artifacts from polluting diffs.
- **Risks**: If `build-out/` ever stores required reproducibility metadata, it could be silently untracked. Pattern is narrow (one path), so low blast radius.
- **Study notes**: Check whether `build-out/` is referenced by docs/CI and whether any non-generated files are expected there.

### `sources/base-system/shadow/share/container-build.sh`

- **Purpose**: Orchestrates Ansible-based container builds/tests across multiple Linux distributions (`alpine`, `debian`, `fedora`, `opensuse`).
- **Important symbols/config**:
  - `set -e`: fail-fast on command errors.
  - `cd "$(dirname "$0")/ansible"`: anchors execution to sibling `ansible/` directory.
  - `PRIVILEGED=false` default; toggled by `--privileged`.
  - Loop over distros and invoke:
    - `ansible-playbook playbook.yml`
    - `-i inventory.ini`
    - `-e distribution=<distro>`
    - `-e privileged_mode=<true|false>`
- **Dependencies**:
  - Runtime: `bash`, `ansible-playbook`.
  - Files: `ansible/playbook.yml`, `ansible/inventory.ini`.
  - Playbook logic must consume `distribution` and `privileged_mode` vars.
- **Integration role**: Acts as a thin multi-distro driver, likely used by maintainers/CI to validate shadow package/container behavior consistently across base systems.
- **Risks**:
  - No argument validation beyond `--privileged`; unknown flags are ignored silently.
  - Hardcoded distro list may drift from supported targets.
  - Sequential execution can be slow; one distro failure aborts all later runs due to `set -e`.
  - Assumes relative directory layout remains stable.
- **Study notes**:
  - Inspect `playbook.yml` for how `privileged_mode` changes task paths and security posture.
  - Verify inventory/playbook support all listed distributions.
  - Consider whether CI expects matrix/parallel behavior rather than this serial loop.

