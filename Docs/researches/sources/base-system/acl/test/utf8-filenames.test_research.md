# Research: sources/base-system/acl/test/utf8-filenames.test

## Purpose
Regression test for `setfacl --restore` handling of very long UTF-8 path components and multibyte filenames.

## Important Symbols / Config
- Defines long UTF-8 variable `UPATH` (~250-byte component) and nests it across multiple path levels.
- Workflow: create deep UTF-8 path/file, dump ACL with `getfacl`, restore using `setfacl --restore`, cleanup.
- References Red Hat bug `183181`.

## Dependencies
- UTF-8-safe shell/environment, `mkdir`, `touch`, `getfacl`, `setfacl`.
- Filesystem limits around `NAME_MAX` and path length.

## Integration Role
Protects against encoding/length regressions in ACL restore parser and pathname processing.

## Risks
- Encoding handling may vary by locale/filesystem; malformed terminal encoding can break script interpretation.
- File begins lines with leading `+` in comments, which may be legacy diff artifact and could confuse strict parsers if harness rules changed.

## Study Notes
- Test intentionally targets near-small `NAME_MAX` boundaries to trigger historical edge paths.
