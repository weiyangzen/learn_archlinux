# Research: sources/base-system/acl/test/malformed-restore-double-owner.acl

## Purpose
Negative-test fixture for `setfacl --restore`, intentionally malformed by including duplicate `# owner:` metadata lines.

## Important Symbols / Config
- Duplicate headers:
  - `# owner: USER`
  - `# owner: USER`
- Contains otherwise valid ACL body entries for user/group/other.

## Dependencies
- Consumed by `malformed-restore.test` after USER/GROUP token substitution.

## Integration Role
Input corpus for validating parser rejection and error handling of malformed restore files.

## Risks
- If parser behavior loosens unexpectedly, this fixture could stop triggering failure and miss regression detection.

## Study Notes
- Uses placeholder tokens so one fixture works across environments.
