# Research: sources/desktop/gtk/docs/reference/gtk/images/getting-started-app7.png

Source group: `group-010429-b0367eb09ce1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: sources/desktop/gtk/docs/reference/gtk/images/getting-started-app4.png

- **Purpose**: Tutorial screenshot for the “application menu” milestone in GTK getting-started flow (“Application window”).
- **Important symbols/configuration**: PNG, RGBA, 8-bit, non-interlaced, `652x499`; contains `zTXt Raw profile type exif` and `iCCP ICC profile` chunks.
- **Dependencies**: Referenced by markdown image link in [getting_started.md:1205](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gtk/getting_started.md:1205) and included in docs asset list [gtk4.toml.in:187](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gtk/gtk4.toml.in:187).
- **Integration role**: Visual checkpoint between action/shortcut setup and the next “preference dialog” section; supports reader verification of expected UI state.
- **Risks**: Rename/move breaks both doc rendering and packaged asset list; metadata/profile chunks may introduce non-functional diffs/churn across image re-exports.
- **Study notes**: Pair this image with nearby narrative at [getting_started.md:1199](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gtk/getting_started.md:1199) to verify UI corresponds to menu + Ctrl-Q discussion.

## FILE: sources/desktop/gtk/docs/reference/gtk/images/getting-started-app6.png

- **Purpose**: Tutorial screenshot for the “preference dialog” milestone.
- **Important symbols/configuration**: PNG, RGBA, 8-bit, non-interlaced, `664x507`; contains `zTXt Raw profile type exif` and `iCCP ICC profile`.
- **Dependencies**: Used at [getting_started.md:1443](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gtk/getting_started.md:1443) and listed at [gtk4.toml.in:188](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gtk/gtk4.toml.in:188).
- **Integration role**: Confirms outcome after wiring preferences action/dialog code (transition point before adding search bar).
- **Risks**: Drift between screenshot and code sample can mislead readers; any asset path mismatch fails image inclusion in generated docs.
- **Study notes**: Validate against surrounding implementation context around [getting_started.md:1438](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gtk/getting_started.md:1438) (“full source” for application6).

## FILE: sources/desktop/gtk/docs/reference/gtk/images/getting-started-app7.png

- **Purpose**: Tutorial screenshot for the “search bar added” milestone (“A search bar”).
- **Important symbols/configuration**: PNG, RGBA, 8-bit, non-interlaced, `652x499`; explicit text chunks include `Software=gnome-screenshot` and `Creation Time=Sun 10 May 2020 09:41:12 PM EDT`.
- **Dependencies**: Referenced at [getting_started.md:1562](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gtk/getting_started.md:1562) and listed at [gtk4.toml.in:189](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gtk/gtk4.toml.in:189).
- **Integration role**: Acts as end-state visual after SearchBar/SearchEntry wiring, just before sidebar section.
- **Risks**: Embedded creation/software metadata can cause noisy diffs and reproducibility variance across toolchains; screenshot can age visually if GTK theme/layout changes.
- **Study notes**: Compare with nearby text at [getting_started.md:1560](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gtk/getting_started.md:1560) to ensure screenshot still matches expected search UI behavior.

