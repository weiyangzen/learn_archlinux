# Research: sources/virtualization-containers/distrobox/docs/assets/png/distros/opensuse-distrobox.png

Source group: `group-029505-ac95c38ff32f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/distrobox/docs/assets/png/distros/kdeneon-distrobox.png`
- **Purpose**: Static distro graphic asset (likely KDE Neon badge/logo) for Distrobox docs UI/content.
- **Important structure/config**: PNG RGBA, `285x285`, non-interlaced; chunks include `IHDR,gAMA,cHRM,bKGD,tIME,IDAT(2),tEXt(2),IEND`.
- **Metadata/deps**: Has `gAMA=45455`, `cHRM`, and `tEXt` date fields (`create=2023-07-14T13:46:49+00:00`, `modify=2022-10-26T00:56:08+00:00`), plus `tIME=2023-07-14T13:47:07`.
- **Integration role**: Name/path implies this is selected by distro-specific docs pages/components.
- **Risks**: Metadata inconsistency (`modify` older than `create`); color handling differs from peers that use ICC profiles.
- **Study notes**: If normalizing assets, align color-profile strategy and strip nonessential metadata where reproducibility/file size matters.

### FILE: `sources/virtualization-containers/distrobox/docs/assets/png/distros/opensuse-distrobox.png`
- **Purpose**: Static openSUSE distro image asset for docs.
- **Important structure/config**: PNG RGBA, `285x285`; chunks `IHDR,iCCP,bKGD,pHYs,tIME,IDAT(4),IEND`.
- **Metadata/deps**: Embedded `iCCP` (`ICC profile`, decompressed size `672`), `pHYs=3543x3543` pixels/meter (~90 DPI), `tIME=2023-03-26T17:17:10`.
- **Integration role**: Distro-specific visual entry under docs asset tree.
- **Risks**: More IDAT splits (4) and metadata overhead vs some peers; still fine functionally.
- **Study notes**: Good reference for “ICC + pHYs” convention used by most files in this group.

### FILE: `sources/virtualization-containers/distrobox/docs/assets/png/distros/redhat-distrobox.png`
- **Purpose**: Red Hat distro icon/image for docs.
- **Important structure/config**: PNG RGBA, `285x285`; `IHDR,iCCP,bKGD,pHYs,tIME,IDAT(2),IEND`.
- **Metadata/deps**: `iCCP` profile present (672 bytes decompressed), `pHYs=3543x3543`, `tIME=2023-03-26T17:11:51`.
- **Integration role**: Distro-specific docs visual.
- **Risks**: None structural; standard PNG ancillary metadata.
- **Study notes**: Small file among this set; likely already well-compressed.

### FILE: `sources/virtualization-containers/distrobox/docs/assets/png/distros/rocky-distrobox.png`
- **Purpose**: Rocky Linux distro image asset for docs.
- **Important structure/config**: PNG RGBA, `285x285`; `IHDR,iCCP,bKGD,pHYs,tIME,IDAT(2),IEND`.
- **Metadata/deps**: ICC profile included, `pHYs=3543x3543`, `tIME=2023-03-26T17:19:54`.
- **Integration role**: Used where Rocky distro branding is needed in docs.
- **Risks**: Standard binary-asset maintenance risk (git diff/review opacity).
- **Study notes**: Format aligns with Red Hat/Ubuntu/Void/Vanilla group conventions.

### FILE: `sources/virtualization-containers/distrobox/docs/assets/png/distros/ubuntu-distrobox.png`
- **Purpose**: Ubuntu distro docs image asset.
- **Important structure/config**: PNG RGBA, `285x285`; `IHDR,iCCP,bKGD,pHYs,tIME,IDAT(3),IEND`.
- **Metadata/deps**: ICC profile present, `pHYs=3543x3543`, `tIME=2023-03-26T17:08:20`.
- **Integration role**: Ubuntu-specific branding in docs navigation/content.
- **Risks**: Binary-only changes are hard to review without rendered previews.
- **Study notes**: Moderate size and standard metadata footprint.

### FILE: `sources/virtualization-containers/distrobox/docs/assets/png/distros/vanilla-distrobox.png`
- **Purpose**: Vanilla distro image asset for docs.
- **Important structure/config**: PNG RGBA, `285x285`; `IHDR,iCCP,bKGD,pHYs,tIME,IDAT(3),IEND`.
- **Metadata/deps**: ICC profile present, `pHYs=3543x3543`, `tIME=2023-08-15T12:19:18`.
- **Integration role**: Distro-specific static image in docs.
- **Risks**: Larger than several peers; possible optimization target if docs payload size matters.
- **Study notes**: Newer timestamp than most in this batch; may reflect later branding update.

### FILE: `sources/virtualization-containers/distrobox/docs/assets/png/distros/void-distrobox.png`
- **Purpose**: Void distro image asset for docs.
- **Important structure/config**: PNG RGBA, `285x285`; `IHDR,iCCP,bKGD,pHYs,tIME,IDAT(3),IEND`.
- **Metadata/deps**: ICC profile present, `pHYs=3543x3543`, `tIME=2023-03-26T17:28:44`.
- **Integration role**: Void-specific docs visual asset.
- **Risks**: Same binary governance risks as others (non-mergeable semantic diffs).
- **Study notes**: Consistent with the main ICC-profiled asset pattern in this directory.

