# Research: sources/base-system/acl/libacl/acl_to_text.c

## Purpose
Public API to render ACL in conventional multiline textual form.

## Important symbols/config
- `acl_to_text(acl_t acl, ssize_t *len_p)`.
- Delegates to `__acl_to_any_text` with separator `\n`, suffix `\n`, and `TEXT_SOME_EFFECTIVE`.

## Dependencies
- Internal formatter.

## Integration role
Primary human-readable export function matching established ACL tool output style.

## Risks
- Effective-rights comments depend on mask detection logic and may differ from caller expectations.

## Study notes
Includes trailing newline in generated text when non-empty.
