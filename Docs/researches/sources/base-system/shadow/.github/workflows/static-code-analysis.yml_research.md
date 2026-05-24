# Research: sources/base-system/shadow/.github/workflows/static-code-analysis.yml

Source group: `group-004423-c61d2026d948`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/.github/workflows/runner.yml`

- **Purpose**
  - Main CI workflow for build/test validation across host runners and containerized distro environments.
  - Covers normal build path, tarball (`make dist`) integrity, and Ansible-driven container test matrix.

- **Important symbols / configuration**
  - Triggered on `push`/`pull_request` to `master`, plus `workflow_dispatch`.
  - `build` job matrix: `ubuntu-latest`, `ubuntu-22.04`.
  - Build config flags: `./autogen.sh --without-selinux --disable-man --with-yescrypt`.
  - Executes: `make`, `make check`, staged install to `DESTDIR=${HOME}/rootfs`, then `sudo make install`.
  - TTY-sensitive test step uses `shell: script -q -e -c "bash {0}"` and runs `tests/run_some` with `sudo`.
  - `dist-build` validates generated release tarball can reconfigure/build/test (`./configure --disable-logind`).
  - `container-build` matrix: distro `{alpine,debian,fedora,opensuse}` × `privileged {false,true}`, driven by `share/ansible/playbook.yml`.
  - Artifact upload always runs (`if: always()`) and captures logs/config/test artifacts for debugging.

- **Dependencies**
  - Local composite action: `./.github/actions/install-dependencies`.
  - Toolchain/autotools (`autoreconf`, `autogen.sh`, `make`), `sudo` availability.
  - Python 3.11 setup for container job and system `ansible` install via `apt`.
  - Ansible inventory/playbook under `share/ansible/`.

- **Integration role**
  - Serves as the broad compatibility gate: host build correctness, packaging sanity, and cross-distro container behavior.
  - Artifact retention integrates with failure triage workflow by preserving `config.log`, build logs, and system test outputs.

- **Risks / weak points**
  - Branch filter is `master` only; repos using another default branch would not trigger.
  - Uses mutable runner labels (`ubuntu-latest`) and older action pins (`checkout@v3`) in places, increasing drift risk.
  - `sudo make install` and privileged container mode increase surface for environment-specific failures.
  - Debug step emits full `env`/process info; useful for diagnosis but may expose noisy/sensitive runtime metadata.

- **Study notes**
  - Compare host `build` flags vs `dist-build` flags (`--with-yescrypt` vs `--disable-logind`) to understand test coverage gaps.
  - Inspect `tests/run_some` and `share/ansible/playbook.yml` to map exactly which test suites run per matrix dimension.
  - Treat uploaded artifacts as primary source for reproducing CI-only failures.

## `sources/base-system/shadow/.github/workflows/static-code-analysis.yml`

- **Purpose**
  - Dedicated static analysis/linting pipeline: C/C++ security-quality scanning (CodeQL), shell script delta checks, and Python style/type checks for system tests.

- **Important symbols / configuration**
  - Triggered on `push`/`pull_request` to `master` and daily cron `0 0 * * *` (midnight UTC).
  - `codeql` job:
    - Permissions: `security-events: write`.
    - Initializes CodeQL for `cpp` with `+security-and-quality` query pack.
    - Configures with `./autogen.sh --without-selinux --disable-man`, parallel build via detected CPU count.
  - `differential-shellcheck`:
    - Requires full git history (`fetch-depth: 0`) for diff-based checks.
    - Uses `redhat-plumbers-in-action/differential-shellcheck@v3`, severity `warning`.
  - `python-linter` (under `tests/system`):
    - Creates local venv and installs `flake8`, `pycodestyle`, `isort`, `black`, `mypy`.
    - Each lint/type step guarded with `if: always()` so all reports appear even if one fails.
    - Runs `mypy --install-types --non-interactive tests`.

- **Dependencies**
  - Same local dependency installer action for native build prerequisites.
  - GitHub CodeQL actions (`init@v2`, `analyze@v2`).
  - Python toolchain + pip packages from `tests/system/requirements.txt`.
  - Network/package manager availability (`apt-get update`, pip installs).

- **Integration role**
  - Complements runtime CI by enforcing non-functional quality gates: security analysis, script hygiene on changed shell code, and Python maintainability in system-test infrastructure.
  - Scheduled run can catch latent issues even without recent code changes.

- **Risks / weak points**
  - Mixed action versions (`checkout@v3` and `checkout@v4`) may create maintenance inconsistency.
  - `pip3 install` without explicit version pinning for lint tools can produce non-deterministic failures over time.
  - Daily schedule load may increase noise if lint/type baselines are unstable.
  - `master`-only triggers may miss analysis if default branch differs.

- **Study notes**
  - Review repository-level CodeQL config (if present) to see whether custom query suppressions/paths exist.
  - Check `tests/system` typing configuration (`mypy.ini`/`pyproject.toml`) to understand expected strictness.
  - Differential ShellCheck only analyzes changed shell content; pair with periodic full-shell lint if broader coverage is needed.

