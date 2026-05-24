# Research: sources/graphics/mesa/.gitlab/issue_templates/Bug Report - AMD Radeon Vulkan.md

Source group: `group-020569-a2c7798dc098`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/.gitlab/issue_templates/Bug Report - AMD Radeon Vulkan.md`

**Purpose**
- Specialized GitLab issue template for AMD Radeon Vulkan (RADV) bugs in Mesa.
- Forces reporters to provide reproducible, driver-relevant diagnostics for hangs, freezes, rendering faults, and crashes.

**Important symbols / configuration**
- Required diagnostic commands: `inxi -GSC -xx`, `dmesg`, `uname -a`, `glxinfo -B`, GPU probes via `lspci`/`lshw`.
- AMD/RADV-specific debug surface:
  - Hang dump location: `$HOME/radv_dumps_*/`
  - Env vars called out: `ACO_DEBUG`, `RADV_DEBUG`, `RADV_PERFTEST`, `RADV_EXPERIMENTAL`
  - Backend toggle prompt: `RADV_DEBUG=llvm`
- Capture tools explicitly referenced: GFXReconstruct (preferred), RenderDoc, apitrace.
- Compatibility context fields: DXVK, Wine/Proton, X server version.

**Dependencies**
- GitLab markdown features (code fences, snippets, attachments).
- External tooling availability on reporter systems (`inxi`, `glxinfo`, etc.).
- Mesa docs and external capture/debug tool documentation links.

**Integration role**
- Lives under `.gitlab/issue_templates`, so it integrates with GitLab “new issue” template selection.
- Acts as triage normalization: guides users to include consistent repro steps, system metadata, and artifacts before maintainers engage.

**Risks / gaps**
- High reporter burden may reduce completion quality/submit rate.
- Command set assumes Linux tooling is installed; may exclude less technical reporters.
- “Remove non-applicable parts” can lead to under-reporting if users delete needed context.
- External paste/snippet links risk expiration or access loss.

**Study notes**
- Compared to generic template, this one is explicitly workflow-oriented for RADV debugging and regression isolation.
- Strong emphasis on reproducibility from a fresh game save and on attaching actionable artifacts instead of prose-only reports.

---

## FILE: `sources/graphics/mesa/.gitlab/issue_templates/Bug Report.md`

**Purpose**
- General Mesa bug report template for broad graphics issues across drivers/stacks.
- Standardizes minimal system context + symptom description + logs.

**Important symbols / configuration**
- Core system fields: OS, GPU, kernel, Mesa version, X server, desktop manager/compositor.
- Optional compatibility stack fields: DXVK, Wine/Proton.
- Evidence checklist: `dmesg`, backtrace, GPU hang details, screenshots/video.

**Dependencies**
- GitLab issue template mechanism and markdown formatting.
- Same baseline Linux diagnostic commands as helper hints (`uname`, `glxinfo`, etc.).

**Integration role**
- Default/general intake form in `.gitlab/issue_templates`.
- Provides a lower-specificity fallback when issue is not AMD Vulkan-focused.

**Risks / gaps**
- Less prescriptive than AMD Vulkan template, so reports may be less reproducible.
- No explicit capture-tool guidance here; can reduce depth for complex rendering bugs.
- “Desktop manager and compositor” is free-form and may produce inconsistent triage data.

**Study notes**
- Structurally similar to AMD template but shorter and more generic.
- Good for broad intake; maintainers likely need follow-up questions more often than with the specialized RADV template.

