# Research: sources/arch-packaging/devtools/src/lib/repo/create.sh

- Purpose: Implements `pkgctl repo create`, creating new packaging projects in canonical GitLab namespace with optional immediate clone/configure follow-up.
- Important symbols/config: `pkgctl_repo_create_usage`, `pkgctl_repo_create`; options `--clone`; autodetect mode when run inside a directory containing `PKGBUILD` (uses current basename as pkgbase and runs configure locally).
- Dependencies: Sources `lib/common.sh`, `lib/api/gitlab.sh`, `lib/repo/clone.sh`, `lib/repo/configure.sh`; core call is `gitlab_api_create_project`, then optional `pkgctl_repo_clone`/`pkgctl_repo_configure`.
- Integration role: Provisioning command bridging API-level repository creation with local working-copy setup workflow.
- Risks: Requires valid GitLab API auth; create failure aborts with `die`. Inferred pkgbase from directory name can mismatch intended project if directory naming is inconsistent.
- Study notes: If neither clone nor local configure is requested, script prints explicit next-step commands for both new and existing clones.
