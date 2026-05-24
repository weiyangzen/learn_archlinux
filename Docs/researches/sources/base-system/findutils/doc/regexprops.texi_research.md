# Research: sources/base-system/findutils/doc/regexprops.texi

Source group: `group-002077-4b1301f1144c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/findutils/doc/regexprops.texi`

**Purpose**
- Texinfo reference section documenting regex semantics for multiple `findutils`-exposed regex dialects.
- Serves as user-facing behavior contract for `-regextype`-style syntax choices (e.g., `findutils-default`, `grep`, `egrep`, `awk`, POSIX variants, `emacs`, `gnu-awk`).

**Important Symbols / Configuration Surface**
- Organized as `@node`/`@subsection` entries per dialect, with a top `@menu`.
- Defines operator meaning and escaping differences per dialect:
  - Quantifiers: `+`, `?`, `*` vs escaped forms (`\+`, `\?`, `\*`) depending on basic vs extended style.
  - Grouping/alternation: `\(...\)` + `\|` (basic/emacs-like) vs `(...)` + `|` (extended/awk-like).
  - Anchors `^`/`$`: context-sensitive in some dialects; always-anchor behavior in others (outside bracket expressions).
  - Intervals: `\@{...\@}` vs `@{...@}` and handling of invalid intervals (rejected vs treated as literals).
  - GNU extensions: `\w \W \< \> \b \B \` \'` supported in many dialects, explicitly unsupported in `awk`/`posix-awk`.
- Repeatedly states “longest possible match” rule across dialects.

**Dependencies**
- Texinfo markup/toolchain (`@menu`, `@node`, `@table`, `@enumerate`) for manual generation.
- Conceptual dependency on regex engine behaviors being described (GNU/Posix/awk/emacs-flavored semantics), though this file itself is documentation-only.

**Integration Role**
- Central compatibility matrix explaining why identical patterns behave differently under different regex types.
- Helps prevent misuse of escapes and operators when switching dialects.
- `posix-egrep` is explicitly aliased to `egrep` in documentation.

**Risks / Maintenance Concerns**
- High drift risk: implementation changes in any regex backend can silently invalidate docs.
- Subtle inconsistencies are easy to introduce (e.g., “invalid intervals rejected” vs “treated as literals” differs by section).
- Heavy duplication across sections increases edit/consistency burden.

**Study Notes**
- Best way to read: compare sections by axis:
  1. grouping/alternation syntax,
  2. quantifier escaping,
  3. GNU extension availability,
  4. anchor context rules,
  5. invalid interval handling.
- Practical takeaway: regex portability across `findutils` regex types is non-trivial; patterns should be written for a specific declared dialect.

