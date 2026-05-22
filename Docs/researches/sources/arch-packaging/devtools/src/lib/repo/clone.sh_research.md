# Research: sources/arch-packaging/devtools/src/lib/repo/clone.sh

- Purpose: Implements `pkgctl repo clone`, cloning packaging repos from canonical GitLab namespace and then applying repo configuration (and optional version switch).
- Important symbols/config: `pkgctl_repo_clone_usage`, `pkgctl_repo_clone`; supports `--maintainer`, `--universe`, `--protocol https`, `--switch`, and `--jobs`; defaults protocol to SSH (`GIT_PACKAGING_URL_SSH`) and jobs to `nproc`.
- Dependencies: Sources `lib/common.sh`, `lib/api/archweb.sh`, `lib/api/gitlab.sh`, `lib/repo/configure.sh`, `lib/util/git.sh`, and makepkg message helpers; uses `archweb_query_*`, `gitlab_project_name_to_path`, `pkgctl_repo_configure`, `pkgctl_repo_switch`, GNU `parallel`, and `git`.
- Integration role: Entry-point for obtaining local package repos at scale, including maintainer- or universe-wide bootstrap and immediate policy alignment through `configure`.
- Risks: Requires external tools/services (Archweb API, GitLab access, GNU `parallel`, SSH agent/key flow). Parallel path constructs command strings with embedded quoting (`--switch '${VERSION}'`), so unusual version strings could be fragile.
- Study notes: Warming SSH connection before parallel clone avoids per-job interactive prompts; existing directories are skipped with warning instead of hard failure.
