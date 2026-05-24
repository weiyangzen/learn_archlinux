# Research: sources/base-system/systemd/mkosi/mkosi.sanitizers/mkosi.extra/usr/lib/systemd/leak-sanitizer-suppressions

Source group: `group-008543-86962ceda7f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/mkosi/mkosi.sanitizers/mkosi.extra/usr/lib/systemd/leak-sanitizer-suppressions`

**Purpose**
- Defines LeakSanitizer suppression rules for sanitizer-enabled systemd/mkosi environments.
- Current content suppresses leak reports from `libselinux`.

**Important symbols / configuration**
- `leak:libselinux`
  - LeakSanitizer suppression pattern: ignore leak reports whose stack/symbol context matches `libselinux`.

**Dependencies**
- Relies on LeakSanitizer/ASan runtime behavior for suppression-file parsing.
- Relevant only when sanitizer builds/tests are run and this suppression file is loaded by the test/runtime environment.

**Integration role**
- Lives under `usr/lib/systemd/` in `mkosi.extra`, suggesting it is shipped into mkosi-built images used for systemd sanitizer workflows.
- Acts as test-noise control: reduces known/accepted third-party leak reports so CI/debugging can focus on actionable leaks in project code.

**Risks**
- Broad suppression may mask real leaks involving `libselinux` call paths.
- If upstream `libselinux` behavior changes, suppression may become stale (either unnecessary or too permissive).
- Overuse can reduce confidence in leak-clean guarantees.

**Study notes**
- Confirm where this file is loaded in the sanitizer test pipeline (env var or runner config).
- Track justification for this suppression (known upstream issue vs. intentional long-lived allocation).
- Periodically re-test with suppression removed to detect whether it is still needed.

