# Research: sources/base-system/systemd/mkosi/mkosi.images/build/mkosi.conf.d/debian-ubuntu/mkosi.conf.d/bpftool.conf

Source group: `group-008511-11a5aa5ebffe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/mkosi/mkosi.images/build/mkosi.conf.d/debian-ubuntu/mkosi.conf.d/bpftool.conf`

### Purpose
Adds `bpftool` to Ubuntu mkosi image builds, but only for releases where it is packaged separately (comment notes this was “untangled in resolute”).

### Important Symbols / Configuration
- `[TriggerMatch]`
  - `Distribution=ubuntu`: rule applies only to Ubuntu builds.
  - `Release=!jammy`
  - `Release=!noble`
  - The two negated release lines exclude Jammy and Noble from this config.
- `[Content]`
  - `Packages=bpftool`: requests installation of the `bpftool` package when trigger conditions match.

### Dependencies
- Depends on mkosi config layering and `TriggerMatch` semantics.
- Depends on Ubuntu archive package availability for `bpftool` in matching releases.
- Implicitly tied to packaging split/history referenced by the comment.

### Integration Role
This is a release-gated package override in the Debian/Ubuntu mkosi config tree, ensuring `bpftool` is explicitly included only on Ubuntu releases newer/different than Jammy and Noble according to current policy.

### Risks
- If release naming or support policy changes, negation-based matching may unintentionally include/exclude future releases.
- If `bpftool` packaging changes again (merged/split/renamed), this config may become stale and cause build failures or redundant installs.
- The comment’s “resolute” reference may become ambiguous without broader release-mapping context.

### Study Notes
- Verify exact mkosi matching behavior for multiple `Release=!...` entries (logical AND of exclusions is assumed by structure).
- Cross-check sibling per-release package fragments to understand why Jammy/Noble are excluded.
- Confirm whether “resolute” corresponds to a specific Ubuntu series in this repository’s terminology.

