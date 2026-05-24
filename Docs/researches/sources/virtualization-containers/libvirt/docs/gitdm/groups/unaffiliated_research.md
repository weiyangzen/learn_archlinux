# Research: sources/virtualization-containers/libvirt/docs/gitdm/groups/unaffiliated

Source group: `group-029545-93ef344775c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/docs/gitdm/groups/education`

- **Purpose**: Defines domains treated as **education/research-affiliated** identities for gitdm-style contributor grouping.
- **Important symbols/configuration**:
  - Plain one-entry-per-line domain list (e.g., `ucla.edu`, `inria.fr`, `wide.ad.jp`).
  - No explicit wildcards or regex shown; format appears to be simple tokens.
- **Dependencies**:
  - Consumed by the gitdm grouping pipeline in libvirt docs tooling.
  - Relies on commit author email domain extraction elsewhere.
- **Integration role**:
  - Feeds attribution buckets in contributor/employer statistics and historical reports.
  - Works alongside sibling group files (`opensource`, `unaffiliated`, likely others).
- **Risks**:
  - Domain ownership/usage can drift over time.
  - Academic institutions may host non-academic contractors; affiliation can be over-attributed.
  - Subdomain and alias handling behavior is not documented in this file.
- **Study notes**:
  - Verify parser matching rules (exact domain vs suffix match).
  - Cross-check whether newer university/research domains need additions.

---

### `sources/virtualization-containers/libvirt/docs/gitdm/groups/opensource`

- **Purpose**: Lists domains mapped to **open-source community/organization** affiliation.
- **Important symbols/configuration**:
  - Flat domain list: major OSS orgs/projects (`debian.org`, `kernel.org`, `gnu.org`, `samba.org`, etc.).
  - Minimal, declarative file with no inline overrides.
- **Dependencies**:
  - Same gitdm classification flow as other group files.
  - Depends on accurate email-domain normalization upstream.
- **Integration role**:
  - Separates OSS-organization-backed work from corporate/academic/unaffiliated categories in reports.
- **Risks**:
  - Some domains can be used by volunteers not formally representing the org.
  - Org/domain changes (mergers, redirects, discontinued domains) can stale mappings.
  - Potential overlap/precedence conflicts with other group files if same domain appears elsewhere.
- **Study notes**:
  - Confirm conflict resolution order across group files.
  - Audit inactive domains and project renames periodically.

---

### `sources/virtualization-containers/libvirt/docs/gitdm/groups/unaffiliated`

- **Purpose**: Captures identities treated as **not employer/org-attributed**, including personal mail providers and specific one-off addresses.
- **Important symbols/configuration**:
  - Heavy comment documentation explains rationale.
  - Three data shapes:
    - `example.com` as a known mistake bucket.
    - Personal-provider domains (`gmail.com`, `outlook.com`, `protonmail.com`, etc.).
    - Explicit email entries for non-signup/private domains.
  - Notable special token: `=@eater.me` (parser-specific semantics not explained here; likely a matching override).
- **Dependencies**:
  - Parsed by gitdm group matcher with support for comments and mixed domain/email entries.
  - Depends on exact email string matching for explicit-address lines.
- **Integration role**:
  - Prevents false employer attribution when contributors use personal addresses.
  - Acts as a catch-all for ambiguous domains/addresses.
- **Risks**:
  - High maintenance burden for explicit-address list.
  - Privacy/sensitivity considerations: hardcoded individual emails in-repo.
  - Possible malformed/edge entries (e.g., `soulxu@soulxu-thinkpad-t410.(none)`) may indicate noisy source data.
  - Unknown precedence behavior between explicit address rules and domain rules.
- **Study notes**:
  - Confirm grammar for prefixes like `=`.
  - Validate whether explicit entries still appear in recent commit metadata.
  - Consider documenting precedence and normalization rules near these files.

