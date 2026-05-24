# Research: sources/graphics/wlroots/.gitlab/issue_templates/Default.md

Source group: `group-022269-a62a11b81cfd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wlroots/.gitlab/issue_templates/Default.md`

**Purpose**
- GitLab default issue template comment block for wlroots.
- Sets contributor expectations before submitting issues.

**Important symbols/configuration**
- Markdown HTML comment (`<!-- ... -->`) means guidance is shown in editor but not in rendered issue.
- Policy points encoded in text:
  - End users should report to their compositor first.
  - No proprietary-driver-related issues.
  - No support questions in tracker; redirect to IRC (`#wlroots` on Libera Chat).
  - Require full compositor debug logs and crash stack traces with debug symbols.

**Dependencies**
- Depends on GitLab issue template discovery via `.gitlab/issue_templates/`.
- Social/process dependency on compositor maintainers and IRC support channel.

**Integration role**
- First-line triage filter to reduce off-topic/low-signal bug reports.
- Improves bug reproducibility by requesting logs and symbolized traces.

**Risks**
- Guidance is advisory, not enforced; users can ignore it.
- Channel references (IRC/network names) can become stale.
- “No proprietary drivers” rule may be interpreted inconsistently without explicit rationale.

**Study notes**
- This is process/documentation infrastructure, not runtime code.
- If researching bug workflow quality, compare with other template files (bug/feature/security) and any contributing docs for consistency.

