# Research: sources/virtualization-containers/podman/.github/workflows/first_contrib_cert_generator.yml

Source group: `group-034558-cc527bcad78c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/.github/workflows/assign.yml`
- **Purpose:** Implements `/assign` comment command on issues (not PRs) to assign the commenter.
- **Important symbols/config:** Job gate `!github.event.issue.pull_request && contains(comment.body, '/assign')`; `issues: write`; uses `gh issue view` + `gh api .../assignees`.
- **Dependencies:** GitHub CLI (`gh`) preinstalled on runner; `GITHUB_TOKEN`.
- **Integration role:** Lightweight maintainer triage automation for issue ownership.
- **Risks:** No collaborator authorization check; any commenter can trigger assignment attempt (may fail for non-assignable users but still creates workflow noise).
- **Study notes:** Both code paths call the same assign API; branch split is mostly message-level behavior.

## `sources/virtualization-containers/podman/.github/workflows/build-artifacts.yml`
- **Purpose:** Reusable/manual multi-platform artifact build pipeline (Linux artifacts, macOS pkg, Windows MSI).
- **Important symbols/config:** Dual trigger (`workflow_dispatch`, `workflow_call`); `version_display` output; matrix `arch: [amd64, arm64]`; heavy secret set for macOS signing/notarization and Azure signing.
- **Dependencies:** `actions/checkout`, `setup-go`, `upload/download-artifact`, pandoc, WiX, AzureSignTool, repo make targets/scripts (`make release-artifacts`, `contrib/pkginstaller`, `contrib/win-installer/build.ps1`).
- **Integration role:** Core build primitive reused by release validation workflow and potentially other pipelines.
- **Risks:** High secret surface; branch/non-semver refs require fallback parsing from `version/rawversion/version.go`; silent redirects (`&> /dev/null`) reduce diagnosability.
- **Study notes:** Windows version normalization is stricter here than in `release.yml` (explicit RawVersion fallback).

## `sources/virtualization-containers/podman/.github/workflows/check_cirrus_cron.yml`
- **Purpose:** Scheduled monitor for Cirrus cron failures; emails maintainers on failures/errors.
- **Important symbols/config:** Weekday cron `03 03 * * 1-5`; reusable via `workflow_call`; artifacts path contract `./artifacts/*`.
- **Dependencies:** Local scripts `.github/actions/check_cirrus_cron/*.sh`; `dawidd6/action-send-mail`; Cirrus API key secret.
- **Integration role:** External CI reliability watchdog complementing GitHub Actions.
- **Risks:** Script-output coupling (`steps.cron.outputs.failures`) can break notification flow if script output format changes.
- **Study notes:** Distinguishes “detected Cirrus failures” vs “workflow failed” with separate email branches.

## `sources/virtualization-containers/podman/.github/workflows/cherry-pick.yml`
- **Purpose:** Automates cherry-pick PR creation to release branches via `/cherry-pick <branch>` and on-merge replay of queued requests.
- **Important symbols/config:** Two jobs: `cherry-pick` (comment-time) and `cherry-pick-on-merge`; permission check via collaborator API; bot comment “Queued cherry-pick...” as queue marker.
- **Dependencies:** `gh`, `jq`, full git history checkout, `CHERRY_PICK_TOKEN` for PR creation.
- **Integration role:** Maintainer backport workflow bridge between mainline PRs and release branches.
- **Risks:** Queue encoding via bot comment text is brittle; force-deleting/recreating cherry-pick branches can race with manual intervention; conflict handling is per-branch best-effort.
- **Study notes:** Authorization is enforced only at command time; merge-time job trusts existing bot queue comments.

## `sources/virtualization-containers/podman/.github/workflows/dev-bump.yml`
- **Purpose:** After tag push, opens PRs to bump `RawVersion` to next `-dev` on release branch and optionally on `main`.
- **Important symbols/config:** Two jobs: `bump` (current release line) and `mainbump` (next minor on main); RC handling differs (`x.y.z-rcN` -> `x.y.z-dev`).
- **Dependencies:** `sed --sandbox`, `gh pr list/create`, `PODMANBOT_TOKEN`.
- **Integration role:** Keeps version metadata moving immediately after release tagging.
- **Risks:** Force-pushes bump branches; version parsing relies on simple grep patterns and assumptions about `version.go` format.
- **Study notes:** `mainbump` gate compares major.minor of main vs release; only bumps main when release line is ahead.

