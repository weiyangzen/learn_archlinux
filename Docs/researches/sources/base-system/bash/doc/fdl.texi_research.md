# Research: sources/base-system/bash/doc/fdl.texi

## Purpose
`fdl.texi` contains the GNU Free Documentation License (GFDL) v1.3 in Texinfo markup for inclusion in larger manuals/doc builds.

## Important symbols/config
- Header/comment intent: file is meant to be `@include`d (no top-level `@node`/section scaffold).
- Core Texinfo constructs used heavily: `@enumerate`, `@item`, `@display`, `@heading`, `@smallexample`, `@group`.
- Canonical legal sections included: preamble, applicability/definitions, verbatim copying, quantity copying, modifications, combining/collections/aggregation, translation, termination, future revisions, relicensing, and addendum usage template.
- URL anchors embedded via `@uref{http://fsf.org/}` and copyleft reference.

## Dependencies
- Requires Texinfo toolchain for rendering (`makeinfo`/manual build pipeline).
- Legal meaning depends on exact textual integrity; downstream converters (HTML/PDF/info) rely on this as source of truth.

## Integration role
- Primary editable license source in the Bash docs tree.
- Likely transformed into other representations (`fdl.txt`, possibly sections in manuals or generated HTML/PDF outputs).

## Risks
- Any accidental textual edit can create legal inconsistency across generated docs.
- Uses historical plaintext URLs (`http`), which may be stale/redirected.
- If downstream generated files are committed separately, there is drift risk when regeneration is missed.

## Study notes
- Prefer this file when tracking authoritative license text in repo history.
- If changing doc pipeline, keep inclusion semantics intact (it is intentionally fragment-like, not a standalone Texinfo book).
