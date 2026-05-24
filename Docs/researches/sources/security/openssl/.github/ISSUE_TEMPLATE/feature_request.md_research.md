# Research: sources/security/openssl/.github/ISSUE_TEMPLATE/feature_request.md

Source group: `group-026784-d36511f0b54d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/.github/ISSUE_TEMPLATE/bug_report.md`

- **Purpose**: GitHub Issue Form template for defect reports; guides reporters to provide reproducible technical detail instead of support questions.
- **Important symbols/configuration**:
  - YAML front matter: `name: Bug report`, `labels: 'issue: bug report'`, `about: Report a defect in the software`.
  - Body is mostly HTML comments (hidden instructions) with required reporting expectations.
  - Explicit version-era split for build diagnostics:
    - pre-1.1.1: config output from configuration command.
    - 1.1.1+: `perl configdata.pm --dump`.
- **Dependencies**:
  - GitHub issue template parsing (`.github/ISSUE_TEMPLATE` + front matter keys).
  - References OpenSSL support doc URL and `configdata.pm` tooling in OpenSSL trees.
- **Integration role**: Triage quality gate; funnels user-support traffic away from Issues and improves maintainers’ ability to reproduce/diagnose bugs.
- **Risks / gaps**:
  - Guidance is comment-only; users can submit empty/minimal issues.
  - Hardcoded `master` support-doc link may drift with branch naming/version policy.
  - Mixed-version instructions may still confuse users unfamiliar with build internals.
- **Study notes**:
  - Compare with other templates to ensure consistent redirection to Discussions/support.
  - If researching process quality, check whether repo also uses issue forms with required fields (vs freeform markdown templates).

---

### `sources/security/openssl/.github/ISSUE_TEMPLATE/documentation.md`

- **Purpose**: Template for documentation defects/missing docs reports.
- **Important symbols/configuration**:
  - YAML front matter: `name: Documentation`, `labels: 'issue: documentation'`, `about: Report an error in (or missing) documentation`.
  - Hidden comment requests: OpenSSL version, where doc issue occurred (e.g., man page), and missing command/API name.
- **Dependencies**:
  - GitHub issue template front matter and label automation.
- **Integration role**: Separates doc issues from code bugs/features, improving labeling and routing.
- **Risks / gaps**:
  - No mandatory fields; issue quality depends on reporter compliance.
  - Doesn’t explicitly request expected-vs-actual wording or proposed correction.
- **Study notes**:
  - Useful signal for maintainers doing doc backlog triage by label.
  - Lightweight template suggests low friction over strict structure.

---

### `sources/security/openssl/.github/ISSUE_TEMPLATE/feature_request.md`

- **Purpose**: Template for proposing new functionality/enhancements.
- **Important symbols/configuration**:
  - YAML front matter: `name: Feature request`, `labels: 'issue: feature request'`, `about: Propose a feature you would like to see added in the software`.
  - Hidden comment redirects usage questions to support resources.
  - Includes markdown code-fencing examples for reproducible command/code context.
- **Dependencies**:
  - GitHub issue template mechanism and label assignment.
  - External support doc link for non-feature support cases.
- **Integration role**: Keeps feature proposals distinct from bugs/questions and nudges structured technical submissions.
- **Risks / gaps**:
  - No prompts for motivation, alternatives, compatibility/security impact, or API design implications.
  - Comment-only guidance can be ignored.
- **Study notes**:
  - Compared to stricter issue forms, this is intentionally minimal and maintainer-driven in follow-up.

---

### `sources/security/openssl/.github/ISSUE_TEMPLATE/question.md`

- **Purpose**: Deflects question-type issues to Discussions Q&A.
- **Important symbols/configuration**:
  - YAML front matter: `name: Question`, `labels: 'issue: question'`, `about: Please use Q&A in Discussions instead`.
  - Visible body contains direct link to Discussions new-question URL with `category=q-a`.
- **Dependencies**:
  - GitHub Discussions must be enabled with matching `q-a` category slug.
- **Integration role**: Enforces issue tracker scope discipline by moving support traffic to Discussions.
- **Risks / gaps**:
  - If Discussions category URL/slug changes, redirect path breaks.
  - Users may still open wrong issue types; this template only helps when selected.
- **Study notes**:
  - This is the only template with visible text (not hidden comments), indicating explicit hard-stop behavior for misuse of Issues.

