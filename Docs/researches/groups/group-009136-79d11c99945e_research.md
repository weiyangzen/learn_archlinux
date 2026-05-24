### FILE: `sources/base-system/systemd/test/test-network/.gitattributes`

- **Purpose**
  - Marks files matching `conf/*.key` in this test directory as `generated`, signaling they are build/test artifacts rather than hand-maintained source.

- **Important symbols / configuration**
  - Pattern: ``/conf/*.key``
  - Attribute: ``generated``
  - Leading `/` anchors the pattern to this `.gitattributes` directory scope (the local `conf/` subdir under `test-network`).

- **Dependencies**
  - Relies on Git attribute handling (`.gitattributes` semantics).
  - No runtime dependency for systemd itself; this is repository metadata for VCS/tooling behavior.

- **Integration role**
  - Helps repository tooling and reviewers treat key files in `conf/` as generated content.
  - Can reduce noise in diffs/review workflows and align with export/archive or linguist-style tooling that respects attributes.

- **Risks / caveats**
  - If a file in `conf/*.key` is manually edited or intended as canonical input, it may be mislabeled as generated.
  - Scope is narrow: only `*.key` under this directory’s `conf/`; similar generated files elsewhere need separate rules.

- **Study notes**
  - Verify whether test scripts actually regenerate these `.key` files; attribute should match real provenance.
  - Check nearby test harness/docs for expectations around committed generated fixtures vs ephemeral artifacts.
