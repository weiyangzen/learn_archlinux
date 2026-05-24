# Research: sources/base-system/shadow/tests/grouptools/groupadd/17_groupadd_add_systemgroup/config/etc/default/useradd

Source group: `group-006076-5f59c25c90c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/17_groupadd_add_systemgroup/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` in a `shadow` grouptools test case (`groupadd` scenario).
- Provides deterministic non-production defaults so test behavior is isolated from host system defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual shell path; useful to detect accidental reliance on real system shell defaults.
- `GROUP=10`: default primary group ID when useradd is invoked with `-n`.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: account disable grace period after password expiry.
- `EXPIRE=2007-12-02`: explicit default account expiry date.
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Consumed by `useradd(8)` default parsing logic (the file format and keys match `useradd` defaults).
- In test context, depends on test harness redirecting config lookup to this fixture path rather than real `/etc/default/useradd`.

**Integration role**
- Lives under a `groupadd` test directory, so likely part of a shared fake `/etc` tree used by multiple account/group tools during scenario setup.
- Helps ensure reproducibility when tools in the suite read account-creation defaults indirectly or through shared config-loading code.

**Risks / edge cases**
- Contains intentionally invalid/nonstandard runtime values (`/bin/foobar`, past `EXPIRE`), so reusing it outside tests could cause failures or surprising account state.
- Ambiguity risk: some fields may be irrelevant unless specific `useradd` flags are used; test assertions must avoid over-attributing effects.
- If test harness fails to isolate paths, host configuration bleed-through or fixture leakage can invalidate results.

**Study notes**
- Treat this as fixture data, not normative defaults.
- When debugging related tests, verify which keys are actually read in the code path under test and under what CLI flags.
- Check whether this file is used directly in this case or only included as part of a common config directory snapshot.

