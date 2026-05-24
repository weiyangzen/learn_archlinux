# Research: sources/desktop/flatpak/.github/workflows/block-autosquash-commits.yml

Source group: `group-009649-5da554293410`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/flatpak/.github/workflows/block-autosquash-commits.yml`
- **Purpose:** Hard-fail PR-related CI when commit headlines include autosquash markers (`fixup!`, `squash!`), enforcing clean history before merge.
- **Important symbols/config:**
  - Triggers on `pull_request` and `merge_group` (`checks_requested`).
  - PR number resolution logic differs by event type (`github.event.pull_request.number` vs parsing `GITHUB_REF_NAME` with `grep -oP 'pr-\K[0-9]+'`).
  - Uses `gh pr view ... --json commits --jq '.commits[].messageHeadline'`.
- **Dependencies:** `actions/checkout@v4`, GitHub CLI (`gh`) availability on runner, `GH_TOKEN` from `github.token`, GNU grep with `-P`.
- **Integration role:** Policy gate in CI/merge queue to prevent autosquash commits from landing.
- **Risks:** Merge queue ref format changes could break PR extraction; regex only checks headline prefix and may miss unusual formatting; dependence on `grep -P` portability.
- **Study notes:** Good example of merge-queue-aware policy checks and environment propagation via `GITHUB_ENV`.

### FILE: `sources/desktop/flatpak/.github/workflows/check-potfiles.sh`
- **Purpose:** Validate i18n translation source manifest hygiene in `po/POTFILES.in` (completeness, correctness, sort order).
- **Important symbols/config:**
  - Scans `srcdirs=(app common oci-authenticator portal system-helper)` plus derived dir arrays.
  - Detects translatable content via grep patterns for gettext calls/macros, `.ui`, `.desktop*`, `.policy*`, `.xml.in*`, `.gschema.xml`.
  - Honors exclusions from `po/POTFILES.skip`.
  - Computes `missing`, `invalid`, and `sorted` issues; exits nonzero when any exist.
- **Dependencies:** Bash, `grep`, `find`, `sort`, `awk`, locale behavior (`LC_ALL=en_US.UTF-8` for sort check).
- **Integration role:** Source-of-truth checker backing CI workflow to keep translation extraction inputs accurate.
- **Risks:** Regex heuristics can over/under-match translatable files; `find ... -o ...` precedence is subtle; locale-specific sorting assumptions; whitespace/path edge cases due to word-splitting in `for f in $files`.
- **Study notes:** Script is intentionally strict and human-readable in failure output, useful as contributor guidance.

### FILE: `sources/desktop/flatpak/.github/workflows/check-potfiles.yml`
- **Purpose:** CI wrapper executing POTFILES validation script on key branches and merge queue.
- **Important symbols/config:**
  - Trigger branches: `main`, `flatpak-1.[0-9]+.x` for push/PR.
  - `merge_group` support for queue checks.
  - Runs `.github/workflows/check-potfiles.sh` after checkout (`fetch-depth: 0`).
- **Dependencies:** `actions/checkout@v4`, executable shell script in repo.
- **Integration role:** Lightweight quality gate focused on translation metadata drift.
- **Risks:** If script loses executable bit or path changes, job fails; broad branch regex may need maintenance as branching strategy evolves.
- **Study notes:** Clean separation: policy logic in shell script, orchestration in workflow YAML.

### FILE: `sources/desktop/flatpak/.github/workflows/check.yml`
- **Purpose:** Main CI pipeline for build/test across environments plus CodeQL scanning and status wiring.
- **Important symbols/config:**
  - Triggers: push/PR on `main` and `flatpak-1.[0-9]+.x`, plus `merge_group`.
  - Jobs:
    - `check`: Ubuntu 24.04, sanitizer-enabled Meson build/tests.
    - `check-alt2`: Ubuntu 22.04 compatibility matrix variant.
    - `clang`: CodeQL (`cpp`, `python`) + clang build + docs artifact upload.
    - `valgrind`: defined but disabled (`if: ${{ false }}`).
    - `check_codeql_status`: PR-only workaround status bridge for merge queue.
  - Includes specific workarounds (AppArmor userns setting, apt source cleanup).
- **Dependencies:** Large apt dependency surface, Meson/Ninja toolchain, submodules, CodeQL actions, artifact upload action, external status-checker action.
- **Integration role:** Core quality/security gate determining merge readiness and producing diagnostics/docs artifacts.
- **Risks:** High maintenance cost from duplicated apt lists; runner image changes can break fragile setup workarounds; disabled valgrind means no active coverage; long CI duration and external action dependency risk.
- **Study notes:** This file encodes project portability assumptions (new vs older Ubuntu, internal vs external tools) and security scanning integration details.

### FILE: `sources/desktop/flatpak/.github/workflows/differential-shellcheck.yml`
- **Purpose:** Lint only shell-script diffs to catch new shell issues without re-linting entire history.
- **Important symbols/config:**
  - Triggered on push/PR to `main`.
  - Uses `redhat-plumbers-in-action/differential-shellcheck@v4` with `severity: warning`.
  - Job permission includes `security-events: write`.
- **Dependencies:** `actions/checkout@v4` (`fetch-depth: 0` required for diff baseline), external differential shellcheck action, `GITHUB_TOKEN`.
- **Integration role:** Fast incremental shell quality gate complementing broader build/test CI.
- **Risks:** Differential-only approach can miss pre-existing issues outside touched lines; behavior tied to third-party action updates.
- **Study notes:** Good tradeoff pattern for legacy repos where full ShellCheck noise would be high.

### FILE: `sources/desktop/flatpak/.github/workflows/release.yml`
- **Purpose:** Tag-driven release pipeline that builds dist artifacts and publishes GitHub release metadata.
- **Important symbols/config:**
  - Trigger on semantic-ish tags: `'[0-9]+.[0-9]+.[0-9]+'`.
  - Build via `meson setup _build` and `meson dist -C _build`.
  - Extracts `releaseVersion` from Meson introspect, changelog from `NEWS` via Perl regex block, prerelease flag from odd/even minor version.
  - Publishes with `ncipollo/release-action@v1.20.0`, `immutableCreate: true`.
- **Dependencies:** Similar apt build dependencies as CI, `jq`, `perl`, Meson, release-action.
- **Integration role:** Automates release artifact generation and GitHub release publication from repo tags.
- **Risks:** Changelog extraction regex depends on strict `NEWS` formatting; prerelease parity logic assumes project versioning policy consistency; release tag and introspected version mismatch could cause confusion.
- **Study notes:** Pipeline embeds project release conventions directly (minor-version parity for prerelease), so policy changes must update this workflow.

