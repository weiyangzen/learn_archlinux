# Research: sources/virtualization-containers/qemu/pc-bios/qemu-nsis.bmp

Source group: `group-036541-4c0d066efed6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/pc-bios/qemu-nsis.bmp`

- **Purpose**
  - Windows installer bitmap asset for QEMU’s NSIS UI (welcome/finish page artwork).

- **Important symbols / configuration**
  - BMP header confirms: `164 x 314`, `24-bit` (truecolor), Windows 3.x BMP, pixel data offset `54`, image size `154488` bytes (`file` output + header bytes).
  - Referenced in NSIS script as:
    - `!define MUI_WELCOMEFINISHPAGE_BITMAP "${SRCDIR}\pc-bios\qemu-nsis.bmp"` in `qemu.nsi` line 78.
  - Included in `pc-bios` asset list in `pc-bios/meson.build` line 64.

- **Dependencies**
  - Depends on NSIS Modern UI (`MUI_*` defines in `qemu.nsi`).
  - Build/package dependency via Meson asset staging (`pc-bios/meson.build`).

- **Integration role**
  - Installer branding only; not runtime emulator logic.
  - Must be present in source/distribution tree for NSIS packaging flow.

- **Risks**
  - Binary file is hard to review/diff.
  - Changing dimensions/format may render poorly or fail expected NSIS layout behavior.
  - Filename/path coupling means renames break packaging unless script/build files are updated.

- **Study notes**
  - Touchpoints to verify together: `qemu.nsi` + `pc-bios/meson.build`.
  - Quick validation command: `file pc-bios/qemu-nsis.bmp` before packaging changes.

---

### `sources/virtualization-containers/qemu/pc-bios/qemu-nsis.ico`

- **Purpose**
  - Windows icon resource used by both NSIS installer UI and compiled Windows executable resources.

- **Important symbols / configuration**
  - ICO header: `00 00 01 00 03 00` => icon type with **3 images**.
  - Directory entries (from header bytes):
    - `16x16`, 4bpp, size `0x128`, offset `0x36`
    - `32x32`, 4bpp, size `0x2e8`, offset `0x15e`
    - `48x48`, 8bpp, size `0xea8`, offset `0x446`
  - NSIS references:
    - `MUI_ICON` and `MUI_UNICON` in `qemu.nsi` lines 76–77.
  - Windows resource reference:
    - `IDI_ICON1 ICON "pc-bios/qemu-nsis.ico"` in `version.rc` line 30.
  - Meson tracks it as resource dependency:
    - `depend_files: files('pc-bios/qemu-nsis.ico')` in `meson.build` line 840.

- **Dependencies**
  - NSIS script (`qemu.nsi`) for installer icon/uninstaller icon.
  - Windows resource compiler path (`version.rc` + Meson `win.compile_resources`).

- **Integration role**
  - Shared branding asset across installer and Windows binary metadata/resources.
  - Rebuild of resources is triggered when icon changes (via Meson `depend_files`).

- **Risks**
  - Binary/palette assets are difficult to review.
  - Incorrect ICO subimage formats/sizes can degrade icon rendering on some Windows shell contexts.
  - Path/name coupling across `qemu.nsi`, `version.rc`, and Meson.

- **Study notes**
  - This is a cross-file integration point: `qemu.nsi`, `version.rc`, and top-level `meson.build` must remain consistent.
  - For future edits, preserve multi-size icon set to avoid poor scaling in Explorer/taskbar/installer UI.

