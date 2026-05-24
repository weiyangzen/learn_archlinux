# Research: sources/desktop/flatpak/.github/ISSUE_TEMPLATE/feature_request.yml

Source group: `group-009648-2bb7e8333956`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/flatpak/.github/ISSUE_TEMPLATE/bug_template.yml`

**Purpose**
- Defines GitHub Issue Forms schema for Flatpak bug reports.
- Standardizes incoming bug data so triage can classify environment, reproduce steps, and expected vs actual behavior.

**Important symbols / configuration**
- Top-level metadata:
  - `name: Bug Report`
  - `description: Report a bug in Flatpak`
  - `title: "[Bug]: "`
  - `labels: "needs triage"` (auto-label on creation)
- `body` form blocks:
  - Required checklist gates for CoC, duplicate search, app-vs-Flatpak scope check, and non-security confirmation.
  - Required runtime/environment fields:
    - `Flatpak version` (input, required)
    - Linux distribution (dropdown, required, curated distro list + “Other”)
    - Architecture (dropdown, required: i386/x86_64/aarch64/arm/armeb)
  - Optional/required diagnostics:
    - Distro version (input, optional)
    - Reproduction steps (textarea, optional)
    - Expected behavior (required)
    - Actual behavior (required)
    - Additional information (optional)

**Dependencies**
- GitHub Issue Forms YAML format and validation behavior.
- References project policy/security docs and external trackers via links:
  - `CODE_OF_CONDUCT.md`, `SECURITY.md`, project issues, Flathub.

**Integration role**
- Acts as intake contract between users and maintainers for bug triage.
- Pre-filters misrouted reports (security issues, app-specific issues) before maintainer effort.
- Encourages minimum reproducibility structure without forcing strict repro (`How to reproduce` is optional).

**Risks / limitations**
- Optional reproduction field can reduce actionable reports.
- Static distro/arch lists can drift as platforms evolve.
- Security checkbox is advisory; sensitive details may still be posted publicly.
- Single auto-label (`needs triage`) may be too coarse for high-volume queues.

**Study notes**
- Good example of “scope guardrails first, diagnostics second.”
- If adapting, consider making repro required or conditionally required for quality.
- Review dropdown inventories periodically to avoid stale platform taxonomy.

---

### FILE: `sources/desktop/flatpak/.github/ISSUE_TEMPLATE/feature_request.yml`

**Purpose**
- Defines GitHub Issue Form for feature requests with lightweight structure.
- Collects enhancement ideas while enforcing duplicate search and conduct acknowledgment.

**Important symbols / configuration**
- Top-level metadata:
  - `name: Feature request`
  - `description: Request a feature`
  - `title: "[Feature request]: "`
  - `labels: ["enhancement", "needs triage"]` (dual auto-labeling)
- `body`:
  - Required checklist: CoC agreement + duplicate feature search.
  - Required `Suggestion` textarea asking for both requested change and concrete use case(s).

**Dependencies**
- GitHub Issue Forms schema.
- Links to Flatpak Code of Conduct and issue tracker.

**Integration role**
- Creates a structured enhancement funnel distinct from bugs.
- Auto-labels for routing/prioritization (`enhancement` + triage queue).
- Captures rationale/use-case context needed for roadmap discussions.

**Risks / limitations**
- Very minimal schema: no priority, impacted component, alternatives considered, or environment context.
- Can increase triage ambiguity if requests are broad or underspecified despite required text.
- Duplicate prevention relies on user honesty/checklist compliance.

**Study notes**
- Intentionally low-friction form; optimized for idea intake volume over strict specification.
- If backlog quality declines, likely extension points are component selection and problem statement fields.

