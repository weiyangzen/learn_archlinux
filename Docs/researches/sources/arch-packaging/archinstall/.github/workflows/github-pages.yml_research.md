# Research: sources/arch-packaging/archinstall/.github/workflows/github-pages.yml

## Purpose
Builds Sphinx documentation and deploys it to GitHub Pages when docs change (or by manual dispatch).

## Important Symbols / Config
- Workflow name: `documentation`.
- Triggers:
  - Push/PR only when `docs/**` changes.
  - `workflow_dispatch` for manual runs.
- Permissions: `contents: write` for publishing.
- Job `docs`:
  - Runs in privileged Arch container.
  - Uses pinned `actions/checkout` and `actions/setup-python`.
  - Installs Sphinx/tooling via `pacman`.
  - Builds with `sphinx-build docs _build`.
  - Deploys using pinned `peaceiris/actions-gh-pages` when event is not PR.
- Deploy settings:
  - `publish_branch: gh-pages`, `publish_dir: _build/`, `force_orphan: true`, `enable_jekyll: false`.
  - CNAME: `archinstall.archlinux.page`.

## Dependencies
- Documentation source under `docs/`.
- Sphinx and selected Python packages in Arch repos.
- `GITHUB_TOKEN` secret and permissions for branch publishing.

## Integration Role
Implements documentation CI and release pipeline for published project docs site.

## Risks
- Privileged container increases attack surface for CI runtime.
- No dedicated docs requirements lockfile; package drift can break builds.

## Study Notes
- PR runs validate build quality but skip deployment, which protects published docs from unmerged changes.
