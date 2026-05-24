# Research: sources/base-system/lvm2/ci/compile-all.sh

Source group: `group-003775-78d3fb4c3fac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/lvm2/ci/compile-all.sh`

- **Purpose:** CI helper that validates a commit range against `origin/main` by checking generated files (`autoreconf`, `make generate`) and then building each non-merged commit in order.
- **Important symbols/configuration:**
  - `HEAD` default: `HEAD`; `TARGET` default: `origin/main`.
  - `DEST=results` stores per-commit failure logs (`*.configure.out`, `*.make.out`) and generation diff output.
  - `CONFIGURE` hardcodes many feature flags (dbus, dmeventd, lvmlockd, lvmpolld, udev sync, etc.), so build coverage is tied to this profile.
  - `answ` is final process status (`0` success, `1` any validation/build failure).
- **Dependencies:** `bash`, `git`, autotools (`autoreconf`), project `./configure`, `make`, and all system deps implied by enabled configure options.
- **Integration role:** Intended as merge-request gatekeeper for “every commit compiles” plus “generated artifacts are up to date.”
- **Risks / quirks:**
  - Runs `git reset --hard` per commit (destructive to local uncommitted work).
  - Mutates history state during check (`git commit -a ... || :`), so execution is not read-only.
  - `mkdir "$DEST"` fails if `results/` already exists.
  - `if git diff $HASH..HEAD ...` lacks `--exit-code`; this likely makes the check unreliable (may always evaluate as success-path command execution rather than “has diff” semantics).
  - No clean step between commits; build artifacts can leak across iterations.
- **Study notes:** Confirm how CI invokes this script (fresh clone vs reused workspace), and verify intended diff semantics for the autoreconf/generate check.

### `sources/base-system/lvm2/ci/dry-run.sh`

- **Purpose:** Fast pre-check to decide whether CI should run fully based on changed files between `HEAD` and `TARGET`.
- **Important symbols/configuration:**
  - `--run-spec` flips `IGNORE_SPEC` so `spec/` changes are treated as significant.
  - `HEAD` default: `HEAD`; `TARGET` default: `origin/main`.
  - Significance filter excludes many paths (`ci/`, docs/man/readme-ish files, `.gitlab-ci.yml`, `po/`, `nix/`, etc.).
  - Exit behavior is policy-bearing: `0` = no significant changes (dry run), `1` = run CI, `2` = script error.
- **Dependencies:** `bash`, `git`, `grep`.
- **Integration role:** CI short-circuit mechanism to save resources on doc/meta-only merge requests.
- **Risks / quirks:**
  - Option parser typo in error text (`Unknown uption`).
  - First diff uses `git diff --exit-code --name-only "${HEAD}" "^${TARGET}"`; revision selection may be non-obvious vs merge-base logic and may confuse branch-comparison expectations.
  - Exclusion regex is long and brittle; accidental over/under-matching can suppress needed CI.
  - TODOs indicate known policy gaps (branch comparison behavior, `spec/` handling strategy).
- **Study notes:** Review `.gitlab-ci.yml` call sites to confirm these exit codes are consumed intentionally and to validate filter patterns against current repo layout.

