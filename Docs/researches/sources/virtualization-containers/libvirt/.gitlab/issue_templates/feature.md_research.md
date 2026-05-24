# Research: sources/virtualization-containers/libvirt/.gitlab/issue_templates/feature.md

Source group: `group-029526-3fa780b6f800`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/.gitlab/issue_templates/bug.md`

### Purpose
Defines the GitLab bug report template for libvirt, guiding reporters to provide reproducible, environment-specific diagnostics.

### Important symbols / configuration
- Required reporting fields are structured as Markdown headings/lists:
  - `Software environment` with:
    - Operating system
    - Architecture
    - kernel version
    - libvirt version
    - Hypervisor and version
  - `Description of problem`
  - `Steps to reproduce` (numbered 1–3 scaffold)
  - `Additional information`
- Embedded guidance comments reference:
  - `https://libvirt.org/bugs.html#how-to-file-high-quality-bug-reports`
  - `https://libvirt.org/kbase/debuglogs.html` (logging setup)
- Prompts for attachments: XML configs, logs, stack traces, optional compression.

### Dependencies
- GitLab issue template mechanism (`.gitlab/issue_templates/` path convention).
- External documentation URLs for bug quality and debug logging practices.

### Integration role
Acts as an intake quality gate for upstream bug triage by normalizing metadata and reproduction info before maintainers investigate.

### Risks
- Template fields are not technically enforced; users can submit incomplete reports.
- Reliance on external links means guidance quality depends on doc availability/currentness.
- Limited reproduction scaffold (3 steps) may be too minimal for complex failures.

### Study notes
- Good example of lightweight, comment-driven contributor UX.
- Environment/version granularity reflects virtualization debugging needs (kernel + hypervisor + libvirt versions).

---

## `sources/virtualization-containers/libvirt/.gitlab/issue_templates/feature.md`

### Purpose
Defines the GitLab feature request template while explicitly setting contributor-expectation boundaries for an open-source project.

### Important symbols / configuration
- Long HTML comment block communicates policy:
  - Feature requests indicate demand, not implementation commitment.
  - Community contributions/patches via mailing list are encouraged.
- Structured sections:
  - `Goal` (explicitly asks for outcome, not design specifics)
  - `Technical details` (design suggestions, versions, implementation detail)
  - `Additional information`

### Dependencies
- GitLab issue template loading.
- Community workflow dependency on mailing list discussion (called out in template text).

### Integration role
Channels feature requests into a problem-first format while aligning submitter expectations with libvirt’s volunteer-driven development model.

### Risks
- Non-enforceable guidance may still yield solution-biased or underspecified requests.
- Users unfamiliar with mailing-list workflow may not follow through with patches/discussion.
- Potential mismatch between requested goals and available contributor capacity remains unresolved by template alone.

### Study notes
- Strong governance messaging is embedded directly in the template, not only in external docs.
- Separation of `Goal` vs `Technical details` is a useful pattern for reducing premature design lock-in.

