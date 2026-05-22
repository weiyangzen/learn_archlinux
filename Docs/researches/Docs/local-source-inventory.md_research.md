# Research: Docs/local-source-inventory.md

## Purpose
- Captures local clone coverage status for the `learn_archlinux` workspace and identifies remaining source gaps.
- Provides the quantitative baseline (file/line/submodule counts) for progress tracking.

## Important Symbols And Config
- Snapshot date: `2026-05-22`.
- Key metrics:
  - `Submodules cloned: 162`
  - `Tracked files: 293,018`
  - `Tracked text files: 274,265`
  - `Text lines: 95,333,096`
  - `Code-like files: 176,818`
  - `Code-like lines: 62,058,220`
  - `Detected binary/fixture files skipped: 17,400`
- Coverage taxonomy by category counts (`sources/arch-packaging`, `base-system`, `desktop`, etc.).
- Largest tree ranking by code-like lines (Wine, Mesa, QtBase, GStreamer, QEMU, etc.).
- Explicit unresolved areas:
  - Case-sensitive clone requirement: `linux`, `iptables`, `upower`.
  - Blob/proprietary integration-only scope (firmware/microcode/NVIDIA/Steam/LVFS capsules).
  - Long backlog of still-worth-adding source projects.

## Dependencies
- Normatively depends on `Docs/binary-proprietary-policy.md` for exclusion semantics.
- Operationally depends on:
  - `.gitmodules` state and current submodule checkout,
  - inventory automation (`scripts/source_inventory.py`),
  - external case-sensitive clone helper (`scripts/clone-case-sensitive-sources.sh`).

## Integration Role
- Functions as the active health dashboard for source coverage breadth.
- Bridges strategic docs (`target-repositories`, `source-gap-backlog`) with measurable local state.
- Informs prioritization decisions by showing both breadth and heavy hotspots.

## Risks
- Counts can become stale quickly as submodules advance; document has no embedded freshness checks.
- “Code-like line” aggregates may bias planning toward size instead of system criticality.
- Case-sensitive constraints on macOS can produce blind spots if external clone workflow is not consistently used.

## Study Notes
- Strong local posture is already established across base system, desktop, graphics, multimedia, gaming, and container stacks.
- The gap list is intentionally explicit; it should be treated as a managed queue, not an omission.
- Remote status note explains HTTPS remote choice due account access mismatch (`catalystfrank` via SSH vs private repo ownership).
