# Research: sources/base-system/acl/man/man3/acl_to_any_text.3

## Purpose
Documents Linux-specific `acl_to_any_text(3)`, flexible ACL formatter with prefix/separator/options controls.

## Important symbols/config
- Function: `char *acl_to_any_text(acl_t acl, const char *prefix, char separator, int options)`.
- Option flags: `TEXT_ABBREVIATE`, `TEXT_NUMERIC_IDS`, `TEXT_SOME_EFFECTIVE`, `TEXT_ALL_EFFECTIVE`, `TEXT_SMART_INDENT`.
- Produces allocated string; release with `acl_free`.
- Errors: `EINVAL` invalid/untranslatable ACL, `ENOMEM`.

## Dependencies
- Header: `acl/libacl.h`.
- Related parser/formatter APIs: `acl_from_text`, `acl_to_text`.

## Integration role
Human-facing export utility for diagnostics, reporting, and ACL-preserving text dumps.

## Risks
- Name resolution behavior can vary with account database state unless `TEXT_NUMERIC_IDS` is used.
- Effective-permission comments are presentation features, not ACL data.

## Study notes
Use numeric IDs for stable machine-diff outputs across environments.
