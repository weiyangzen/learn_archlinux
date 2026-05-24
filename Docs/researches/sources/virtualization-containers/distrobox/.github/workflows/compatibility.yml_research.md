# Research: sources/virtualization-containers/distrobox/.github/workflows/compatibility.yml

Source group: `group-029491-e87ed38fb652`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/distrobox/.github/workflows/compatibility.yml`

**Purpose**
- Runs compatibility CI that creates/enters/exports/upgrades/stops/removes distrobox containers across a distro matrix.
- Avoids running expensive matrix unless relevant files changed (or manual override).

**Important symbols / configuration**
- Triggers: `push`/`pull_request` on `main`, plus `workflow_dispatch` with boolean `run_always`.
- `check_changes` job gates execution using:
  - PR label contains `CI` or branch is `main`.
  - Diff filter includes `^distrobox|compatibility.md`, excludes `host-exec|generate-entry|ephemeral|upgrade`.
- `setup` job builds matrix from `docs/compatibility.md` (Alma→Void table slice), skips `bazzite|chimera|slackware|stream8|ublue|neon|steamos`.
- `run` matrix:
  - `distribution` from dynamic JSON.
  - `container_manager: ["podman"]` (docker currently commented out).
- Reused per-step vars: `image`, derived `container_name`, `DBX_CONTAINER_MANAGER`, `XDG_CACHE_HOME=/tmp/`.

**Dependencies**
- GitHub Actions: `actions/checkout@v6`.
- Runtime tools: `git`, `sed`, `cut`, `sort`, `grep`, `jq`, `script`.
- Container runtime (`podman` expected), distrobox scripts in repo (`./distrobox`).

**Integration role**
- Acts as end-to-end behavioral validation for distrobox CLI against many base images.
- Couples CI matrix directly to compatibility docs, making docs the source of truth for tested targets.

**Risks**
- Uses deprecated `::set-output` syntax in `check_changes` and `setup`.
- `git diff HEAD^ HEAD` assumes two commits available and a simple history shape.
- Dynamic matrix parsing depends on strict `docs/compatibility.md` table format.
- `podman`-only matrix may miss docker regressions.
- Network-heavy pulls may cause CI flakiness/timeouts.

**Study notes**
- Confirm whether `docs/compatibility.md` structure is stable enough for parser logic.
- Check whether PR label gating unintentionally skips useful PR validation.
- Plan migration from `set-output` to `$GITHUB_OUTPUT`.

---

## `sources/virtualization-containers/distrobox/.github/workflows/main.yml`

**Purpose**
- Lint/static-check workflow for shell scripts/docs/spelling across repository.

**Important symbols / configuration**
- Triggers: `push`/`pull_request` on `main`, plus manual dispatch.
- Jobs:
  - `dash`: syntax check shell files via `dash -n`.
  - `shfmt`: formatting diff using containerized `shfmt`.
  - `shellcheck`: style/static analysis via containerized shellcheck.
  - `differential-shellcheck`: changed-lines analysis with SARIF permissions (`security-events: write`).
  - `bashate`: style checks with ignores `E002,E003,E010,E011`.
  - `markdownlint`, `codespell`, `shell-funcheck`.
- File discovery broadly relies on `find ... | file ... | grep -qi shell`.

**Dependencies**
- Actions: checkout, differential-shellcheck action, codespell action.
- External tools/images: `podman`, `peterdavehello/shfmt`, `koalaman/shellcheck`, `pip3 bashate`, `npm markdownlint-cli`, downloaded `shell-funcheck` binary.

**Integration role**
- Primary quality gate for shell-heavy codebase; enforces syntax, style, spelling, and docs hygiene.
- Complements compatibility workflow by catching issues before runtime matrix execution.

**Risks**
- `bashate` job appears to use `result=$(( result + $? ))` without initializing `result`; can produce shell arithmetic error.
- Iteration `for file in $(find ...)` is fragile for paths with spaces/newlines.
- Pulling latest container tags (`:latest`, `:stable`) reduces reproducibility.
- Repeated whole-repo scans may be slow.

**Study notes**
- Verify whether uninitialized `result` in `bashate` is currently failing or masked.
- Consider reproducibility hardening (pinned image digests/versions).
- Compare overlap between full `shellcheck` and differential shellcheck for optimization.

---

## `sources/virtualization-containers/distrobox/.github/workflows/manpages.yml`

**Purpose**
- Regenerates man pages and auto-commits updates to `main` when docs/man generator files change.

**Important symbols / configuration**
- Triggered on `push` to `main` and manual dispatch.
- `check_changes` checks upstream repo (`repository: 89luca89/distrobox`, `ref: main`) and flags changes matching `^docs|gen-man`.
- `gen_man` runs only if changes detected; installs `pandoc` and `ronn`, executes `man/gen-man`, then auto-commits via `stefanzweifel/git-auto-commit-action@v7`.
- Uses `secrets.PAT` for checkout in write phase; commit identity set to `distrobox-docs-bot`.

**Dependencies**
- Tools: `git`, `curl`, `apt-get`, `pandoc` `.deb`, `ronn`.
- Action: git-auto-commit-action.
- Secrets: `GITHUB_TOKEN`, `PAT`.

**Integration role**
- Keeps generated manpages synchronized with source docs/scripts as part of maintenance automation.
- Pushes generated artifacts directly, reducing manual docs release steps.

**Risks**
- Uses deprecated `::set-output`.
- Hardcoded `pandoc` version (`3.6.1`) and download path may break when asset naming changes.
- Direct commits to `main` can create noisy history or automation loops if not carefully scoped.
- Dependency installation from network each run introduces flakiness.

**Study notes**
- Check whether workflow self-triggers on bot commits and how loop prevention works.
- Confirm PAT scope/minimum permissions and rotation practice.
- Evaluate moving tool install to cached/containerized environment.

---

## `sources/virtualization-containers/distrobox/.github/workflows/release.yml`

**Purpose**
- Builds Go-based `distrobox` binaries for Linux `amd64`/`arm64` and publishes a prerelease on matching tag pushes.

**Important symbols / configuration**
- Trigger: push tags matching `2.0.0-rc.*`.
- `build` job matrix:
  - `GOOS=linux`, `GOARCH in {amd64, arm64}`, `CGO_ENABLED=0`.
  - Builds `./cmd/distrobox` into `distrobox-<goos>-<goarch>`.
  - Uploads artifacts.
- `release` job:
  - Downloads merged artifacts.
  - Runs `gh release create` with `--generate-notes --prerelease`.
  - Uses `GH_TOKEN: ${{ github.token }}`.

**Dependencies**
- Actions: checkout, setup-go, upload-artifact, download-artifact.
- Tooling: Go toolchain from `go.mod`, GitHub CLI (`gh`) in runner.

**Integration role**
- Release automation path for release-candidate binaries; bridges tagged source to downloadable artifacts.

**Risks**
- Tag filter only covers `2.0.0-rc.*`; may not handle final releases or other version lines.
- `CGO_ENABLED=0` can change runtime characteristics vs cgo-enabled builds.
- Assumes `gh` behavior and generated notes are sufficient without explicit changelog controls.

**Study notes**
- Verify whether a separate stable-release workflow exists.
- Check signing/checksum/provenance requirements; none are present here.
- Confirm artifact naming/versioning consistency with downstream packaging expectations.

