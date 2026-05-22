# Research: sources/base-system/bash/doc/htmlpost.sh

## Purpose
`htmlpost.sh` is a post-processing filter that rewrites specific `man2html` output fragments into clickable links (news/file URIs) using `sed` substitutions.

## Important symbols/config
- Interpreter: `#!/bin/sh`
- Core mechanism: chained `sed -e 's|...|...|g'` replacements.
- Rewrites include:
- `gnu.bash.bug` -> `news:gnu.bash.bug`
- `/bin/bash`, `/etc/profile`, `/etc/inputrc` -> `file:/...` links
- User dotfiles (`~/.bash_profile`, `~/.bashrc`, etc.) -> `file:~/.xxx` links
- Comment notes an explicit limitation: `~` links may not resolve in some browsers (historical Netscape behavior).

## Dependencies
- Requires POSIX shell and `sed`.
- Assumes incoming HTML contains exact uppercase-tag patterns like `<I>...</I>` / `<B>...</B>` from manpage conversion.

## Integration role
- Sits as a narrow compatibility helper in docs generation pipeline after `man2html`.
- Improves navigability of generated HTML manpages for known tokens/files.

## Risks
- Fragile string matching: small formatter/tag changes break replacements.
- `news:` and `file:` URI schemes can be blocked or unsupported in modern browsers.
- `file:~` is non-portable and often unresolved; script itself documents this caveat.

## Study notes
- If modernizing docs output, consider parser-based HTML rewriting or templating over literal sed substitutions.
- Keep this script scoped; broad substitutions could accidentally alter unrelated text.
