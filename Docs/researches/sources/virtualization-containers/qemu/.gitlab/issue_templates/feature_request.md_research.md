# Research: sources/virtualization-containers/qemu/.gitlab/issue_templates/feature_request.md

Source group: `group-036057-76b420e5be2f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/.gitlab/issue_templates/bug.md`

**Purpose**
- GitLab issue template for upstream QEMU bug reports.
- Forces structured bug intake so maintainers can triage/reproduce quickly.

**Important symbols/configuration**
- Markdown comment blocks provide reporter guidance (test against latest `qemu.git`, support window, security reporting path).
- Required environment fields for both host and guest (OS, kernel, architecture, QEMU flavor/version, command line).
- Repro scaffold (`Description`, numbered `Steps to reproduce`, `Additional information`).
- Critical GitLab quick action: `/label ~"kind::Bug"` (explicitly marked “do not remove”).

**Dependencies**
- GitLab issue template mechanism and quick-action label parsing.
- External QEMU docs/URLs referenced for source builds, bug reporting, and security process.
- Optional operational dependency on libvirt logs path for extracting effective QEMU CLI.

**Integration role**
- Standardizes incoming bug reports in QEMU’s GitLab workflow.
- Connects report quality expectations to maintainers’ supported-version policy.

**Risks**
- Reporter may omit/minimize reproducer, reducing triage value.
- If label line is removed, issue classification/automation may break.
- Security issues might be mistakenly filed publicly despite warning.

**Study notes**
- Template strongly emphasizes reproducibility and version hygiene.
- Distinguishes upstream responsibility vs distro-packaged older versions.

---

### FILE: `sources/virtualization-containers/qemu/.gitlab/issue_templates/feature_request.md`

**Purpose**
- GitLab template for feature requests, setting realistic contributor-driven expectations.
- Encourages demand signaling plus patch-driven discussion on mailing list.

**Important symbols/configuration**
- Sections are intentionally high-level: `Goal`, `Technical details`, `Additional information`.
- Guidance explicitly asks to separate desired outcome from implementation specifics.
- Critical GitLab quick action: `/label ~"kind::Feature Request"`.

**Dependencies**
- GitLab issue templates + quick-action labels.
- QEMU community process dependency: mailing-list based design/patch discussion.

**Integration role**
- Channels feature ideas into a consistent format and auto-categorizes them.
- Reinforces project governance norms (requests are not implementation commitments).

**Risks**
- Vague goals can lead to low-actionability requests.
- Users may misinterpret template submission as roadmap commitment.
- Missing label line can reduce discoverability/triage routing.

**Study notes**
- Tone is expectation-management first, then collaboration invitation.
- Lightweight structure reflects exploratory nature of feature ideation.

