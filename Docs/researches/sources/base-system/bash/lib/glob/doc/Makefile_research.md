# Research: sources/base-system/bash/lib/glob/doc/Makefile

## Purpose
This Makefile provides a minimal documentation build/cleanup interface for the `lib/glob/doc` subtree. It does not generate formatted Texinfo output; it only copies the source `.texi` file to a `.info` filename.

## Important Symbols / Config
- `all` target:
  - `cp glob.texi glob.info`
- Cleanup targets (aliased to same recipe):
  - `clean distclean mostlyclean maintainer-clean`
  - `rm -f glob.?? glob.info`

## Dependencies
- Runtime tools invoked by recipes:
  - `cp`
  - `rm`
- Local file dependency:
  - `glob.texi` must exist for `all` target to succeed.

## Integration Role
- Sits in Bash source tree at `sources/base-system/bash/lib/glob/doc` as a very lightweight doc artifact helper.
- Exposes conventional GNU cleanup target names so higher-level build tooling can call expected targets even in this stub-like directory.

## Risks / Observations
- `all` does not run `makeinfo`; generated `glob.info` is just a renamed copy of `glob.texi`.
- `rm -f glob.??` may remove any two-character extension files prefixed with `glob.` in this directory, which is broad but limited in scope.
- No `.PHONY` declarations; behavior depends on filesystem state if files named like targets exist.

## Study Notes
- This appears intentionally minimal, likely to satisfy build-system contract rather than produce final docs.
- If full documentation generation is expected, this file is a likely customization point.
