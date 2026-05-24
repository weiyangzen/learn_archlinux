# Research: sources/gaming/proton/.github/ISSUE_TEMPLATE/compatibility-report.md

Source group: `group-017916-7d6894e44d1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/.github/ISSUE_TEMPLATE/compatibility-report.md`
- Purpose: Structured intake for game compatibility breakage reports, with reproducibility and environment metadata.
- Important symbols/configuration:
  - Front matter: `name: Compatibility Report`, `about: Game compatibility issues.`
  - Required reporter fields: game name, Steam `AppID`, GPU, driver version, kernel version, system-info Gist, Proton version.
  - Confirmation gates: duplicate-check and system-updates-check checkboxes.
  - Diagnostic instruction: run with `PROTON_LOG=1 %command%` and attach `$HOME/steam-$APPID.log`.
  - Workflow guidance in comments for extracting Steam diagnostics and searching related issues/PRs.
- Dependencies:
  - GitHub issue template front matter parsing.
  - Steam client data (`Help > System Information`, `Steam Runtime Diagnostics`).
  - External Gist hosting for large logs/report text.
- Integration role: Primary bug-report template that standardizes triage inputs for Proton maintainers and community debugging.
- Risks:
  - Reporter inconsistency (checkboxes are not enforceable validation).
  - Potential stale examples (kernel/driver versions shown are historical examples).
  - Reliance on external Gist/log attachments can lead to missing or dead links.
- Study notes:
  - This template encodes Proton-specific debugging conventions (`PROTON_LOG` and AppID-based log naming).
  - Triage quality depends heavily on complete repro + environment details.

### `sources/gaming/proton/.github/ISSUE_TEMPLATE/config.yml`
- Purpose: Controls issue-template behavior at repository level.
- Important symbols/configuration:
  - `blank_issues_enabled: false` disables free-form blank issues.
- Dependencies:
  - GitHub Issue Forms/Templates config loader.
- Integration role: Forces contributors into curated templates, improving categorization and minimum report quality.
- Risks:
  - Edge cases that don’t fit templates may be underreported or forced into “Other.”
- Study notes:
  - This file is a governance switch for the whole `.github/ISSUE_TEMPLATE` set.

### `sources/gaming/proton/.github/ISSUE_TEMPLATE/feature-request.md`
- Purpose: Intake for new Proton feature proposals.
- Important symbols/configuration:
  - Front matter: `name: Feature Request`, `about: Suggest an idea for this project`.
  - Confirmation gates: duplicate-check and “already available via system updates” check.
  - Sections: Description, Justification (explicitly “Why Proton instead of Wine?”), Risks, References.
- Dependencies:
  - GitHub template rendering.
  - Reporter knowledge of upstream/downstream boundary (Proton vs Wine).
- Integration role: Channels enhancement discussions with expected architectural justification.
- Risks:
  - Non-technical requests may omit strong Proton-vs-Wine rationale.
  - Optional Risk/References sections can reduce decision quality if skipped.
- Study notes:
  - Template nudges scope control by asking whether the feature belongs in Proton specifically.

### `sources/gaming/proton/.github/ISSUE_TEMPLATE/other.md`
- Purpose: Catch-all issue path when no specific template applies.
- Important symbols/configuration:
  - Front matter: `name: Other`, `about: No other issue template makes sense`.
  - Inline comment reminder: always mention Proton version and game titles impacted.
- Dependencies:
  - GitHub template chooser.
- Integration role: Safety valve to avoid blocking reports that don’t fit predefined categories.
- Risks:
  - Lowest structure; high variance in report quality.
  - Important diagnostics may be omitted unless reporter follows comment guidance.
- Study notes:
  - Necessary complement to `blank_issues_enabled: false`; otherwise valid atypical reports would have no path.

### `sources/gaming/proton/.github/ISSUE_TEMPLATE/whitelist-request.md`
- Purpose: Intake for requests to whitelist games considered issue-free (or near issue-free) under Proton.
- Important symbols/configuration:
  - Front matter: `name: Whitelist Request`, `about: Games tested and found to have no issues.`
  - Fields: game name, Steam AppID, GPU, driver, distro version, system-info Gist, Proton version.
  - Confirmation gates around launch simplicity and workaround constraints (`PROTON_*` env vars).
  - “Issues” checklist includes strict no-issues path and a nuanced “Windows-equivalent but remaining issues” path.
  - Commented guidance for AppID lookup, system report collection, and related-issue search.
- Dependencies:
  - GitHub templates, Steam diagnostics, Gist links.
  - Proton README runtime-config reference URL.
- Integration role: Curates compatibility confidence and helps maintainers decide whitelist eligibility criteria.
- Risks:
  - Checkbox wording appears contradictory/ambiguous (e.g., “runtime config options are necessary” under a no-issues framing).
  - Subjective equivalence to Windows can vary by tester.
  - External link dependence for evidence persistence.
- Study notes:
  - This template encodes policy constraints for “works out of the box” claims and keeps whitelist decisions evidence-backed.

