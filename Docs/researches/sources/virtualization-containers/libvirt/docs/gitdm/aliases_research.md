# Research: sources/virtualization-containers/libvirt/docs/gitdm/aliases

Source group: `group-029543-2b7d8910c520`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/docs/gitdm/aliases`

### Purpose
This file defines email alias normalization rules for `gitdm` analysis in the libvirt repo. It maps malformed, alternate, or historical contributor email strings to canonical addresses so contribution stats are aggregated correctly.

### Important Symbols / Configuration
- Format is line-based alias mapping:
  - `<observed-identity> <canonical-email>`
- Includes two categories:
  1. “Silly mistakes” (typos, malformed domains, localdomain addresses, missing `.com`)
  2. Canonicalization already present in `.mailmap`, duplicated here because `gitdm` does not read `.mailmap`
- Notable special-case policy:
  - `jfehlig@linux-ypgk.site -> jfehlig@novell.com` intentionally differs from `.mailmap` for time-appropriate employer attribution in `gitdm`.

### Dependencies
- Directly depends on `gitdm` alias parsing behavior and expected input format.
- Indirectly coupled to `.mailmap` maintenance, but not machine-integrated with it (manual duplication required).

### Integration Role
- Used in contributor/accounting reports (e.g., employer or individual contribution summaries).
- Acts as a corrective layer before `gitdm` aggregates commits by identity.
- Helps keep historical and organizational reporting coherent despite inconsistent commit metadata.

### Risks
- Drift risk vs `.mailmap` because of manual duplication.
- Human-error risk when adding aliases (wrong canonical target can distort stats).
- Historical-attribution policy choices (like Novell mapping) may conflict with other tooling outputs and require explicit reviewer awareness.

### Study Notes
- Treat this file as reporting metadata, not source/runtime behavior.
- When updating identities, compare with `.mailmap` and document intentional deviations.
- For research on contribution metrics, this file is a key explanation source for why `gitdm` totals may differ from raw git identity counts.

