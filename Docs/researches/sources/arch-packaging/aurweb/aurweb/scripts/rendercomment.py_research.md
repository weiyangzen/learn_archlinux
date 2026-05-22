# Research: sources/arch-packaging/aurweb/aurweb/scripts/rendercomment.py

## Purpose
Renders package comments from markdown-like input to sanitized HTML and stores result in `PackageComment.RenderedComment`.

## Important symbols/config
- Custom markdown extensions/processors:
  - `LinkifyExtension`: auto-link plain URLs.
  - `FlysprayLinksExtension`: converts `FS#1234` to Arch bug tracker links.
  - `GitCommitsExtension`: links commit hashes to configured commit URI if OID exists.
  - `HeadingExtension`: downscales heading levels (`h1`->`h5`, `h2-h5`->`h6`).
  - `StrikethroughExtension`: supports `~~text~~`.
- `update_comment_render(comment)`:
  - builds HTML via `markdown.markdown(...)`,
  - sanitizes with `bleach.clean` against extended allowlist,
  - persists and refreshes ORM object.
- Config keys:
  - `[serve] repo-path` for commit resolution
  - `[options] commit_uri` for output links

## Dependencies
- External: `markdown`, `bleach`, `pygit2`.
- Internal: `aurweb.config`, `aur_logging`, `db`, `util`, `PackageComment`.
- Standard: `sys`, `urllib.parse.quote_plus`, XML element helpers.

## Integration role
- Content safety/rendering boundary between user-submitted comments and displayed HTML.

## Risks
- Commit linkification depends on repo availability; missing repo logs error and skips processor.
- Sanitization allowlist may need ongoing review as markdown features evolve.
- CLI path assumes valid comment ID argument and existing DB row.

## Study notes
- Commit hash processor rejects ambiguous/unknown IDs and preserves raw text in those cases.
