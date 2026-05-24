# Research: sources/virtualization-containers/buildah/tests/git-daemon/repo-with-containerfile-on-old-commit.tar.gz

Source group: `group-027591-a6fc62176a19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/tests/git-daemon/bare-podman-repo.tar.gz`
- Purpose: Bare Git fixture for `ADD <git-repo>#<ref>` tests over HTTP-backed Git.
- Important symbols/config:
  - Bare repo (`core.bare=true`), `HEAD -> refs/heads/main`.
  - Refs: `main=72e5249`, `v5.0=560894f`, tag `v5.0.0=560894f`.
  - Tree at tested refs contains `Dockerfile` (`FROM scratch`, `ADD file.txt /file.txt`) and `file.txt`.
- Dependencies: Git object store/refs correctness; consumed with `git http-backend` + `GIT_HTTP_EXPORT_ALL=1`.
- Integration role:
  - Used in ADD-git tests at [bud.bats](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/tests/bud.bats:8130) and [bud.bats](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/tests/bud.bats:8168) to validate branch/tag resolution and `.containerignore` non-application to remote Git ADD.
- Risks:
  - Any ref/hash drift breaks deterministic branch/tag assertions.
  - Fixture is packed-object heavy; regenerating with different Git versions may alter pack layout and silently change behavior.

### FILE: `sources/virtualization-containers/buildah/tests/git-daemon/non-bare-podman-repo.tar.gz`
- Purpose: Non-bare equivalent of podman fixture (working tree + `.git`) for clone/context scenarios.
- Important symbols/config:
  - Non-bare (`core.bare=false`), `HEAD -> main`.
  - Same refs/commits as bare variant (`main`, `v5.0`, `v5.0.0`).
  - Working tree has `Dockerfile` + `file.txt`.
- Dependencies: Git can read both worktree and `.git` metadata; archive extraction preserves `.git` internals.
- Integration role:
  - No direct callsite found in current `bud.bats`; appears to be reserved/legacy fixture for non-bare repository behavior parity.
- Risks:
  - Unused fixture can rot unnoticed (format/compat mismatch) until reintroduced.
  - Hidden reliance on `.git` layout may fail under future Git safety/ownership checks.

### FILE: `sources/virtualization-containers/buildah/tests/git-daemon/release-1.11-rhel.tar.gz`
- Purpose: Bare repo fixture for branch-specific Git context builds (`#release-1.11-rhel`).
- Important symbols/config:
  - Bare repo with `refs/heads/release-1.11-rhel -> f94193d`.
  - `HEAD` points to `refs/heads/main`, but `main` ref is absent.
  - Includes `git-daemon-export-ok` (required for `git daemon` export without `--export-all`).
- Dependencies: `start_git_daemon` extraction + `git daemon` serving path from [helpers.bash](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/tests/helpers.bash:760).
- Integration role:
  - Used at [bud.bats](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/tests/bud.bats:5224) to verify explicit branch checkout via Git URL fragment.
- Risks:
  - Deliberately inconsistent `HEAD` (dangling to missing `main`) can confuse tooling that assumes valid default branch.
  - Tests must always pin `#release-1.11-rhel`; default clone semantics are intentionally invalid.

### FILE: `sources/virtualization-containers/buildah/tests/git-daemon/repo-with-containerfile-on-old-commit.tar.gz`
- Purpose: Regression fixture where build file exists only on an older commit, not on `main`.
- Important symbols/config:
  - Bare repo, `main -> 5cbf6e6` with tree only `file.txt`.
  - Older commit `f94193d...` still present in object DB and used by tests.
  - Includes `git-daemon-export-ok`.
- Dependencies: Buildah Git URL commit-fragment checkout; git object reachability from non-tip commit.
- Integration role:
  - Used at [bud.bats](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/tests/bud.bats:3539) and built with `#f94193d...`, then expected failure on `#main`.
- Risks:
  - If GC/regeneration drops old commit object, test loses its core condition.
  - Commit hash is hard-coded in tests; any fixture rewrite requires synchronized test update.

### FILE: `sources/virtualization-containers/buildah/tests/git-daemon/repo.tar.gz`
- Purpose: Default bare Git fixture for `start_git_daemon` when no archive is passed.
- Important symbols/config:
  - Bare repo (`core.bare=true`), `HEAD -> main`, `main -> f94193d`.
  - Tree: `Dockerfile` + `file.txt`; includes `git-daemon-export-ok`.
- Dependencies: Default path in [helpers.bash](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/tests/helpers.bash:763) (`${TEST_SOURCES}/git-daemon/repo.tar.gz`).
- Integration role:
  - Powers baseline git-context test at [bud.bats](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/tests/bud.bats:3479).
- Risks:
  - This is a foundational fixture; breakage cascades into many git-context tests.
  - Small content is intentional; adding complexity can reduce failure signal clarity.

### FILE: `sources/virtualization-containers/buildah/tests/git-daemon/subdirectory.tar.gz`
- Purpose: Bare repo fixture for Git context subdirectory syntax (`#branch:path`).
- Important symbols/config:
  - Bare repo, `main -> e376df1`.
  - Build inputs located under `nested/subdirectory/` (`Dockerfile`, `content.txt`), not repo root.
  - Includes `git-daemon-export-ok`.
- Dependencies: Buildah parser/checkout for `git://.../repo#main:nested/subdirectory`.
- Integration role:
  - Used at [bud.bats](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/tests/bud.bats:3495) to validate subdir-context builds and tempdir hygiene.
- Risks:
  - Path-sensitive fixture; any directory rename breaks URL fragment semantics.
  - Multiple packfiles/loose objects increase chance of non-functional churn during fixture regeneration.

### Study Notes
- These are binary test fixtures; analysis is from tar member lists + Git plumbing after extraction, not from source-generation scripts.
- Key cross-cutting contract: archive must unpack into a valid Git repo at `${scratch}/git-daemon/repo` and match hard-coded refs/commit IDs used in tests.

