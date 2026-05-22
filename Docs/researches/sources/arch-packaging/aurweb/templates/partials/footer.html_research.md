# Research: `sources/arch-packaging/aurweb/templates/partials/footer.html`

## Purpose
Site footer for aurweb version provenance, issue reporting link, copyright notice, and legal disclaimer.

## Important Symbols And Config
- Version link uses `config.AURWEB_VERSION` and commit history URL.
- Optional runtime commit exposure via `commit_hash` and `commit_url` formatter.
- Year rendered from `now.strftime("%Y")`.
- Static bug template URL to GitLab issue creation.

## Dependencies
- Requires runtime context: `config`, `now`, and optionally `commit_hash`/`commit_url`.
- Depends on translation for final disclaimer sentence.

## Integration Role
Provides operational transparency (deployed version/HEAD), user support path, and legal framing across all pages that include the footer.

## Risks
- Exposing exact commit hash can disclose deployment internals (usually acceptable for open-source infra, but still an info surface).
- Broken `commit_url` formatting yields invalid links if placeholder contract changes.

## Study Notes
- Footer distinguishes packaged release version and optional HEAD reference, helpful for debugging staged/unreleased deployments.
