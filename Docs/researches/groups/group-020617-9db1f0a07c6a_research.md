## `sources/graphics/mesa/docs/relnotes/21.2.0.rst`

**Purpose**
- Canonical release-notes document for Mesa **21.2.0** (dated **2021-08-04**), positioned as a **development** release (not stability-focused).
- Records user-facing API level claims, feature additions, bug fixes, and a very large contributor/commit changelog snapshot.

**Important symbols / configuration content**
- API baseline statements:
  - OpenGL **4.6** support caveated by driver/context type.
  - Vulkan **1.2** support caveated by per-driver `VkPhysicalDeviceProperties.apiVersion`.
- Integrity artifact: SHA256 for `mesa-21.2.0.tar.xz`.
- “New features” section includes cross-driver capability toggles (notably Zink/RADV/ANV/lavapipe/Panfrost/Asahi/Turnip), plus build-policy note: 32-bit x86 defaults to SSE2 over x87.
- Bug-fix section is issue-title based (no IDs), includes duplicates and broad subsystem spread.
- “Changes” section maps contributors to commit summaries; this is effectively a compressed change ledger for the release branch.

**Dependencies**
- Depends on reStructuredText docs toolchain (Mesa docs publication path).
- Semantically depends on Mesa subsystem naming conventions (e.g., `radv`, `zink`, `anv`, `panfrost`) and Vulkan/OpenGL extension nomenclature.

**Integration role**
- Acts as a release contract for downstream packagers/users: what changed, what’s fixed, and what API/features are expected.
- Serves as a cross-reference index for maintainers triaging regressions between 21.1.x and early 21.2.x.

**Risks / caveats**
- High volume and mixed granularity increase risk of ambiguity and missed traceability (many bug entries lack issue IDs).
- Duplicate entries and placeholder-like items (`- None`) can confuse automation/parsing and human readers.
- Feature claims are driver-conditional; users may misread them as universal Mesa-wide guarantees.

**Study notes**
- For subsystem research, mine this file as a “change hotspot map” (which drivers moved most in 21.2.0).
- Treat API/version claims as policy text; verify actual enablement paths in driver code/docs when needed.
- Use contributor sections to identify architectural themes (e.g., major Asahi bring-up, heavy Zink/RADV/Panfrost churn).

---

## `sources/graphics/mesa/docs/relnotes/21.2.2.rst`

**Purpose**
- Bugfix release notes for Mesa **21.2.2** (dated **2021-09-21**), explicitly scoped as fixes since 21.2.1.
- Documents stabilization deltas rather than new feature rollout.

**Important symbols / configuration content**
- API baseline text repeats OpenGL 4.6 / Vulkan 1.2 with per-driver caveats.
- Integrity artifact: SHA256 for `mesa-21.2.2.tar.xz`.
- `New features: None` indicates maintenance-only release intent.
- Bug list highlights regressions/crashes across RADV, Panfrost, llvmpipe, Turnip, i915, OSMesa, GLSL/NIR, and build/toolchain issues.
- “Changes” section is concise contributor-to-commit mapping; many entries are targeted regression fixes.

**Dependencies**
- Same `.rst` documentation pipeline dependency as other relnotes.
- Depends on stable naming of drivers/components and extension terminology for reader interpretation.

**Integration role**
- Provides downstream consumers a quick regression-fix ledger for deciding patch-level upgrade from 21.2.1 to 21.2.2.
- Useful as a branch health signal: mostly correctness/leak/crash/build fixes, minimal feature surface change.

**Risks / caveats**
- Bug descriptions are mostly prose-only without explicit issue links; forensic traceability may require git archaeology.
- Repeated API-version boilerplate can be mistaken for changed capability rather than unchanged baseline.
- Absence of “new features” does not mean zero behavior change; some fixes alter rendering/codegen paths materially.

**Study notes**
- Good file for identifying “stabilization pressure points” after 21.2.0 (especially RADV, Panfrost, llvmpipe, ACO/NIR/GLSL).
- Cross-check listed regressions against corresponding commits to learn recurring failure patterns (state invalidation, DCC handling, scope/lifetime bugs, RA/codegen corner cases).
- Compare with 21.2.0 notes to see which newly introduced areas required rapid follow-up fixes.
