## CHUNK Notes — `sources/graphics/mesa/docs/relnotes/25.3.0.rst` (bytes 0–262144)

### Purpose
This is a Mesa 25.3.0 release-notes document (RST) intended for users, distro maintainers, and driver developers. It communicates release status, API coverage, checksums, new features, bug fixes, and a long per-author change log.

### Important symbols / configuration surfaced in this chunk
- Release identity and date: `Mesa 25.3.0 / 2025-11-14`.
- Stability guidance: explicitly marked as a development release; suggests waiting for `25.3.1` for stability.
- API baselines:
- OpenGL target: `4.6` (driver-dependent effective version; requires requested context version).
- Vulkan target: `1.4` (driver-dependent `apiVersion`).
- Integrity fields:
- `SHA256` and `SHA512` for `mesa-25.3.0.tar.xz`.
- Feature/extension identifiers used as release contract:
- Large set of `VK_*`, `GL_*`, and `cl_*` extensions across drivers (`radv`, `anv`, `nvk`, `panvk`, `pvr`, `zink`, `radeonsi`, etc.).
- Notable removal flag: “Removed VDPAU frontend”.
- Runtime/debug/config symbols appearing in change log:
- Examples include `INTEL_DEBUG`, `RADV_DEBUG`, `PANVK_DEBUG`, `MESA_LOG_LEVEL`, `MDA_*`, and various CI/build knobs.

### Dependencies
- Documentation format dependency: reStructuredText/Sphinx-style docs pipeline.
- Semantic dependency on Mesa subsystem taxonomy:
- Driver names (`radv/anv/nvk/panvk/pvr/...`), compiler layers (`nir`, `aco`, `brw`, `nak`), WSI, CI, and video stacks.
- Process dependency on release engineering metadata:
- checksums, feature tables, and curated issue summaries.

### Integration role
- Acts as the public-facing changelog for the 25.3.0 release branch.
- Bridges engineering changes to downstream consumers:
- Packagers verify tarball checksums.
- QA/repro teams map regressions/fixes.
- Users see feature availability by driver.
- Serves as a high-level index into deeper commit history by contributor and subsystem.

### Risks / quality concerns
- High manual-maintenance risk due to extremely long enumerations (features/bugs/changes).
- Potential inconsistency/duplication risk:
- Some features appear repeated or overlapping (e.g., extension mentions across multiple bullets).
- Typographical quality issues in bug list entries can reduce searchability and triage precision.
- Presence of “Confidential issue #…“ items indicates intentionally incomplete public context.
- Because this is chunk `1/2`, contributor/change sections are incomplete here; conclusions about total scope must wait for chunk 2.

### Study notes
- Read in four passes:
1. Release contract: versioning, stability statement, API claims, checksums.
2. Capability deltas: new features grouped by driver family.
3. Reliability deltas: bug-fix list for regression themes (GPU hangs, CTS failures, build breaks, video path issues).
4. Engineering direction: per-author changes indicate active focus areas (NIR/ACO optimization, Vulkan WSI/sync refactors, PanVK/PVR enablement, CI modernization).
- For research linkage, treat each bullet as an index key and map to subsystem paths/merge requests in later steps.  
- Keep in mind this file is documentation, not executable logic; authoritative behavior still lives in corresponding source/driver commits.
