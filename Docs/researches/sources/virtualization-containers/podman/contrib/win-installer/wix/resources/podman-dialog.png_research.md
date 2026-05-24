# Research: sources/virtualization-containers/podman/contrib/win-installer/wix/resources/podman-dialog.png

Source group: `group-034614-b69132dabdf6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/contrib/win-installer/wix/resources/podman-banner.png`

- **Purpose**: Top banner artwork for WiX MSI UI.
- **Important symbols/configuration**:
  - Bound via `WixVariable Id="WixUIBannerBmp"` in `podman-main.wxs:127`.
  - PNG metadata: `493x58`, RGBA, non-interlaced.
- **Dependencies**:
  - Consumed by WiX UI theme (`UIRef Id="PodmanUI"`).
  - Build-time dependency only; no runtime executable behavior.
- **Integration role**:
  - Controls branding for installer banner region during wizard flow.
- **Risks**:
  - Dimension/format mismatch can cause scaling artifacts or UI clipping.
  - Binary asset changes are opaque in diffs; easy to introduce unnoticed branding regressions.
- **Study notes**:
  - Size: `4069 bytes`; SHA-256: `61f1baa222e15c3e47388add7baab6f58f082b73cd4c43859b69616a8b4bd5a4`.
  - Verify visually in MSI dialogs after replacement; keep exact canvas unless UI template changes.

## FILE: `sources/virtualization-containers/podman/contrib/win-installer/wix/resources/podman-dialog.png`

- **Purpose**: Large side/background bitmap for WiX dialogs.
- **Important symbols/configuration**:
  - Bound via `WixVariable Id="WixUIDialogBmp"` in `podman-main.wxs:128`.
  - PNG metadata: `493x312`, RGBA, non-interlaced.
- **Dependencies**:
  - WiX dialog rendering under `PodmanUI`.
- **Integration role**:
  - Provides primary visual branding on installer pages that include dialog image area.
- **Risks**:
  - Wrong resolution/aspect ratio may stretch or crop in stock WiX dialogs.
  - Alpha/contrast issues can reduce readability of overlaid controls/text.
- **Study notes**:
  - Size: `15039 bytes`; SHA-256: `9a9e37d6171f941560911c285da4716afd46f40de06be03397d6ab702977aa9d`.
  - Keep replacement assets tested on standard DPI and high DPI Windows setups.

## FILE: `sources/virtualization-containers/podman/contrib/win-installer/wix/resources/podman-logo.ico`

- **Purpose**: Product icon for Add/Remove Programs and MSI metadata.
- **Important symbols/configuration**:
  - Declared as `<Icon Id="podman.ico" SourceFile="resources/podman-logo.ico" />` in `podman-main.wxs:122`.
  - Assigned via `<Property Id="ARPPRODUCTICON" Value="podman.ico" />` in `podman-main.wxs:123`.
  - ICO contains 3 images; detected sizes include `48x48` and `32x32` at 32-bit.
- **Dependencies**:
  - Windows Installer icon table / ARP presentation.
- **Integration role**:
  - Defines visible product identity in Windows installed-app surfaces.
- **Risks**:
  - Missing common icon sizes can degrade rendering on some shell views/scales.
  - Corrupt ICO structure can fail light/link phases in WiX or silently fallback.
- **Study notes**:
  - Size: `15086 bytes`; SHA-256: `d7c470c258376944914561228619f5f8f4e9c02fe2aefb56a371ce9e8588aae4`.
  - If updating, preserve multi-resolution entries (at least 16/32/48/256 recommended for Windows shell consistency).

