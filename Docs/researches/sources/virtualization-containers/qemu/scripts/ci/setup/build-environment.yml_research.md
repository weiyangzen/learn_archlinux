# Research: sources/virtualization-containers/qemu/scripts/ci/setup/build-environment.yml

Source group: `group-036621-5e5b0f9a88fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/scripts/ci/setup/.gitignore`
- **Purpose:** Keeps local/generated setup artifacts out of version control.
- **Important symbols/configuration:** Ignores `inventory` and `vars.yml`.
- **Dependencies:** Matches filenames expected by nearby templates (`inventory.template`, `vars.yml.template`).
- **Integration role:** Supports per-host CI setup customization without committing secrets/host-specific config.
- **Risks:** If users accidentally edit templates directly instead of generated files, sensitive values could be committed.
- **Study notes:** Confirms intended workflow: copy templates to real files, then run playbooks.

## FILE: `sources/virtualization-containers/qemu/scripts/ci/setup/build-environment.yml`
- **Purpose:** Ansible playbook to provision build prerequisites for QEMU on supported Debian-family systems.
- **Important symbols/configuration:**
  - Version gate: asserts Ansible `>=2.8`.
  - OS-conditional package file selection:
    - Ubuntu 24.04: `ubuntu/ubuntu-2404-{{ architecture }}.yaml`
    - Debian: `debian/debian-{{ major_version }}-{{ architecture }}.yaml`
  - `include_vars` loads `packages`, then `package` installs them.
- **Dependencies:**
  - Ansible facts (`distribution`, `distribution_version`, `distribution_major_version`, `architecture`).
  - Package list YAML files generated/refreshed externally (`make lcitool-refresh` comment).
  - Apt/package manager availability on target hosts.
- **Integration role:** Base environment bootstrap for CI/build hosts before running QEMU builds/tests.
- **Risks:**
  - Explicit Ubuntu support is pinned to `24.04`; other Ubuntu versions won’t set `package_file`.
  - Uses `package_file is exists` checks; missing package list silently skips install path.
  - `upgrade: yes` may introduce host drift versus reproducible pinned environments.
- **Study notes:** Core logic is data-driven by OS/arch package manifests; investigate those manifest files for exact toolchain coverage.

## FILE: `sources/virtualization-containers/qemu/scripts/ci/setup/gitlab-runner.yml`
- **Purpose:** Ansible playbook to install, register, and enable `gitlab-runner` service.
- **Important symbols/configuration:**
  - Loads `vars.yml` (token, server URL, arch mapping).
  - Early token validity guard via `failed_when`.
  - Creates `gitlab-runner` user/group; adds user to `kvm`.
  - Derives:
    - `gitlab_runner_os` from `ansible_facts["system"]|lower`
    - `gitlab_runner_arch` via `ansible_to_gitlab_arch[...]`
  - Installs runner via GitLab package repo scripts (`script.deb.sh`/`script.rpm.sh`), then registers runner with `--executor shell`.
- **Dependencies:**
  - External network access to `packages.gitlab.com`.
  - Privileged execution (user/group creation, package install, service install/start).
  - Valid GitLab registration token and URL in `vars.yml`.
  - Supported distro branches: Ubuntu/Debian/CentOS.
- **Integration role:** Turns provisioned host into a runnable GitLab CI executor for QEMU jobs.
- **Risks:**
  - Uses remote shell scripts and `shell` tasks; supply-chain and idempotency concerns.
  - `register` command not guarded for re-runs (may create duplicate registrations/fail noisily).
  - `shell` executor has broad host access; higher security exposure than isolated executors.
  - Arch mapping key miss would fail fact resolution.
- **Study notes:** Service install task handles “already exists” stderr explicitly, indicating intended partial idempotency. Token handling relies on local file hygiene rather than secret manager integration.

## FILE: `sources/virtualization-containers/qemu/scripts/ci/setup/inventory.template`
- **Purpose:** Minimal Ansible inventory template targeting local machine.
- **Important symbols/configuration:** Single host entry: `localhost`.
- **Dependencies:** Meant to be copied to ignored `inventory` file used by playbook invocations.
- **Integration role:** Default quick-start inventory for local bootstrap/testing.
- **Risks:** If used as-is without connection vars, behavior depends on caller defaults (local vs SSH context).
- **Study notes:** Indicates setup scripts are designed to be runnable on a standalone CI host directly.

## FILE: `sources/virtualization-containers/qemu/scripts/ci/setup/vars.yml.template`
- **Purpose:** Template for operator-provided variables required by `gitlab-runner.yml`.
- **Important symbols/configuration:**
  - `gitlab_runner_server_url` default `https://gitlab.com`.
  - `ansible_to_gitlab_arch` mapping: `x86_64->amd64`, `aarch64->arm64`, `s390x->s390x`.
  - `gitlab_runner_authentication_token` placeholder requiring replacement.
- **Dependencies:** Consumed via `vars_files` in `gitlab-runner.yml`.
- **Integration role:** Central config surface for registration target and architecture translation.
- **Risks:**
  - Contains secret token in plaintext file unless alternative secret handling is added.
  - Missing arch entries can break runner setup on unsupported architectures.
- **Study notes:** Placeholder token plus `.gitignore` strategy suggests manual secret injection workflow; review team process for secure token distribution/rotation.

