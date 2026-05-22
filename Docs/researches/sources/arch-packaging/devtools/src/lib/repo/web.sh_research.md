# Research: sources/arch-packaging/devtools/src/lib/repo/web.sh

- Purpose: Implements `pkgctl repo web`, opening or printing canonical HTTPS URLs for packaging repositories.
- Important symbols/config: `pkgctl_repo_web_usage`, `pkgctl_repo_web`; option `--print` switches from `xdg-open` to stdout output; with no args, infers pkgbase from `origin` remote in current Git repo.
- Dependencies: Sources `lib/common.sh` and `lib/api/gitlab.sh`; uses `gitlab_project_name_to_path`, `GIT_PACKAGING_URL_HTTPS`, `GIT_PACKAGING_NAMESPACE`, `git remote get-url`, and optionally `xdg-open`.
- Integration role: Developer convenience command for quickly jumping from local checkout context to web UI project pages.
- Risks: Default mode requires desktop opener availability (`xdg-open`); no-arg inference fails if remote is non-canonical or missing; always builds HTTPS URL even when local remote protocol is SSH.
- Study notes: Input package names are normalized via `basename` before path mapping, limiting accidental path-like arguments.