## `sources/virtualization-containers/podman/.github/workflows/first_contrib_cert_generator.yml`
- **Purpose:** Generate contributor certificate preview image and comment it on first merged PR (or manual trigger).
- **Important symbols/config:** `pull_request_target` on closed PRs to `main`; first-PR check via GitHub search query; screenshot via Puppeteer; upload image to separate repo via API.
- **Dependencies:** `actions/github-script`, `actions/setup-node`, npm/Puppeteer, `CERTIFICATES_REPO_TOKEN`, `containers/automation` HTML template.
- **Integration role:** Community-recognition automation across repositories.
- **Risks:** Event-name mismatch: first-PR check step uses `if: github.event_name == 'pull_request'` though trigger is `pull_request_target`, so auto path may be unintentionally skipped; also high token/repo-permission complexity.
- **Study notes:** Upload step exports env vars for comment step instead of step outputs; good fallback comment when upload fails.

## `sources/virtualization-containers/podman/.github/workflows/issue-labeler.yml`
- **Purpose:** Auto-label newly opened/edited issues from config rules.
- **Important symbols/config:** Trigger `issues: [opened, edited]`; uses `github/issue-labeler` with `.github/issue-labeler.yml`.
- **Dependencies:** `github/issue-labeler` action and repo config file.
- **Integration role:** Standard triage normalization for issue routing.
- **Risks:** Rule drift in external config can silently change labeling behavior.
- **Study notes:** `not-before` cutoff and `enable-versioned-regex: 0` are explicit behavioral stabilizers.

## `sources/virtualization-containers/podman/.github/workflows/issue_pr_lock.yml`
- **Purpose:** Periodically lock long-closed issues/PRs and apply guidance label.
- **Important symbols/config:** Daily cron; reusable via `workflow_call`; shared warning indicates cross-repo reuse; `CLOSED_DAYS=90`, lock label constant.
- **Dependencies:** GitHub App token generation (`actions/create-github-app-token`), `dessant/lock-threads`, mail action for failure alerts.
- **Integration role:** Cross-project hygiene policy enforcement (Podman/Buildah/Skopeo).
- **Risks:** Shared workflow changes can regress multiple repos; `lock-threads` cap of 50 items/run may delay full backlog processing.
- **Study notes:** Uses dedicated app token to avoid rate-limit pressure on default repo token.

## `sources/virtualization-containers/podman/.github/workflows/labeler.yml`
- **Purpose:** PR labeling based on changed paths/rules.
- **Important symbols/config:** `pull_request_target` trigger; `actions/labeler`; minimal permissions with per-job `pull-requests: write`.
- **Dependencies:** Labeler config files in repo (standard `actions/labeler` conventions).
- **Integration role:** Automates PR categorization for review routing.
- **Risks:** `pull_request_target` requires careful trust model; action is pinned by SHA, reducing supply-chain drift.
- **Study notes:** Empty top-level permissions plus scoped job permissions is least-privilege style.

## `sources/virtualization-containers/podman/.github/workflows/machine-os-pr.yml`
- **Purpose:** On version bumps in Podman PRs, create/update corresponding podman-machine-os PR after COPR build availability.
- **Important symbols/config:** Trigger path `version/rawversion/version.go`; skip logic for `-dev`, `main`, and `*-rhel` bases; waits on `packit/containers-podman-<PR#>` COPR.
- **Dependencies:** `curl`, `jq`, `gh`, `wait-for-copr`, checkout/push rights to `containers/podman-machine-os` via `PODMANBOT_TOKEN`.
- **Integration role:** Couples Podman release-branch changes to downstream machine OS image pipeline.
- **Risks:** External service dependency (COPR) can block/flake; branch-existence check relies on GitHub API list endpoint semantics.
- **Study notes:** Adds `do-not-merge/wait-machine-os-build` label to source PR, making status visible to reviewers.

