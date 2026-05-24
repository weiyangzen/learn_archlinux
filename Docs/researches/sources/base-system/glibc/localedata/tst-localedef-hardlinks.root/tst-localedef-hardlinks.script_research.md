# Research: sources/base-system/glibc/localedata/tst-localedef-hardlinks.root/tst-localedef-hardlinks.script

Source group: `group-002401-dca7b83929a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/localedata/tst-localedef-hardlinks.root/postclean.req`

**Purpose**  
Marks this testroot for cleanup after test execution so test-generated locales do not persist and affect later tests.

**Important symbols/configuration**  
- Comment-only file; semantic signal is the file’s presence/content itself.
- Expressly ties cleanup to test completion.

**Dependencies**  
- Depends on glibc test harness behavior that reads `postclean.req` and performs post-test root cleanup.

**Integration role**  
- Supports test isolation for `tst-localedef-hardlinks` by preventing cross-test contamination in locale installation paths.

**Risks**  
- If ignored by harness, stale locale artifacts can cause nondeterministic behavior in subsequent locale tests.

**Study notes**  
- This is a policy/control artifact, not executable logic; verify harness lookup rules for `*.req` files when debugging cleanup issues.

---

## `sources/base-system/glibc/localedata/tst-localedef-hardlinks.root/test1_locale`

**Purpose**  
Provides a minimal locale source used by the hardlink-related localedef test.

**Important symbols/configuration**  
- `comment_char %`
- `escape_char /`
- Declared “Empty test locale,” and must match `test2_locale` exactly.

**Dependencies**  
- Consumed by `localedef` during test execution.
- Implicit dependency on identical content contract with `test2_locale` to validate hardlink/duplicate handling behavior.

**Integration role**  
- One half of a paired input set designed to produce equivalent locale data for comparison/hardlink checks.

**Risks**  
- Any divergence from `test2_locale` invalidates test assumptions and may produce false failures or mask regressions.

**Study notes**  
- Keep these files synchronized byte-for-byte when modified; treat as coupled fixtures.

---

## `sources/base-system/glibc/localedata/tst-localedef-hardlinks.root/test2_locale`

**Purpose**  
Second minimal locale source paired with `test1_locale` for equivalence-based test behavior.

**Important symbols/configuration**  
- `comment_char %`
- `escape_char /`
- Same “Empty test locale” contract as `test1_locale`.

**Dependencies**  
- Same as `test1_locale`: `localedef` input and strict identity relationship with the sibling locale file.

**Integration role**  
- Enables test to exercise behavior when two locale sources are intentionally identical (likely to trigger dedup/hardlink path).

**Risks**  
- Drift from `test1_locale` breaks test intent and can invalidate hardlink-related assertions.

**Study notes**  
- Review both files together in code review; changes should be mirrored unless test design changes explicitly.

---

## `sources/base-system/glibc/localedata/tst-localedef-hardlinks.root/tst-localedef-hardlinks.script`

**Purpose**  
Sets execution prerequisites for the hardlinks test environment, mainly privilege and container assumptions.

**Important symbols/configuration**  
- `su` at top: requires root to write to `$complocaledir` via `localedef`.
- Comments document assumptions:
  - Uncompressed charmaps are already installed (no `gzip`/copy step needed).
  - Compiled locale directory exists by default for writes.

**Dependencies**  
- Test harness support for script execution and privilege escalation.
- Container image/setup that preinstalls expected charmap/locale directory state.

**Integration role**  
- Environment bootstrap layer ensuring `localedef` can run in-place without extra setup steps, keeping test focused on hardlink behavior.

**Risks**  
- Fails outside expected container/root context.
- Typos/comments can hide implicit assumptions (e.g., “dirctory” typo is harmless but indicates comments are informal).

**Study notes**  
- When porting/rerunning this test elsewhere, validate: root capability, `$complocaledir` writability, and presence of uncompressed charmaps/compiled locale dir before debugging test logic.

