# Research: sources/input/libinput/.gitlab/issue_templates/FeatureRequest.md

Source group: `group-022649-98a8a64e303f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libinput/.gitlab/issue_templates/FeatureRequest.md`

- **Purpose**
  - GitLab issue template for enhancement requests in `libinput`.
  - Sets contributor expectations: feature requests are not commitments, and contributor implementation effort is expected.

- **Important symbols / configuration**
  - Template sections: `Summary`, `Feature details`, `Affected Hardware`, `Implementation in Other Systems`.
  - Embedded guidance URL: `https://wayland.freedesktop.org/libinput/doc/latest/what-is-libinput.html`.
  - Auto-label command: `/label ~enhancement ~"needs triage"`.

- **Dependencies**
  - GitLab issue template rendering and slash-command label handling.
  - Availability/accuracy of linked upstream documentation page.

- **Integration role**
  - Standardizes incoming feature proposals so maintainers get actionable scope/hardware/precedent context.
  - Feeds triage pipeline with consistent initial labels (`enhancement`, `needs triage`).

- **Risks**
  - No hard validation: reporters may leave sections empty.
  - Slash-command behavior may vary if project settings/permissions change.
  - Wording may discourage requests without clear path for contribution onboarding.

- **Study notes**
  - Compare with actual enhancement issues to see completion quality of requested sections.
  - Check whether labels are now better managed via scoped labels or issue forms.
  - Verify if linked docs path/versioning remains stable.

---

## `sources/input/libinput/.gitlab/issue_templates/default.md`

- **Purpose**
  - Default bug-report template for `libinput` issues.
  - Forces reproducibility and diagnostic artifacts (`record` + `debug-events`) to reduce back-and-forth.

- **Important symbols / configuration**
  - Core fields: `Summary`, `Steps to reproduce`, `Required information`.
  - Required info checklist includes:
    - `libinput version`
    - `hardware information`
    - `libinput record` attachment
    - `libinput debug-events --verbose` attachment
  - Reporting guide URL: `https://wayland.freedesktop.org/libinput/doc/latest/reporting-bugs.html`.
  - Auto-label command: `/label ~"bug" ~"needs triage"`.
  - Policy constraints in comments: avoid long pasted logs; attach files; keep recordings short.

- **Dependencies**
  - GitLab templates + label slash commands.
  - `libinput` tooling availability (`libinput record`, `libinput debug-events`).
  - Reporter ability to collect/attach artifacts in accepted formats.

- **Integration role**
  - Establishes minimum debugging payload for maintainers and contributors.
  - Supports triage prioritization and reproducibility checks before deeper investigation.

- **Risks**
  - User noncompliance (missing attachments, old versions, long traces) can still bypass structure.
  - Heavy data-collection requirements may reduce report volume/quality from less technical users.
  - Manual triage burden remains if templates are filled superficially.

- **Study notes**
  - Review issue tracker for common missing fields to identify where issue forms/required inputs could help.
  - Check whether attachment size limits or retention policies affect diagnostic usability.
  - Validate if current stable-version guidance aligns with project release cadence.

