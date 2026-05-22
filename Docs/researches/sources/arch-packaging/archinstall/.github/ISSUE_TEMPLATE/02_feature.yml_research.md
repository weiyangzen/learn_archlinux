# Research: sources/arch-packaging/archinstall/.github/ISSUE_TEMPLATE/02_feature.yml

## Purpose
Defines the GitHub Issue Form for feature requests in `archinstall`, providing a lightweight channel for proposing improvements while nudging contributors to read the project mission statement first.

## Important Symbols / Config
- `name: feature request`, `description: a new feature!`: issue chooser metadata.
- Intro `markdown` block links mission statement in repository README.
- Single `textarea` field:
- `id: freeform`
- `label: describe the request`
- `description`: encourages broadly useful requests.
- `validations.required: true` ensures non-empty submission.

## Dependencies
- GitHub Issue Forms YAML behavior for rendering and field validation.
- External reference:
- `https://github.com/archlinux/archinstall?tab=readme-ov-file#mission-statement`

## Integration Role
- Serves as minimal intake form for product direction feedback.
- Pairs with bug-report form by separating failure triage from roadmap/UX enhancement input.
- Mission-statement link attempts to align requests with project scope and philosophy before submission.

## Risks / Gaps
- Very sparse schema; lacks prompts for use case, alternatives considered, or impact, which can increase back-and-forth during triage.
- Description text (`a new feature!`) is informal and may not communicate quality expectations.
- Dependency on README anchor stability; if anchor changes, guidance becomes broken.

## Study Notes
- Intentionally low-friction form can increase participation but may reduce average proposal quality.
- Candidate improvement area: add structured prompts (problem statement, expected behavior, constraints) without making form heavy.
