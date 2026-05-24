# Research: sources/graphics/wayland-protocols/staging/color-management/color-management-v1.xml

Source group: `group-022191-c62b4ff1e400`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/staging/color-management/README`

**Purpose**
- Minimal entrypoint for the staging protocol area; identifies this as the Wayland color-management + HDR protocol track.
- Records current maintainers and preserves historical credit to earlier protocol design work.

**Important symbols/configuration**
- No protocol symbols or config knobs here.
- Maintainer metadata: Sebastian Wick, Pekka Paalanen.
- Historical reference link to early 2014 wayland-devel proposal.

**Dependencies**
- Human/process dependency on wayland-protocols governance and maintainership continuity.
- Points to external mailing-list archive for design lineage.

**Integration role**
- Repository metadata anchor for ownership and provenance.
- Useful when tracing protocol intent and review authority, but not consumed by codegen/runtime.

**Risks**
- Very sparse; implementers cannot rely on this file for behavior.
- Historical context is partial (“not mentioned in first commit”), so deep rationale requires external docs/history.

**Study notes**
- Treat this as provenance, not spec.
- Use alongside `color-management-v1.xml` and `appendix.md` for actual technical semantics.

---

## FILE: `sources/graphics/wayland-protocols/staging/color-management/appendix.md`

**Purpose**
- Normative mathematical appendix for transfer functions referenced by the protocol enum `wp_color_manager_v1.transfer_function`.
- Defines electrical-to-optical mapping and luminance interpretation terms for SDR/HDR descriptions.

**Important symbols/configuration**
- Core variables: `E` (electrical normalized), `O` (intermediate optical normalized), `L` (luminance cd/m²), `L_W` (peak white), `L_B` (black).
- Enumerated formula coverage: `bt1886`, `compound_power_2_4`, `gamma22`, `gamma28`, `ext_linear`, `st2084_pq` (+ inverse PQ form).
- Explicit PQ constants (`m1`, `m2`, `c1`, `c2`, `c3`) and absolute 10,000 cd/m² mapping.

**Dependencies**
- External normative references: ITU-R BT.1886/BT.2100/BT.814 and Khronos Data Format Spec.
- Relies on color-and-hdr glossary definitions for terminology precision.

**Integration role**
- Mathematical authority backing XML enum semantics; implementers should map enum choice to these exact equations.
- Bridges protocol-level names to color pipeline implementation details (EOTF/OETF behavior and luminance anchoring).

**Risks**
- Range/domain constraints vary by function (some unit range only, `ext_linear` all reals); misuse can create undefined or inconsistent behavior.
- PQ and reference-luminance interpretation are easy to misapply if implementers ignore absolute-vs-relative assumptions.
- Potential mismatch if compositor/client implementations use approximations not aligned with this appendix.

**Study notes**
- Cross-read with XML transfer-function enum docs for defaults and implied luminance behavior.
- Pay attention to limited-range note under BT.1886 (`E < 0` and `E > 1` can occur).

---

## FILE: `sources/graphics/wayland-protocols/staging/color-management/color-management-v1.xml`

**Purpose**
- Full Wayland staging protocol spec (`color_management_v1`) for exchanging/setting color encoding, HDR metadata, and viewing-environment-relevant parameters between clients and compositor.
- Defines object model for output descriptions, surface tagging, preferred feedback, and image-description creation (ICC or parametric).

**Important symbols/configuration**
- Global singleton: `wp_color_manager_v1` (version 3).
- Key enums:
  - `render_intent` (perceptual required; others optional, with versioned addition `absolute_no_adaptation`).
  - `feature` capability advertisement gate (ICC/parametric creators, custom primaries/TF/luminance, mastering volume, Windows presets).
  - `primaries` named color spaces and `transfer_function` named TFs, including deprecated entries and `since` markers.
- Core interfaces:
  - `wp_color_management_output_v1`: observe output description changes and fetch immutable snapshots.
  - `wp_color_management_surface_v1`: set/unset surface image description + render intent (double-buffered via `wl_surface.commit`).
  - `wp_color_management_surface_feedback_v1`: compositor preference hinting (`preferred_changed2` with 64-bit identity).
  - Creator interfaces:
    - `wp_image_description_creator_icc_v1`: ICC v2/v4 profile ingestion via FD (size/offset/readability constraints).
    - `wp_image_description_creator_params_v1`: parametric construction with required TF + primaries and optional luminance/metadata.
  - `wp_image_description_v1`: async state machine (`ready/ready2` vs `failed`) and optional `get_information`.
  - `wp_image_description_info_v1`: one-shot event stream of concrete description data, auto-destroy on `done`.
  - `wp_image_description_reference_v1` (frozen v1): cross-protocol reference holder.
- Versioning/deprecation patterns:
  - v2 introduces 64-bit identities (`ready2`, `preferred_changed2`) and deprecates 32-bit variants.
  - v3 adds `create_windows_bt2100`.

**Dependencies**
- Depends on core Wayland objects/protocol flow: `wl_output`, `wl_surface`, `wl_output.done`, `wl_surface.commit`, protocol errors/events lifecycle.
- Normative math dependency on `appendix.md`.
- Conceptual dependency on color-representation extension for cases like YUV.
- External standards embedded throughout: ICC.1:2022, ITU-R/SMPTE/ARIB/CTA references.

**Integration role**
- Acts as compositor-client color contract:
  - Output side: communicate target display encoding.
  - Surface side: allow explicit source encoding declaration and intent.
  - Feedback side: offer compositor-optimized preferred encoding for performance/quality.
  - Creation side: support app-defined color spaces (ICC/parametric) with capability negotiation.
- Enables automatic color transforms in compositor across heterogeneous displays (SDR/HDR/mixed gamut).

**Risks**
- Async readiness hazards: non-ready `wp_image_description_v1` is illegal for use; misuse triggers protocol errors.
- Capability-gated requests (`supported_feature`, `supported_tf_named`, `supported_primaries_named`) must be honored; otherwise hard protocol errors.
- Undefined-colorimetry zones are explicitly possible (out-of-domain TF values, exceeding target volume, non-finite floats).
- ICC ingestion risks:
  - FD/size/offset validation strict.
  - Parsing may fail asynchronously (`failed` with causes).
- Version interoperability risk:
  - Low interface version can force `failed(low_version)` for descriptions requiring newer events.
  - Deprecated event handling differences (32-bit vs 64-bit IDs).
- Extended target volume behavior can be implementation-defined if unsupported yet exceeded, risking artifacts.

**Study notes**
- Model this protocol as immutable-description records plus references/copies, not mutable profile objects.
- Track object lifetimes and inert states carefully (destroyed `wl_surface`/removed `wl_output` implications).
- For implementation reading, follow this order:
  1. `wp_color_manager_v1` capability advertisement events + `done`.
  2. `wp_image_description_v1` ready/failed lifecycle and error rules.
  3. Parametric creator required/optional fields and luminance constraints.
  4. Feedback identity reuse (`ready2`/`preferred_changed2`) for dedup optimization.

