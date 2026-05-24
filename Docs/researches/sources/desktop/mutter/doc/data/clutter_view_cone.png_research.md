# Research: sources/desktop/mutter/doc/data/clutter_view_cone.png

Source group: `group-011564-22f4222b7e2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/doc/data/clutter_camera.png`
- **Purpose**: Documentation image asset likely illustrating the Clutter camera concept in Mutter docs.
- **Important symbols/configuration**:
  - PNG with alpha (`IHDR ... 08 06`, i.e., 8-bit RGBA).
  - Embedded text chunks include `Software=gnome-screenshot` and a creation timestamp (`14 Oct 2020`).
  - Includes `sBIT` metadata.
- **Dependencies**:
  - No code/runtime linkage in this snippet; depends on doc tooling that can render PNG.
- **Integration role**:
  - Static asset under `doc/data`, expected to be referenced by documentation pages/build.
- **Risks**:
  - Binary diffs are opaque in review.
  - Embedded metadata can create noisy/non-functional churn.
  - If replaced/compressed incorrectly, docs may lose clarity/transparency.
- **Study notes**:
  - Track this as “screenshot-origin” media.
  - If reproducibility matters, consider stripping non-essential metadata and keeping source/edit provenance elsewhere.

### `sources/desktop/mutter/doc/data/clutter_view_cone.png`
- **Purpose**: Documentation image asset likely showing a Clutter camera/view cone geometry.
- **Important symbols/configuration**:
  - PNG with alpha channel.
  - Contains rich metadata blocks: `Raw profile type exif`, ICC profile, XMP packet.
  - XMP indicates editing with **GIMP 2.10.22** on Linux; includes document/instance IDs and timestamp fields.
- **Dependencies**:
  - Rendered by documentation pipeline/viewers supporting PNG; no executable dependency shown.
- **Integration role**:
  - Static illustrative diagram in Mutter docs (`doc/data`).
- **Risks**:
  - Very metadata-heavy binary: larger size and potential non-deterministic updates.
  - Reviewability is low; accidental visual regressions are hard to detect without image diffing.
  - Metadata may expose tool/environment details unintentionally.
- **Study notes**:
  - Treat as authored diagram (not plain screenshot).
  - For maintenance, keep an editable source (e.g., `.xcf`/vector) if available, and use deterministic export settings for PNG updates.

