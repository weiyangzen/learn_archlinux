# Research: sources/graphics/mesa/docs/graphics-debugging/debugging-misrenderings-crashes.rst

Source group: `group-020597-8397dad59cc1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/docs/graphics-debugging/debugging-misrenderings-crashes.rst`

- **Purpose**
  - Canonical Mesa troubleshooting playbook for GPU hangs, faults, and misrenderings across Vulkan/OpenGL/D3D paths.
  - Organizes workflow from triage/repro to command-level/shader-level root-cause narrowing.

- **Important symbols / configuration**
  - Heavy use of env/debug flags and build knobs, including:
    - Build/sanitizers: `--buildtype=debugoptimized`, `-Db_sanitize=undefined`, `-Db_sanitize=thread`
    - Driver debug vars: `RADV_DEBUG`, `AMD_DEBUG`, `ANV_DEBUG`, `INTEL_DEBUG`, `NVK_DEBUG`, `TU_DEBUG`, `FD_MESA_DEBUG`, etc.
    - Repro tools/options: `ENABLE_VULKAN_RENDERDOC_CAPTURE=1`, `GFXRECON_CAPTURE_FILE_FLUSH=true`, `GFXRECON_CAPTURE_TRIGGER=...`
    - Shader bisect/override hooks: `nir_shader_bisect.py`, `ir3_shader_bisect.py`, `MESA_SHADER_READ_PATH`, `INTEL_SHADER_ASM_READ_PATH`, `IR3_SHADER_OVERRIDE_PATH`
  - References driver-specific crash tools (`TU_BREADCRUMBS`, raw submission dumping paths, devcoredump docs refs).

- **Dependencies**
  - External tools: RenderDoc, gfxreconstruct, apitrace, Vulkan Validation Layers, Amber, vkrunner, Piglit.
  - Kernel/runtime observability: `dmesg`, GPU devcoredump support, debugfs/sysfs driver nodes.
  - Mesa driver docs cross-refs (`:ref:` targets) and envvar docs.

- **Integration role**
  - Central “how-to-debug” documentation in Mesa graphics-debugging docs.
  - Bridges generic methodology with per-driver hooks and links to deeper driver pages.

- **Risks / caveats**
  - Debug env vars and scripts can drift as drivers evolve.
  - Some recommendations are driver/tool-version sensitive (capture portability, replay options, memory requirements).
  - Long doc with many branches; easy for readers to skip prerequisite reproducibility steps.

- **Study notes**
  - Best learning order: classify issue type → maximize reproducibility → capture/trace → isolate draw/dispatch → bisect (driver/shader/submission).
  - Key mental model: many “bad” outcomes are synchronization/undefined-behavior manifestations, not isolated feature bugs.

---

## FILE: `sources/graphics/mesa/docs/graphics-debugging/rdc-abstractionist-rendering.jpg`

- **Purpose**
  - Screenshot asset referenced in the RST as an example of ambiguous/“abstract” misrendered output.

- **Important symbols / configuration**
  - No textual symbols/config in the provided bytes; this is binary JPEG data.

- **Dependencies**
  - Referenced by `.. image:: rdc-abstractionist-rendering.jpg` in the RST.

- **Integration role**
  - Visual aid for the “I’m not sure this is the issue” debugging subsection.

- **Risks / caveats**
  - Cannot validate visual content from raw binary dump alone in this context.
  - Any semantic interpretation beyond filename/reference text would be speculative.

- **Study notes**
  - If deeper analysis is needed, open/render the image directly and compare with the neighboring RST narrative.

---

## FILE: `sources/graphics/mesa/docs/graphics-debugging/rdc-pixel-history.jpg`

- **Purpose**
  - Screenshot asset for RenderDoc pixel-history workflow.

- **Important symbols / configuration**
  - No reliable textual symbols extractable from the binary JPEG payload provided.

- **Dependencies**
  - Referenced by `.. image:: rdc-pixel-history.jpg` in the RST.

- **Integration role**
  - Supports the section describing faster draw-call narrowing via RenderDoc pixel history.

- **Risks / caveats**
  - Content integrity/meaning cannot be confirmed from byte dump only.
  - OCR-like strings inside compressed binary are not trustworthy documentation data.

- **Study notes**
  - Treat as UI illustration; authoritative logic remains in the RST prose.

---

## FILE: `sources/graphics/mesa/docs/graphics-debugging/rdc-resource-usage-history.jpg`

- **Purpose**
  - Screenshot asset for resource usage history/context-menu navigation in RenderDoc.

- **Important symbols / configuration**
  - No deterministic symbols/config available from the provided binary text dump.

- **Dependencies**
  - Referenced by `.. image:: rdc-resource-usage-history.jpg` in the RST.

- **Integration role**
  - Visual companion to the “trace backward from final image to culprit draw” method.

- **Risks / caveats**
  - Cannot verify screenshot semantics without decoding/opening image.
  - Should not derive technical behavior from compressed-byte artifacts.

- **Study notes**
  - Use this together with the step sequence in the RST (“Inputs” tab → usage history → iterate upstream).

