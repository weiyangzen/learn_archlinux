# Research: sources/multimedia/ffmpeg/.forgejo/workflows/autolabel.yml

Source group: `group-023263-dd32b91f3445`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/.forgejo/workflows/autolabel.yml`
- **Purpose:** Auto-manage labels on PRs/issues/comments using file-change rules plus title matching.
- **Important symbols/config:**
  - Triggers: `pull_request_target`, `issues`, `issue_comment` with broad type coverage.
  - Guard: `if: github.event.sender.login != 'ffmpeg-devel'` (skip bot/self-actor).
  - File-based labeling: `actions/labeler@v6` with `.forgejo/labeler/labeler.yml`, `sync-labels: true`.
  - Title-based labeling: `actions/github-script@v8` loading `.forgejo/labeler/labeler.js`.
  - Auth: `secrets.AUTOLABELER_TOKEN`.
- **Dependencies:** Forgejo/GitHub Actions compatibility, local labeler config/script files, token with label write permissions.
- **Integration role:** Repository hygiene automation for triage metadata consistency.
- **Risks:**
  - `pull_request_target` + write token is sensitive; safety depends on never executing untrusted PR code/inputs unsafely.
  - Uses `forge.event_name` in condition; assumes Forgejo context key exists and is correct.
  - Wide triggers may cause frequent runs/noise.
- **Study notes:** Review `.forgejo/labeler/labeler.js` for input sanitization and event-guard logic; confirm token scope is least-privilege.

---

### `sources/multimedia/ffmpeg/.forgejo/workflows/lint.yml`
- **Purpose:** Run pre-commit linting on `master` pushes and PRs.
- **Important symbols/config:**
  - Concurrency: cancels in-progress PR lint runs (`forge.event_name == 'pull_request'`).
  - Bootstraps isolated venv `~/pre-commit`.
  - Cache key hash derives from `python3 --version` + `.forgejo/pre-commit/config.yaml`.
  - Runs: `pre-commit run ... --all-files`.
- **Dependencies:** Python3, pip, pre-commit hooks defined in `.forgejo/pre-commit/config.yaml`, cache action.
- **Integration role:** Fast policy gate before deeper CI; enforces formatting/static checks consistently.
- **Risks:**
  - Full `--all-files` can be slower than diff-only checks on large trees.
  - Venv install repeats each run (only hook cache is preserved).
  - `forge.event_name` context assumption again.
- **Study notes:** Inspect hook set in `.forgejo/pre-commit/config.yaml` for expensive/networked hooks and deterministic pinning.

---

### `sources/multimedia/ffmpeg/.forgejo/workflows/test.yml`
- **Purpose:** Build and execute FFmpeg FATE tests across multiple build/runtime variants (native + containerized/wine path).
- **Important symbols/config:**
  - Two jobs:
    - `run_fate`: matrix over `runner/shared/bits` (including amd64 32-bit/static and 64-bit/shared).
    - `run_fate_full`: container image `ghcr.io/btbn/ffmpeg-builds/win64-gpl:latest` with `target_exec=wine`.
  - Configure flags emphasize strictness: `--enable-memory-poisoning`, `--assert-level=2`.
  - 32-bit path injects `-m32` flags conditionally.
  - FATE suite caching via `actions/cache/restore@v5` + `save@v5`, keyed by computed file hash.
  - Failure diagnostics: dumps `ffbuild/config.log` and groups `*.err` files in logs.
- **Dependencies:** Build toolchain (`make`, compiler/linker vars), runner architecture support, container runtime, wine in full job, network access for `fate-rsync`.
- **Integration role:** Core correctness regression gate for codec/filter behavior across ABI/linkage/runtime combinations.
- **Risks:**
  - Cache restore uses broad `restore-keys` (`fate-suite-`), so stale/older suite selection is possible before sync.
  - Parallel matrix jobs may contend on cache lifecycle and add CI time variability.
  - `latest` container tag can introduce nondeterminism over time.
  - Concurrency cancel only for PRs; push pipelines can stack.
- **Study notes:** Verify expected determinism of `fate-rsync` inputs, pin container digest for reproducibility, and confirm runner fleet guarantees for 32-bit toolchain/wine paths.

