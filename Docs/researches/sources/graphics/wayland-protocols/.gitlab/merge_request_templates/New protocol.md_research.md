# Research: sources/graphics/wayland-protocols/.gitlab/merge_request_templates/New protocol.md

Source group: `group-022176-df407339d8b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/.gitlab/merge_request_templates/New protocol.md`

**Purpose**
- Defines a standardized merge request checklist/template for proposing a **new Wayland protocol**.
- Enforces pre-merge process gates rather than technical code requirements.

**Important symbols / configuration**
- Checklist items:
  - `Review`
  - `Implementations`
  - `ACKs from members`
- Auto-label command:
  - `/label ~"New Protocol" ~"In 30 day discussion period" ~"Needs acks" ~"Needs implementations" ~"Needs review"`
- These labels encode workflow state and discussion maturity.

**Dependencies**
- GitLab feature dependency: quick action `/label` must be supported in MR descriptions/comments.
- Process dependency: project governance requiring review, implementation evidence, and member ACKs.

**Integration role**
- Lives under `.gitlab/merge_request_templates`, so it plugs into GitLab MR template selection.
- Acts as coordination metadata for maintainers, reviewers, and automation/reporting based on labels.

**Risks**
- Human-process risk: checkboxes may be ticked without substantive completion.
- Label drift risk: if label names change in project settings, quick-action line becomes stale.
- Ambiguity risk: “Implementations” and “ACKs from members” are not scoped here (count/criteria unspecified).

**Study notes**
- Compare with other MR templates in the repo to infer governance differences between protocol types.
- Verify whether bots/CI consume these labels for policy enforcement or if this is purely manual workflow.

