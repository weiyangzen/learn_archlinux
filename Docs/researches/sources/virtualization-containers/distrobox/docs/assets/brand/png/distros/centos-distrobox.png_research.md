# Research: sources/virtualization-containers/distrobox/docs/assets/brand/png/distros/centos-distrobox.png

Source group: `group-029500-30321c1601e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/distrobox/docs/assets/brand/png/distros/alma-distrobox.png`
- **Purpose:** Pre-rendered AlmaLinux-branded Distrobox logo/icon for docs branding.
- **Key binary markers:** PNG signature, `IHDR` shows **285×285**, 8-bit RGBA (`color type 6`), embedded ICC profile (`iCCP`), `pHYs`, `tIME`, large `IDAT`, `IEND`.
- **Dependencies:** No code dependency; consumed as static asset by docs/site build and any markdown/html image references.
- **Integration role:** One item in the distro logo set under `docs/assets/brand/png/distros/`, likely used in distro list/cards.
- **Risks:** Binary-only edit path, potential trademark/licensing sensitivity, possible inconsistent compression/profile vs other logos.
- **Study notes:** Confirm where referenced in docs templates and whether responsive variants (e.g., 2x) are needed.

## `sources/virtualization-containers/distrobox/docs/assets/brand/png/distros/alpine-distrobox.png`
- **Purpose:** Alpine-branded Distrobox logo/icon.
- **Key binary markers:** PNG, **285×285**, RGBA, includes `iCCP`/`pHYs`/`tIME` metadata.
- **Dependencies:** Static docs asset only.
- **Integration role:** Part of distro brand icon matrix; naming convention matches `*-distrobox.png`.
- **Risks:** Same as above; metadata/profile drift can produce subtle rendering differences.
- **Study notes:** Check visual consistency (padding, centering) against other distro PNGs.

## `sources/virtualization-containers/distrobox/docs/assets/brand/png/distros/arch-distrobox.png`
- **Purpose:** Arch-branded Distrobox logo/icon.
- **Key binary markers:** PNG, **285×285**, RGBA, standard metadata chunks present.
- **Dependencies:** Referenced by docs/static rendering only.
- **Integration role:** One of canonical distro logo deliverables.
- **Risks:** Hard to diff visually in code review; accidental corruption not obvious from text diff.
- **Study notes:** Add checksum/image regression checks in CI if branding integrity matters.

## `sources/virtualization-containers/distrobox/docs/assets/brand/png/distros/base-distrobox-1.xcf`
- **Purpose:** Editable **GIMP source template** for generating distrobox brand PNG variants.
- **Key binary markers/config:** `gimp xcf v011`, canvas **285×285**; layer names include **`Background`**, **`Pasted Layer`**, **`Pasted Layer #1`**; embedded `gimp-image-grid` parasite (x/y spacing 10, unit metadata).
- **Dependencies:** Authoring dependency on GIMP/XCF-compatible tooling.
- **Integration role:** Source-of-truth (or near-source) for manual/logo production pipeline.
- **Risks:** If PNGs are edited directly and XCF not updated, source/output drift occurs.
- **Study notes:** Document export settings (compression, color profile) to keep generated PNGs consistent.

## `sources/virtualization-containers/distrobox/docs/assets/brand/png/distros/centos-distrobox.png`
- **Purpose:** CentOS-branded Distrobox logo/icon.
- **Key binary markers:** PNG, **285×285**, RGBA with ICC/profile metadata chunks.
- **Dependencies:** Static docs asset.
- **Integration role:** Brand pack member used by distro-specific documentation visuals.
- **Risks:** Trademark/logo policy changes upstream could require refresh.
- **Study notes:** Track provenance/version date for each logo to ease legal/branding audits.

## `sources/virtualization-containers/distrobox/docs/assets/brand/png/distros/clear-distrobox.png`
- **Purpose:** Clear Linux-branded Distrobox logo/icon.
- **Key binary markers:** PNG, **285×285**, RGBA, metadata chunks present.
- **Dependencies:** Static docs/site reference.
- **Integration role:** Included in distro gallery/listing.
- **Risks:** Accessibility if used without alt text; high-contrast requirements not encoded in asset.
- **Study notes:** Verify docs templates provide meaningful alt/title text per distro.

## `sources/virtualization-containers/distrobox/docs/assets/brand/png/distros/debian-distrobox.png`
- **Purpose:** Debian-branded Distrobox logo/icon.
- **Key binary markers:** PNG, **285×285**, RGBA, ICC/profile + `tIME`.
- **Dependencies:** Static image consumption only.
- **Integration role:** Standardized distro icon naming and placement in brand folder.
- **Risks:** Inconsistent visual baseline/alignment across logos can hurt UI quality.
- **Study notes:** Consider automated sprite-sheet/build step if many logos are loaded on one page.

## `sources/virtualization-containers/distrobox/docs/assets/brand/png/distros/fedora-distrobox.png`
- **Purpose:** Fedora-branded Distrobox logo/icon.
- **Key binary markers:** PNG, **285×285**, RGBA, standard chunk structure.
- **Dependencies:** Static docs asset.
- **Integration role:** Brand set component; likely selected by distro identifier in docs/content.
- **Risks:** Repo bloat from multiple unoptimized PNGs; difficult semantic diffs.
- **Study notes:** Run image optimization audit (`oxipng/pngquant` policy) while preserving quality/branding rules.

## `sources/virtualization-containers/distrobox/docs/assets/brand/png/distros/gentoo-distrobox.png`
- **Purpose:** Gentoo-branded Distrobox logo/icon.
- **Key binary markers:** PNG, **285×285**, RGBA, ICC/profile metadata.
- **Dependencies:** Static file references in docs.
- **Integration role:** Completes distro-specific icon inventory.
- **Risks:** Broken links if file names are changed; no obvious fallback if asset missing.
- **Study notes:** Validate all `*-distrobox.png` files are referenced and none are orphaned.

