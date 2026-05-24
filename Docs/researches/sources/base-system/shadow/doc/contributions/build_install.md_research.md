# Research: sources/base-system/shadow/doc/contributions/build_install.md

Source group: `group-004425-e9bfe2df0512`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/doc/contributions/build_install.md`

- **Purpose**: Contributor runbook for building/installing shadow locally or in containers, with emphasis on safer disposable environments.
- **Important symbols/config**: `./autogen.sh --without-selinux --enable-man --with-yescrypt`, `make -j4`, `make install`, `share/ansible/playbook.yml`, `share/ansible/inventory.ini`, `share/container-build.sh`, `--privileged`, `privileged_mode=true`.
- **Dependencies**: Distro build deps (`apt-get build-dep shadow`, `dnf builddep shadow-utils`), Ansible, container runtime (`docker` commands shown).
- **Integration role**: Canonical entrypoint referenced by CI and tests docs for reproducing build/test environments locally.
- **Risks**: `make install` can alter host; privileged container mode can cross kernel boundary (mounts/BTRFS/loop devices) and should only run in disposable systems.
- **Study notes**: Unprivileged mode is default and preferred; CI-aligned dependency discovery can come from `.github/workflows/runner.yml`; troubleshooting expects containers to remain for post-failure inspection.

## FILE: `sources/base-system/shadow/doc/contributions/ci.md`

- **Purpose**: High-level map of CI gates for PR quality control.
- **Important symbols/config**: CI areas: build/install matrix, Bash system tests, Python system tests, static analysis tools `CodeQL` and Differential ShellCheck.
- **Dependencies**: Links out to local reproduction docs (`build_install.md`, `tests.md`) and third-party analysis actions.
- **Integration role**: Connects contributor workflows to merge requirements (“green CI” standard).
- **Risks**: Legacy Bash tests are environment-specific (Ubuntu VM), so local parity may differ from Python cross-distro checks.
- **Study notes**: Treat this as an index page; detailed execution is intentionally delegated to build/tests docs.

## FILE: `sources/base-system/shadow/doc/contributions/coding_style.md`

- **Purpose**: Language-specific style policy for C source and Python system-test code.
- **Important symbols/config**: C style references (man-pages + Linux kernel style), tab indentation, Python standards (`PEP 8`, `from __future__ import annotations`, type hints like `str | None`, 119-char line length), naming patterns (`test_<command>.py`, `test_<command>__...`), AAA structure.
- **Dependencies**: Python quality toolchain (`flake8`, `pycodestyle`, `isort`, `black`, `mypy`), config in `tests/system/pyproject.toml`.
- **Integration role**: Governs review acceptance and keeps tests/framework code consistent with CI lint/type gates.
- **Risks**: Style-only mass rewrites are explicitly discouraged (downstream porting friction); nonconforming Python code will likely fail CI.
- **Study notes**: Error handling guidance points to explicit failures (`ProcessError`) and structured logging in `tests/system/framework/`.

## FILE: `sources/base-system/shadow/doc/contributions/introduction.md`

- **Purpose**: New-contributor onboarding for Git/GitHub workflow and project-specific docs.
- **Important symbols/config**: Fork/clone flow, extra remote (`git remote add $ghusername ...`), identity setup (`git config user.name/user.email`), signed commits (`git commit -s`), branch/PR flow.
- **Dependencies**: GitHub account, git tooling, linked kernel commit-message guidance.
- **Integration role**: Top-level navigation hub into build, tests, CI, releases, and license policies.
- **Risks**: Uses `git push ... --force`; contributors must handle force-push carefully on shared branches.
- **Study notes**: “Nutshell” intentionally minimal; deeper behavior and standards are in linked contribution pages.

## FILE: `sources/base-system/shadow/doc/contributions/license.md`

- **Purpose**: Declares default licensing expectations for new submissions.
- **Important symbols/config**: Default license is `BSD-3-Clause` via `../../COPYING`; maintainers may reject incompatible licenses.
- **Dependencies**: Per-file license headers/tags for legacy code.
- **Integration role**: Legal gate for contribution acceptance.
- **Risks**: Assuming uniform license across old files is unsafe; must verify file-level tags when modifying legacy code.
- **Study notes**: Short policy page; pairs with repository `COPYING` for exact terms.

## FILE: `sources/base-system/shadow/doc/contributions/releases.md`

- **Purpose**: Sets release cadence expectation and release artifact location.
- **Important symbols/config**: No fixed schedule; milestone-driven releases; canonical release feed is GitHub Releases.
- **Dependencies**: GitHub release infrastructure.
- **Integration role**: Signals that contribution timing should align with milestone completion, not calendar deadlines.
- **Risks**: Lack of time-based cadence can complicate planning for downstream packagers.
- **Study notes**: Minimal policy; operational details are external (release notes/pages).

## FILE: `sources/base-system/shadow/doc/contributions/tests.md`

- **Purpose**: Comprehensive testing handbook spanning unit tests, Bash system tests, and Python multihost system tests.
- **Important symbols/config**: Unit tests via `cmocka` (`make check`); Bash tests `cd tests && ./run_all`; Python execution with `pytest --mh-config=mhc.yaml --mh-lazy-ssh -v`; privileged path via `mhc-privileged.yaml`; required container name `builder`; artifact dir `tests/system/artifacts/`; key markers (`@pytest.mark.topology`, `@pytest.mark.builtwith`, `@pytest.mark.parametrize`).
- **Dependencies**: `pytest`, `pytest-mh`, `jc`, Python venv + `requirements.txt`, container/VM test environment, `mhc.yaml`/`mhc-privileged.yaml`.
- **Integration role**: Core quality and regression strategy; referenced by CI doc and aligned with container build workflow.
- **Risks**: Bash tests can destabilize host; privileged Python tests can affect host if isolation is wrong (mounts/loop/BTRFS/disk usage/orphan mounts); environment mismatch (`mhc.yaml` vs actual topology) causes misleading failures.
- **Study notes**: Strong project direction is toward Python framework for new tests; unprivileged-first principle is explicit; framework provides automatic backup/restore of critical system files and artifact capture for debugging.

