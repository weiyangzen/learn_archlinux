# Research: sources/arch-packaging/aurweb/test/test_rendercomment.py

## Purpose
Comprehensive tests for comment rendering pipeline (`aurweb-rendercomment` + `update_comment_render`), including markdown parsing, sanitization, and linkification rules.

## Important symbols/config
- Config-mocked `repo-path` and `commit_uri` to test git commit linking.
- Helpers: `create_comment` with optional immediate render.
- Key tests:
- Markdown conversion, markdown-in-HTML block behavior, strikethrough.
- HTML sanitization (`<script>` escaped).
- URL conversion rules.
- Git commit hash link conversion and ambiguous short-OID suppression.
- Flyspray `FS#` issue linking.
- Heading lowering (h1->h5, h2+->h6 caps).

## Dependencies
- `pygit2`, git test repository fixture (`GitRepository`).
- Models: `PackageComment`, `PackageBase`, `Package`, `User`.
- Script modules: `aurweb.scripts.rendercomment`.

## Integration role
Defines rendering safety/UX contract for user comments and cross-links to VCS/bug tracker resources.

## Risks and gaps
- Output assertions are strict full-string HTML matches; renderer/parser upgrades can require broad fixture updates.
- Environment-dependent git behavior mitigated by fixed commit dates, but still relatively complex.

## Study notes
- This file is the primary source of truth for acceptable rendered markup transformations.
