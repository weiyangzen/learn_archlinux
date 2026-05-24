# Research: sources/base-system/shadow/share/ansible/roles/run_system_tests/tasks/main.yml

Source group: `group-004545-80982981b019`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/share/ansible/roles/run_system_tests/tasks/main.yml`

### Purpose
Runs system test suite from an Ansible role by bootstrapping a Python virtualenv, installing test requirements, and invoking `pytest` with multihost options.

### Important symbols / configuration
- `ansible.builtin.shell` with multiline Bash script: core execution mechanism.
- `set -ex`:
  - `-e` stops on first failing command.
  - `-x` prints command trace (useful for CI/debug logs).
- `pushd ../../tests/system`: assumes role execution context where this relative path exists.
- `PYTHONPATH="$(pwd)/../..:${PYTHONPATH}"`: injects project root for imports during tests.
- `python3 -m venv .venv` + `source .venv/bin/activate`: per-run local env setup.
- `pip3 install -r requirements.txt`: installs runtime test deps.
- `pytest --mh-config={{ mhc }} --mh-lazy-ssh -vvv`:
  - `mhc` is an Ansible variable expected to point to multihost config.
  - `--mh-lazy-ssh` and `--mh-config` imply a multihost/infra-aware pytest plugin.
- `exec 3>&1 1> >(tee pytest.log) 2>&1`: sends all output to console + `pytest.log`.

### Dependencies
- System tools: `/bin/bash`, `python3`, `pip3`.
- Python packages from `requirements.txt` (includes pytest and required plugins).
- Test directory layout: `tests/system` relative to role invocation location.
- Ansible variable: `mhc` must be defined upstream.

### Integration role
- Acts as the role’s main task entrypoint for system-test execution.
- Likely used in CI or validation playbooks after build/provision steps.
- Bridges Ansible orchestration to Python test harness.

### Risks / caveats
- Path fragility: `../../tests/system` depends on current working directory assumptions.
- Non-idempotent setup cost: recreates/overwrites `.venv` each run.
- Missing `set -o pipefail`: pipe/process-substitution failures may be less visible.
- `popd` may not run if earlier command fails due to `set -e`.
- `exec 3>&1` appears unused afterward (minor script noise).
- Requires network/package index access unless cached, which can hurt reproducibility.

### Study notes
- Confirm where `mhc` is defined (defaults/vars/inventory) and its schema.
- Check `tests/system/requirements.txt` for pinned versions to assess reproducibility.
- Verify which pytest plugin provides `--mh-*` flags and expected host config behavior.
- Review calling playbooks to validate working-directory assumptions for `pushd`.

