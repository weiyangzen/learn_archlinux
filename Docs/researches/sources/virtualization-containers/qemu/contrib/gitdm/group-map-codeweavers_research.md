# Research: sources/virtualization-containers/qemu/contrib/gitdm/group-map-codeweavers

Source group: `group-036141-5afc1a96f500`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/contrib/gitdm/aliases`
- **Purpose:** Canonicalize odd/legacy author identities for `gitdm` stats, especially malformed CVS/SVN-era addresses and rewritten mailing-list `From:` fields.
- **Important symbols/config:** `alias_from alias_to` pairs; comments explicitly warn about interaction with `.mailmap` and `git log --use-mailmap`.
- **Dependencies:** Consumed by `gitdm` identity parsing; conceptually overlaps with Git’s `.mailmap`.
- **Integration role:** Pre-normalization layer before contributor/company aggregation so one person is not split across multiple broken identities.
- **Risks:** Drift from `.mailmap`; over-merging can hide personal vs employer contributions; quoted display-name aliases are fragile format-wise.
- **Study notes:** The `c046a42c-...` pseudo-domain entries and “broken DCO tags” are historical data-cleanup rules, not active domains.

## `sources/virtualization-containers/qemu/contrib/gitdm/domain-map`
- **Purpose:** Map email domains to human-readable organization names for reporting.
- **Important symbols/config:** `domain Company Name` rows (e.g., multiple Amazon/SUSE domains mapped to one org label).
- **Dependencies:** Uses normalized author emails (after aliasing/mailmap effects); feeds org-level summaries.
- **Integration role:** Organization attribution layer for employer contribution metrics.
- **Risks:** Domain ownership changes, subsidiaries/rebrands, and personal-domain contributors can misattribute stats.
- **Study notes:** Includes both corporate domains and some special-case org domains (`rev.ng`, `vrull.eu`, etc.), so matching likely relies on suffix/equality rules in `gitdm`.

## `sources/virtualization-containers/qemu/contrib/gitdm/filetypes.txt`
- **Purpose:** Classify changed files into categories (`build`, `code`, `tests`, etc.) for per-area activity stats.
- **Important symbols/config:**  
  - `order build,interface,tests,code,documentation,devel-doc,blobs` controls precedence/report ordering.  
  - `filetype <type> <regex>` rules define matching.
- **Dependencies:** Regex matching against file paths from git history (`--numstat` workflows).
- **Integration role:** Converts raw file-change logs into semantic buckets for higher-level analysis.
- **Risks:** Rule overlap (`.txt` appears in both `devel-doc` and `documentation`) makes ordering critical; missing modern extensions skews classification.
- **Study notes:** QEMU says this is cut-down from upstream sample config; precedence is intentional (e.g., `Makefile` should count as `build`, not generic code/doc).

## `sources/virtualization-containers/qemu/contrib/gitdm/group-map-academics`
- **Purpose:** Force selected academic emails/domains into an “academics” grouping.
- **Important symbols/config:** Mix of domains (`ispras.ru`, `u-tokyo.ac.jp`) and explicit addresses (`cota@braap.org`).
- **Dependencies:** Runs alongside domain-map/group-map logic after identity normalization.
- **Integration role:** Cross-cuts normal employer mapping to highlight research-institution contribution.
- **Risks:** Broad entries like `edu`/`edu.cn` can overcapture; academics with corporate addresses are missed unless explicitly listed.
- **Study notes:** Designed for summary readability, not strict institutional HR truth.

## `sources/virtualization-containers/qemu/contrib/gitdm/group-map-alibaba`
- **Purpose:** Reassign specific non-`alibaba.com` identities to Alibaba group.
- **Important symbols/config:** Explicit contributor emails from `c-sky.com`.
- **Dependencies:** Used by group-map matcher.
- **Integration role:** Handles subsidiary/rebranding edge cases not captured by plain domain-map.
- **Risks:** Manual list may lag personnel/address changes.
- **Study notes:** Comment documents corporate relationship rationale (T-Head/Alibaba ownership).

## `sources/virtualization-containers/qemu/contrib/gitdm/group-map-amd`
- **Purpose:** Bridge post-acquisition identity split (Xilinx contributors under AMD umbrella).
- **Important symbols/config:** Explicit `@xilinx.com` addresses.
- **Dependencies:** Group-map override path.
- **Integration role:** Keeps longitudinal AMD stats coherent across acquisition transition.
- **Risks:** Partial coverage during gradual email migration; can undercount if new aliases are not added.
- **Study notes:** Good example of temporal business events needing manual maintenance.

## `sources/virtualization-containers/qemu/contrib/gitdm/group-map-cadence`
- **Purpose:** Map a personal email to Cadence contributor group.
- **Important symbols/config:** Single explicit address entry.
- **Dependencies:** Group-map matching.
- **Integration role:** Corrects attribution when contributor uses non-corporate mailbox.
- **Risks:** Extremely narrow, person-specific; stale if contributor changes address.
- **Study notes:** Pattern repeated across many small group-map files.

## `sources/virtualization-containers/qemu/contrib/gitdm/group-map-codeweavers`
- **Purpose:** Map personal address to CodeWeavers group.
- **Important symbols/config:** One email entry.
- **Dependencies:** Group-map matching.
- **Integration role:** Manual correction for employer attribution.
- **Risks:** Single-point maintenance.
- **Study notes:** No comments/metadata beyond mapping, so provenance is implicit.

## `sources/virtualization-containers/qemu/contrib/gitdm/group-map-facebook`
- **Purpose:** Attribute known personal-email submissions to Facebook.
- **Important symbols/config:** One explicit mapping (`peter@pjd.dev`), with comment about occasional personal-email use.
- **Dependencies:** Group-map layer.
- **Integration role:** Prevents fragmentation between corp and personal identities.
- **Risks:** Limited coverage if more employees use personal addresses.
- **Study notes:** Reflects policy choice: employer grouping over strict email-domain identity.

## `sources/virtualization-containers/qemu/contrib/gitdm/group-map-huawei`
- **Purpose:** Attribute alternate-domain submissions to Huawei.
- **Important symbols/config:** `mchehab+huawei@kernel.org`.
- **Dependencies:** Group-map matching.
- **Integration role:** Captures mailing/workflow-specific addresses outside `huawei.com`.
- **Risks:** Address-tag conventions (`+huawei`) are ad hoc and may change.
- **Study notes:** Demonstrates why domain-map alone is insufficient.

## `sources/virtualization-containers/qemu/contrib/gitdm/group-map-ibm`
- **Purpose:** Collect IBM-related contributors using non-`ibm.com` addresses.
- **Important symbols/config:** Multiple explicit personal/community addresses.
- **Dependencies:** Group-map matching.
- **Integration role:** Large override set to keep IBM attribution stable despite varied mail origins.
- **Risks:** High manual curation burden; potential false positives if addresses later belong to unrelated activity.
- **Study notes:** One of the denser group maps; likely high-impact on org rankings.

## `sources/virtualization-containers/qemu/contrib/gitdm/group-map-individuals`
- **Purpose:** Group prolific personal/non-company contributors into a dedicated “individuals” bucket.
- **Important symbols/config:** Long explicit email list.
- **Dependencies:** Identity normalization first; then explicit grouping.
- **Integration role:** Avoids scattering unaffiliated contributors across “unknown/misc” and improves summary readability.
- **Risks:** Personal/corporate boundary can be ambiguous; list maintenance and duplicate identities are ongoing concerns.
- **Study notes:** Strategic categorization choice, not a technical necessity.

## `sources/virtualization-containers/qemu/contrib/gitdm/group-map-interns`
- **Purpose:** Aggregate outreach/intern contributors (e.g., GSoC cohorts).
- **Important symbols/config:** Explicit emails with program/year comments.
- **Dependencies:** Group-map matching.
- **Integration role:** Enables program-level visibility in contribution summaries.
- **Risks:** Time-bounded status (internship) may not remain valid for later contributions.
- **Study notes:** Comments provide useful historical context missing from most maps.

## `sources/virtualization-containers/qemu/contrib/gitdm/group-map-janustech`
- **Purpose:** Map non-corporate submission address to Janus Technologies.
- **Important symbols/config:** Single email entry.
- **Dependencies:** Group-map system.
- **Integration role:** Employer attribution correction.
- **Risks:** Narrow, person-dependent mapping.
- **Study notes:** Same pattern as cadence/codeweavers/netflix singletons.

## `sources/virtualization-containers/qemu/contrib/gitdm/group-map-microsoft`
- **Purpose:** Capture Microsoft-related contributions from alternate domains.
- **Important symbols/config:** Domain-level override `linux.microsoft.com` plus explicit `wei.liu@kernel.org`.
- **Dependencies:** Group-map matching (domain and/or address pattern depending on parser behavior).
- **Integration role:** Extends Microsoft attribution beyond `microsoft.com`.
- **Risks:** If parser expects only exact emails, raw domain entry semantics must be verified.
- **Study notes:** Mixed granularity entry suggests implementation may support suffix/domain tokens.

## `sources/virtualization-containers/qemu/contrib/gitdm/group-map-netflix`
- **Purpose:** Map personal email to Netflix group.
- **Important symbols/config:** `imp@bsdimp.com`.
- **Dependencies:** Group-map matching.
- **Integration role:** Manual attribution override.
- **Risks:** Single mapping can become stale quickly.
- **Study notes:** Minimal file, but potentially high visibility if contributor is active.

## `sources/virtualization-containers/qemu/contrib/gitdm/group-map-redhat`
- **Purpose:** Assign known non-`redhat.com` addresses to Red Hat.
- **Important symbols/config:** Explicit address list including community/fedora/personal domains.
- **Dependencies:** Group-map matching.
- **Integration role:** Stabilizes Red Hat contribution totals across mixed mailbox usage.
- **Risks:** Personal addresses can include non-work contributions; potential over-attribution.
- **Study notes:** Includes `@fedoraproject.org`, showing ecosystem-affiliate handling.

## `sources/virtualization-containers/qemu/contrib/gitdm/group-map-robots`
- **Purpose:** Group automated bot submissions/reports separately from humans.
- **Important symbols/config:** Explicit robot sender (`euler.robot@huawei.com`).
- **Dependencies:** Group-map logic.
- **Integration role:** Protects contributor stats from automation noise.
- **Risks:** Undercoverage if additional bots are not listed; bots using human-like addresses may slip through.
- **Study notes:** Important for data hygiene even with tiny rule sets.

## `sources/virtualization-containers/qemu/contrib/gitdm/group-map-wavecomp`
- **Purpose:** Consolidate contributor identities across MIPS/Imagination/Wave Computing ownership transitions.
- **Important symbols/config:** Large set of explicit emails over multiple historical domains (`imgtec.com`, `mips.com`, `wavecomp.com`, etc.).
- **Dependencies:** Group-map matching with alias-normalized identities.
- **Integration role:** Maintains continuity of org attribution across mergers/acquisitions and domain churn.
- **Risks:** Highest drift risk due to long historical tail and many individual exceptions.
- **Study notes:** Comments encode timeline context (ownership periods), which is essential to interpreting why this file is large.

