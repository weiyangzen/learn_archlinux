## `sources/base-system/procps/po-man/uk.po` (chunk `57c899f24ce4-00004-of-00004`)

- **Purpose**
  - Ukrainian gettext catalog content for procps/procps-ng man pages, specifically a tail chunk dominated by `#~` **obsolete** entries (no longer active translations).
  - Preserves historical msgids/msgstr pairs for manpage text, option descriptions, headings, field names, and examples (`watch`, `ps`, `top`, `vmstat`, `pkill`, `sysctl`, `libproc2` docs, etc.).

- **Important symbols/configuration in this chunk**
  - `#~ msgid` / `#~ msgstr`: obsolete translation units.
  - `#, no-wrap`: formatting directive to keep literal wrapping (important for manpage macros/layout).
  - Embedded roff/man macros and escapes: `.br`, `.IP`, `.sp`, `B<...>`, `I<...>`, `E<.UR ...>`, `\\*(XX`, `\\(bu`, etc.
  - Many spacing-sensitive variants of section headers (`NAME`, `SYNOPSIS`, `DESCRIPTION`, etc.) indicating formatting-tuned strings.
  - Literal option/help text and status tables (e.g., scheduler classes `TS/FF/RR/...`, exit codes, environment variable names like `LIBPROC_HIDE_KERNEL`).

- **Dependencies**
  - GNU gettext PO workflow (merge/update/compile pipeline).
  - procps manpage generation stack (roff/groff/man-db conventions reflected in strings).
  - Upstream English man sources: msgids mirror source text structure and macroized formatting.

- **Integration role**
  - Acts as localization source-of-truth/history for Ukrainian manpage output in the procps packaging flow.
  - Obsolete block suggests this chunk mainly supports translator maintenance/audit rather than current rendered docs.

- **Risks observed**
  - High density of obsolete entries can hide real active-translation gaps and make review noisy.
  - Formatting-fragile strings (escaping, spacing, roff macros) are easy to break if revived or copied.
  - Potential semantic translation issues exist in historical entries (example pattern: signal API wording around `sigqueue(3)` vs `kill(2)` appears inconsistent), reinforcing need to validate against current upstream msgids before reuse.
  - Repeated near-duplicates with whitespace differences increase merge conflict and drift risk.

- **Study notes**
  - Treat this chunk as **historical/retired catalog data**, not definitive current behavior docs.
  - If researching current command semantics, cross-check active (non-`#~`) entries or upstream man sources.
  - For localization QA, prioritize:
    1. macro/escape correctness,
    2. option semantics fidelity,
    3. whitespace-sensitive heading consistency.