## `sources/virtualization-containers/podman/.github/workflows/needs-info-labeler.yaml`
- **Purpose:** Auto-comment when `needs-info` label is applied to an issue.
- **Important symbols/config:** Trigger `issues:labeled`; job-level guard `label.name == 'needs-info'`; canned instructional message.
- **Dependencies:** `gh issue comment` with `GITHUB_TOKEN`.
- **Integration role:** Enforces consistent requester guidance and stale-policy expectation.
- **Risks:** Hardcoded doc link `ISSUE.md` assumes file/location stability.
- **Study notes:** This is comment-only; no automatic label removal/timeout logic here (delegated to stale process).

## `sources/virtualization-containers/podman/.github/workflows/release-pipeline-validation.yml`
- **Purpose:** Daily validation run of release build pipeline against `main` and latest release branch; manual single-ref validation option.
- **Important symbols/config:** Scheduled + dispatch modes; derives release branch from `releases/latest` tag; reuses `build-artifacts.yml`; opens/updates failure issue on schedule failures.
- **Dependencies:** `gh` API, reusable workflow secrets (macOS/Azure signing), `PODMANBOT_TOKEN` validation.
- **Integration role:** Early warning system for release pipeline breakage, including secret/token health.
- **Risks:** Assumes tag naming maps cleanly to branch via `${tag%.*}`; if release naming deviates, branch resolution may fall back unexpectedly.
- **Study notes:** Failure issue de-duplicates by title search and comments on existing issue instead of spamming new ones.

## `sources/virtualization-containers/podman/.github/workflows/release.yml`
- **Purpose:** Full release orchestrator: validate version, build artifacts (Linux/macOS/Windows), optionally publish GitHub release, send email, trigger podman.io update.
- **Important symbols/config:** `check` job emits `version`/`buildonly`; `release` job gated by `buildonly == false`; RC handling toggles prerelease and notes behavior; latest-release flag logic compares against current latest tag.
- **Dependencies:** Make targets, OS-specific toolchains/signing secrets, `gh release`, mail action, reusable `update-podmanio.yml`.
- **Integration role:** Central production release workflow.
- **Risks:** Artifact move step references legacy names (`win-installer*`) plus current names (`win-msi*`), which may fail if absent; many cross-job artifacts/secrets increase failure surface.
- **Study notes:** Manual dispatch defaults to build-only for safer dry runs; tag push defaults to full release path.

## `sources/virtualization-containers/podman/.github/workflows/stale.yml`
- **Purpose:** Mark inactive issues/PRs stale and auto-close after long inactivity.
- **Important symbols/config:** Daily cron; `actions/stale`; stale at 30 days, close at 365 days; separate stale labels/messages for issues vs PRs.
- **Dependencies:** `actions/stale` and repo labels.
- **Integration role:** Backlog hygiene automation, complementary to lock workflow.
- **Risks:** Policy is time-based only; can mark low-traffic but still relevant items unless maintainers intervene.
- **Study notes:** `remove-stale-when-updated: true` minimizes false closures after contributor response.

## `sources/virtualization-containers/podman/.github/workflows/update-podmanio.yml`
- **Purpose:** Bump `containers/podman.io` displayed latest version after published release (or manual/reusable call).
- **Important symbols/config:** Skips RC/dev; checks existing bump PR; compares version in `static/data/global.ts`; opens PR from `podmanbot` fork branch `bump-podmanv<version>`.
- **Dependencies:** Checkout/push to external repo with `PODMANBOT_TOKEN`, `gh pr list/create`, sed.
- **Integration role:** Publishes release visibility to website automatically after release pipeline.
- **Risks:** Version comparison check uses `${version}` (lowercase, likely unset) instead of `${VERSION}` in one condition, which can cause incorrect `needsUpdate=true` decisions.
- **Study notes:** Workflow supports three invocation modes (`release`, `workflow_dispatch`, `workflow_call`) with consistent normalization logic.

## `sources/virtualization-containers/podman/.github/workflows/zizmor.yml`
- **Purpose:** Run zizmor static analysis on GitHub Actions workflows for security issues.
- **Important symbols/config:** Triggers on pushes to `main` and all PRs; concurrency cancellation by ref/PR number; `security-events: write`.
- **Dependencies:** `zizmorcore/zizmor-action`, checkout action.
- **Integration role:** CI guardrail focused specifically on Actions security posture.
- **Risks:** Findings quality depends on zizmor ruleset version and action coverage; no explicit fail-policy customization shown.
- **Study notes:** Uses SHA-pinned action references, aligning with supply-chain hardening expectations.

