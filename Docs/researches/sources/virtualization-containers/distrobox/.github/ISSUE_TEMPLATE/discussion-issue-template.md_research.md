# Research: sources/virtualization-containers/distrobox/.github/ISSUE_TEMPLATE/discussion-issue-template.md

Source group: `group-029490-e4477275cafc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/distrobox/.github/ISSUE_TEMPLATE/bug_report.md`

- **Purpose**: Standardizes bug intake for Distrobox, with strong triage guidance focused on **v2-only** bug discussions.
- **Important symbols/configuration**:
  - YAML front matter: `name: Bug report`, `title: "[Error]"`, `labels: bug`, empty `assignees`.
  - Prominent banner text redirects users to v2 announcement and asks users to check docs/open/closed issues first.
  - Required reporting structure: bug description, reproduction, expected behavior, verbose logs, runtime/environment details.
- **Dependencies**:
  - GitHub Issue Templates (Markdown + front matter parsing).
  - External tooling context requested from users: `podman`/`docker`/`lilipod`, plus `podman logs`/`docker logs`.
- **Integration role**: Improves maintainer triage quality by forcing reproducibility and environment metadata, reducing duplicate/low-signal bug reports.
- **Risks**:
  - Text can become stale (e.g., “only discussing bugs relative to v2”).
  - Minor wording typo (“Which version or podman...”) may reduce polish.
  - No hard validation; users can still submit incomplete reports.
- **Study notes**:
  - Key operational signal is explicit log collection with `--verbose` and container engine logs.
  - Version-scope policy is embedded directly in template content, not enforced by automation.

## FILE: `sources/virtualization-containers/distrobox/.github/ISSUE_TEMPLATE/discussion-issue-template.md`

- **Purpose**: Captures discussion/question-style issues in a structured way (problem, proposed solution, alternatives, context).
- **Important symbols/configuration**:
  - YAML front matter: `name: Discussion issue template`, `title: "[Discussion]"`, `labels: question`, empty `assignees`.
  - Prompting text is generic and partially placeholder-like (`about: Describe this issue template's purpose here.`).
- **Dependencies**:
  - GitHub Issue Templates behavior for front matter-based prefill/labeling.
- **Integration role**: Provides a non-bug/non-feature lane for exploratory or support-style conversations while still collecting decision-relevant context.
- **Risks**:
  - Generic `about` text suggests template may be unfinished or less curated.
  - Could overlap with feature requests due to similar prompt structure.
- **Study notes**:
  - Label choice (`question`) is the primary routing mechanism distinguishing this from enhancements/bugs.

## FILE: `sources/virtualization-containers/distrobox/.github/ISSUE_TEMPLATE/feature_request.md`

- **Purpose**: Standard feature proposal intake for enhancements.
- **Important symbols/configuration**:
  - YAML front matter: `name: Feature request`, `title: "[Suggestion]"`, `labels: enhancement`, empty `assignees`.
  - Structured prompts: problem statement, desired solution, alternatives, additional context.
- **Dependencies**:
  - GitHub Issue Templates front matter parsing and label assignment.
- **Integration role**: Channels roadmap ideas into a consistent format that supports comparison, prioritization, and discussion.
- **Risks**:
  - No mandatory fields or schema enforcement, so proposal quality may vary.
  - Potential ambiguity with discussion template when users are unsure whether request is actionable.
- **Study notes**:
  - The wording mirrors common OSS feature template patterns, likely intended for low friction and broad contributor familiarity.

