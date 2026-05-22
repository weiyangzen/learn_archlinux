# Research: `sources/base-system/acl/man/man1/Makemodule.am`

## Purpose
Automake fragment that declares which section-1 manpages are distributed for the ACL utilities package.

## Important Symbols / Config
- `dist_man_MANS += ...`: appends manpage paths to the distribution manpage list.
- Declared entries:
  - `man/man1/chacl.1`
  - `man/man1/getfacl.1`
  - `man/man1/setfacl.1`

## Dependencies
- Automake build system variable semantics (`dist_man_MANS`).
- Presence of the referenced manpage source files in tree.

## Integration Role
- Build/distribution wiring for documentation artifacts.
- Ensures these manpages are included in release tarballs and installable docs flows.

## Risks
- If paths drift or files are renamed, packaging can silently miss manpages or fail at dist/check stages.
- `chacl.1` is included even though it is a compatibility-oriented command; removing it here changes shipped CLI docs surface.

## Study Notes
- Very small but critical manifest-style file; correctness is path-precision dependent.
- No logic beyond list declaration.
