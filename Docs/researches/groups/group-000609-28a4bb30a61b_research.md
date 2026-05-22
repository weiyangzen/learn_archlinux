# Group Research Trace: group-000609-28a4bb30a61b

## Scope Summary
This group covers four root-level ACL test scripts under `sources/base-system/acl/test/root/`. Collectively they validate:
- `getfacl` output formatting stability.
- end-to-end ACL permission resolution across users/groups/masks and file types.
- `setfacl --restore` correctness for setuid restoration after ownership transitions.
- `setfacl` mutation semantics, mask recalculation, and error messaging.

The set forms a layered test strategy: one focused formatter check, one broad permission behavior scenario, and two command-specific regression suites.

## Per-file Research Docs Written
- `Docs/researches/sources/base-system/acl/test/root/getfacl.test_research.md`
- `Docs/researches/sources/base-system/acl/test/root/permissions.test_research.md`
- `Docs/researches/sources/base-system/acl/test/root/restore.test_research.md`
- `Docs/researches/sources/base-system/acl/test/root/setfacl.test_research.md`

## Notes
All manifest-listed files were read fully from local workspace and documented one-to-one.
