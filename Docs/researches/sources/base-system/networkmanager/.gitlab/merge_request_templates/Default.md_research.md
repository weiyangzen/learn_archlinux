# Research: sources/base-system/networkmanager/.gitlab/merge_request_templates/Default.md

Source group: `group-003885-590684160054`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/.gitlab/merge_request_templates/Default.md`

### Purpose
Defines the default Merge Request description template for the NetworkManager GitLab project.  
It standardizes contributor input into three parts: `Summary`, `Purpose`, and a contribution `Checklist`.

### Important Symbols / Configuration
- Section headers used in every MR:
  - `## Summary`
  - `## Purpose`
  - `## Checklist`
- Hardcoded policy reference:
  - `https://gitlab.freedesktop.org/NetworkManager/NetworkManager/-/blob/main/CONTRIBUTING.md`
- Checklist requirements encode contribution standards:
  - commit subject prefix by area (examples: `nmcli:`, `core:`)
  - commit message rationale
  - source formatting
  - documentation updates
  - unit tests when applicable
  - `NEWS` updates for notable changes (features/behavior/API deprecations)

### Dependencies
- Process dependency on project documentation (`CONTRIBUTING.md`).
- Process dependency on `NEWS` file maintenance.
- Implicit dependency on GitLab’s merge request template mechanism.

### Integration Role
Acts as a governance and quality gate at MR creation time.  
It does not affect runtime behavior; it affects review quality, contributor consistency, and release-note hygiene.

### Risks
- Template can become stale if `CONTRIBUTING.md` expectations evolve.
- Being advisory (checkboxes) means compliance is not technically enforced.
- Examples of prefixes (`nmcli:`, `core:`) may be interpreted too narrowly if broader prefix taxonomy exists elsewhere.

### Study Notes
- Treat this as contributor workflow metadata, not product code.
- For repository research, cross-check with:
  - contribution policy docs
  - CI/lint hooks (to see what is actually enforced vs. template guidance)
  - release process around `NEWS` updates.

