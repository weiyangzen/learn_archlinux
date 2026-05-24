# Research: sources/virtualization-containers/containerd/.github/ISSUE_TEMPLATE/feature_request.yaml

Source group: `group-028279-ed21e36a015c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/.github/ISSUE_TEMPLATE/bug_report.yaml`

- **Purpose**: Standardizes bug intake for containerd with required reproduction and environment details, plus pre-submit debugging guidance.
- **Important symbols/configuration**:
  - `name`, `description`, `labels: kind/bug`
  - `body` form blocks: `markdown`, `textarea`, `input`
  - Required fields: `Description`, `Describe the results you received and expected`, `What version of containerd are you using?`
  - Diagnostic prompts include `containerd --version`, `runc --version`, `crictl info`, `uname -a`, and optional CRI config dump.
- **Dependencies**: GitHub Issue Forms YAML schema; implicitly depends on reporter access to `ctr`, `containerd`, `runc`, `crictl`, Unix signals.
- **Integration role**: Drives higher-quality bug reports into triage workflows by enforcing baseline data and steering users away from duplicate issues.
- **Risks**:
  - `blank_issues_enabled: true` elsewhere allows bypass of this template.
  - Diagnostic tips are advanced; users may skip them, reducing report quality.
  - Tooling assumptions (`ctr`, `crictl`) may not fit all environments.
- **Study notes**: Strong operational troubleshooting hints (pprof, SIGUSR1 stacks) embedded directly in template, indicating maintainers prioritize actionable runtime diagnostics.

---

### `sources/virtualization-containers/containerd/.github/ISSUE_TEMPLATE/config.yml`

- **Purpose**: Repository-level issue-template behavior and support routing.
- **Important symbols/configuration**:
  - `blank_issues_enabled: true`
  - `contact_links` to GitHub Discussions and CNCF Slack (`#containerd`, `#containerd-dev`).
- **Dependencies**: GitHub issue template config format; availability of Discussions and CNCF Slack.
- **Integration role**: Deflects questions/chatter from issue tracker to support channels, preserving issue tracker for actionable engineering work.
- **Risks**:
  - Allowing blank issues can increase noisy/unstructured submissions.
  - External channel links can age or fragment support history.
- **Study notes**: Policy intent is explicit: “question vs bug” separation is central to community workflow.

---

### `sources/virtualization-containers/containerd/.github/ISSUE_TEMPLATE/cri_kep.yaml`

- **Purpose**: Specialized tracking issue template for Kubernetes SIG-Node integration and KEP-related CRI work.
- **Important symbols/configuration**:
  - `title` pattern: `"[SIG-Node]: <KEP-number - Short Description>"`
  - Labels: `kind/feature`, `area/cri`
  - Default assignees: `mikebrow`, `fuweid`, `samuelkarp`
  - Structured KEP metadata fields (stage, issue/PR, release, owners, liaison, shepherd).
  - Required problem/solution sections.
- **Dependencies**: GitHub Issue Forms; Kubernetes SIG-Node/KEP process vocabulary and release cadence.
- **Integration role**: Creates a bridge artifact between containerd maintainers and Kubernetes feature lifecycle, enabling traceable interop planning.
- **Risks**:
  - Template consistency relies on manual completion (many fields optional/free-text).
  - Hardcoded assignees may become stale as ownership changes.
  - Spelling inconsistency (`liason`) can cause minor confusion in downstream parsing/search.
- **Study notes**: This is governance/process infrastructure, not product code; valuable for understanding how containerd tracks upstream Kubernetes feature alignment.

---

### `sources/virtualization-containers/containerd/.github/ISSUE_TEMPLATE/feature_request.yaml`

- **Purpose**: Lightweight template for general feature proposals.
- **Important symbols/configuration**:
  - `labels: kind/feature`
  - Required fields: problem statement + desired solution
  - Optional `Additional context`.
- **Dependencies**: GitHub Issue Forms schema only.
- **Integration role**: Ensures feature requests include motivation and expected outcome, supporting maintainers’ prioritization and design discussion.
- **Risks**:
  - Minimal structure may lead to underspecified proposals.
  - No explicit prompts for compatibility, performance, or CRI impact.
- **Study notes**: This template complements `cri_kep.yaml`: broad feature intake vs. specialized SIG-Node/CRI tracking.

