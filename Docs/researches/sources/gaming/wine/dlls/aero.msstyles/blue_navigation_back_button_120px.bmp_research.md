# Research: sources/gaming/wine/dlls/aero.msstyles/blue_navigation_back_button_120px.bmp

Source group: `group-018441-4c2ad80d1550`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_back_button_120px.bmp`

- **Purpose:** Raster resource for Aero theme Navigation Back button at the 120px DPI tier.
- **Important symbols/config:** BMP header shows `120x480`, `32bpp`, DIB header size `124` (BITMAPV5-style), `compression=3` (bitfields), channel masks `R=0x00ff0000 G=0x0000ff00 B=0x000000ff A=0xff000000`, color space tag `BGRs`, pixel data offset `138`.
- **Dependencies:** Referenced by `aero.rc` as `ImageFile7 = blue_navigation_back_button_120px.bmp` under `[Navigation.BackButton]` and as resource `BLUE_NAVIGATION_BACK_BUTTON_120PX_BMP`.
- **Integration role:** Supplies one vertical strip bitmap used by msstyles image-state selection (`ImageLayout=Vertical`, `ImageCount=4` in the same section).
- **Risks:** Binary-only edits are error-prone; mismatch risk if BMP is changed without regenerating/updating paired SVG.
- **Study notes:** `480` height aligns with 4 stacked states at `120`px each (consistent with `ImageCount=4` and DPI-scaled button sizing).

## `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_back_button_120px.svg`

- **Purpose:** Vector source for generating/maintaining the 120px back-button strip.
- **Important symbols/config:** Root `id="bitmap:120-32"`, `width="120"`, `height="480"`, `viewBox="0 0 31.749 127"`. Contains 4 arrow glyph instances vertically, with fills `#aeaeae`, `#3096fa`, `#2979ff`, `#aeaeae`.
- **Dependencies:** Listed in `Makefile.in` sources; paired with same-basename BMP used by `aero.rc`.
- **Integration role:** Human-editable design source for the resource bitmap consumed by the msstyles DLL.
- **Risks:** Fractional coordinates and transform scaling (`matrix(1.4839 0 0 1 -2.9586 0)`) can create rasterization drift if tooling changes.
- **Study notes:** Structure mirrors forward-button asset, but arrow direction differs (back vs forward).

## `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_back_button_30px.bmp`

- **Purpose:** Raster resource for base (96 DPI) Navigation Back button strip.
- **Important symbols/config:** BMP header shows `30x120`, `32bpp`, DIB header `124`, `compression=3` bitfields, same RGBA masks and `BGRs` color-space tag, offset `138`.
- **Dependencies:** Referenced by `aero.rc` as `ImageFile1 = blue_navigation_back_button_30px.bmp` and resource `BLUE_NAVIGATION_BACK_BUTTON_30PX_BMP`.
- **Integration role:** Base DPI bitmap for the same `[Navigation.BackButton]` state strip mechanism (`ImageLayout=Vertical`, `ImageCount=4`).
- **Risks:** State-order errors are hard to detect in binary form; visual regressions likely if one frame is edited incorrectly.
- **Study notes:** `120` total height implies 4 stacked `30x30` states.

## `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_back_button_30px.svg`

- **Purpose:** Vector source for the 30px back-button strip.
- **Important symbols/config:** Root `id="bitmap:30-32"`, `width="30"`, `height="120"`, `viewBox="0 0 7.9375 31.75"`. Four vertically placed arrow paths with fills `#aeaeae`, `#3096fa`, `#2979ff`, `#aeaeae`.
- **Dependencies:** Included in `Makefile.in`; basename matches BMP consumed by `aero.rc`.
- **Integration role:** Canonical editable source for 30px raster asset and state strip.
- **Risks:** If SVG and BMP diverge, theme maintenance becomes inconsistent across rebuilds/manual updates.
- **Study notes:** This file is the simpler template form; larger DPI variants (like 120px) apply scaling/transform patterns on the same visual state idea.

