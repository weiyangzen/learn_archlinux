# Research: sources/multimedia/ffmpeg/doc/APIchanges

Source group: `group-023277-9bfe059efc76`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/doc/.gitignore`

- **Purpose**: Keeps generated documentation artifacts out of version control in `doc/`.
- **Important symbols/config**: Ignore patterns for generated manpages (`/*.1`, `/*.3`), HTML/POD outputs, generated texi fragments (`/config.texi`, `/avoptions_*.texi`), test output (`/fate.txt`), and helper output (`/print_options`).
- **Dependencies**: Tied to FFmpeg doc build tooling (Texinfo, pod/man generation, option-printer scripts) and FATE/doc generation steps.
- **Integration role**: Prevents noisy diffs and accidental commits of build products, keeping doc sources reproducible and clean for CI/release workflows.
- **Risks**: If build pipeline output names change, stale patterns may miss new generated files or over-ignore legitimate authored files with matching names.
- **Study notes**: Good reference for “what is generated vs source” in `doc/`; compare with build scripts/Makefiles when debugging doc build artifacts.

## `sources/multimedia/ffmpeg/doc/APIchanges`

- **Purpose**: Chronological public API/ABI change log across FFmpeg libraries (`lavu`, `lavc`, `lavf`, `lavfi`, `lsws`, `swr`, etc.), including additions, deprecations, and version bumps.
- **Important symbols/config**: Uses per-entry date, commit id (sometimes placeholder `xxxxxxxxxx`), library version (e.g., `lavf 62.18.100`), touched headers, and migration cues (“Deprecate … without replacement”, “use X instead”). Includes release-cut markers (e.g., “FFmpeg 8.0 was cut here”).
- **Dependencies**: Depends on disciplined maintenance by contributors and alignment with header-level deprecation macros, version headers, and release branches.
- **Integration role**: Primary migration ledger for downstream integrators/packagers, binding authors, and long-lived applications tracking compatibility across FFmpeg upgrades.
- **Risks**:  
  - Placeholder commit hashes and `xx` dates reduce traceability.  
  - Historical depth is very large; manual scanning can miss relevant breaking changes.  
  - Entries often describe intent (“scheduled for next major bump”), so consumers must still inspect current headers/macros to know active status.
- **Study notes**:  
  - For upgrade work, filter by target libs/headers and date/version window first.  
  - Separate “additions” from “deprecations/semantic changes” for risk triage.  
  - Treat this file as index, then validate in actual headers and release notes before coding migrations.

## `sources/multimedia/ffmpeg/doc/CVSS.txt`

- **Purpose**: Draft internal guidance for assigning consistent CVSS base scores to FFmpeg CVEs (explicitly says work in progress).
- **Important symbols/config**: CVSS base metric set (`AV`, `AC`, `PR`, `UI`, `S`, `C`, `I`, `A`), FFmpeg-specific scoring guidance, and quoted FIRST CVSS v3.1 guidance on `Attack Vector`.
- **Dependencies**: Depends on external CVSS standard interpretation (FIRST), FFmpeg security triage/release practice, and bug bounty payout policy.
- **Integration role**: Normalizes vulnerability severity assessment, reduces inconsistent scoring, and supports fairer bounty outcomes.
- **Risks**:  
  - Marked incomplete; only Base Score covered (no Temporal/Environmental).  
  - Project-specific assumptions (e.g., crash often `Availability: Low`, attacker control over filter params) can be misapplied to atypical deployment models.  
  - Lack of concrete worked examples may lead to analyst variance.
- **Study notes**:  
  - Treat as policy draft, not authoritative final standard.  
  - When scoring, validate deployment context (service vs one-shot processing) before applying default availability/UI assumptions.  
  - Cross-check final vectors against FIRST definitions to avoid local-policy drift.

