# Research: sources/multimedia/sof/submanifests/README.txt

Source group: `group-026091-3c344da31f8e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/submanifests/README.txt`

**Purpose**
- Documents how the `submanifests/` directory is used by `west` manifest processing in this repository.
- Acts as an operational guardrail: explains why this directory (and this README) must remain present even when no extra manifest files exist.

**Important symbols / configuration**
- `submanifests/` directory behavior: all files in it are auto-included into main `west.yml`, sorted by filename.
- External reference for behavior: Zephyr west manifest docs, “downstream with directory of manifest files”.
- Operational constraint: keep this README if directory is otherwise empty.
- Known bug reference: `zephyrproject-rtos/west#594` requiring directory existence for `west update` to work.

**Dependencies**
- Tooling dependency on `west` (Zephyr meta-tool) and its manifest include mechanism.
- Implicit dependency on filename ordering semantics for deterministic include order.

**Integration role**
- Supports repository-wide source composition by allowing split/additional manifest files without editing the main manifest directly.
- Prevents CI/dev workflow breakage by preserving required directory structure for `west update`.

**Risks**
- Deleting `submanifests/` (or potentially emptying/removing sentinel file) can break `west update` due to upstream bug.
- Adding multiple submanifest files without careful naming can cause unintended include-order effects.

**Study notes**
- Treat this as policy documentation plus a sentinel file.
- If debugging manifest resolution, verify:
  1. `submanifests/` exists,
  2. expected files are present,
  3. filenames enforce intended processing order.
- Upstream bug status should be rechecked before changing this safeguard.

