# Research: Docs/source-gap-backlog.md

## Purpose
- Maintains the structured backlog of repositories/components not yet cloned locally for Arch/Linux system study.
- Separates cloneable source gaps from binary/proprietary integration-only items.

## Important Symbols And Config
- Snapshot date: `2026-05-22`.
- Top-level scope constraint: OS/system study only; browsers and compiler toolchains excluded.
- Major queue partitions:
  - `Case-Sensitive External Clone Queue` (`linux`, `iptables`, `upower`).
  - `Binary/Blob Integration Queue` (firmware, microcode, NVIDIA userspace, Steam/commercial launchers, LVFS capsules).
  - Domain backlogs: Arch release tooling, secure boot chain, base userland, security, storage, network, graphics/media acceleration, desktop/input/fonts, printing/devices, virtualization/container/gaming adjuncts.
- Explicit unresolved entries marked `source lookup needed` (for example `namcap`, reproducible tooling).

## Dependencies
- Uses policy boundaries from `Docs/binary-proprietary-policy.md`.
- Feeds and cross-references target mapping expectations from `Docs/target-repositories.md`.
- Depends on external clone script `scripts/clone-case-sensitive-sources.sh` for case-sensitive cohort.

## Integration Role
- Acts as the intake and prioritization ledger for future submodule additions.
- Complements `local-source-inventory` by describing what is missing with candidate upstream URLs.
- Helps prevent scope creep by recording out-of-scope blob/proprietary content as documentation targets only.

## Risks
- URL provenance and ownership can drift; backlog does not encode validation timestamps per entry.
- Missing-source placeholders can stall automation if not resolved.
- Flat backlog size is large; without prioritization metadata, sequencing depends on manual judgment.

## Study Notes
- The file is dense but intentionally exhaustive across system domains.
- Useful as seed input for scripted submodule planning once priority labels are added.
- Binary/proprietary queue aligns with policy and prevents accidental blob vendoring pressure.
