# Research: sources/arch-packaging/packages/iptables/LICENSES/GPL-2.0-only.txt

## Purpose
Provides the full GNU General Public License v2 (only) text for components in this package that require copyleft redistribution terms.

## Important symbols/config
- Scope clause (Section 0): defines covered "Program" and derivative works.
- Redistribution clauses (Sections 1-3): source/object distribution obligations and source-offer requirements.
- Copyleft trigger (Section 2b): derivative whole must be licensed under GPL terms.
- Termination/compliance behavior (Section 4, Section 6): non-compliant distribution voids rights; recipients inherit license rights.
- Warranty disclaimer and liability limitation (Sections 11-12).

## Dependencies
- Compliance dependency: referenced by packaging/legal review workflows expecting exact GPL-2.0-only text.
- Content dependency: no runtime software dependency; pure legal artifact.

## Integration role
- Paired with permissive license artifacts in the same `LICENSES/` folder to represent mixed-license packaging inputs.
- Enables downstream redistributors to satisfy "license copy included" obligations directly from source package contents.

## Risks
- Any textual edits can create legal ambiguity versus canonical GPL v2 language.
- Incorrectly using this file when actual upstream code is `GPL-2.0-or-later` could create policy mismatch.
- Tooling may misclassify if filename/content diverge from SPDX expectations.

## Study notes
- File metadata: ASCII text, 117 lines, 17,337 bytes.
- Contains canonical FSF address and "How to Apply" appendix text; this indicates a complete reference copy rather than a shortened notice.
