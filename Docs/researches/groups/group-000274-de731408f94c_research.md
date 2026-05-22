# Group Research Trace: group-000274-de731408f94c

## Scope Summary
This group covers `mkinitcpio.d` preset template assets and their Meson installation logic in `sources/arch-packaging/mkinitcpio`. Together they define:
- an instructional preset schema example,
- a package-templated hook preset using `%PKGBASE%`,
- and the build-time installation/substitution pipeline.

## Cross-File Integration Notes
- `meson.build` enumerates and installs `example.preset` and `hook.preset` when `want_presets` is enabled.
- `hook.preset` depends on build-time substitution (`conf_data`) to materialize `%PKGBASE%` into package-specific paths.
- Both preset files reflect mkinitcpio preset key conventions (`ALL_*`, `<preset>_*`) and optional UKI support.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/mkinitcpio/mkinitcpio.d/example.preset_research.md`
- `Docs/researches/sources/arch-packaging/mkinitcpio/mkinitcpio.d/hook.preset_research.md`
- `Docs/researches/sources/arch-packaging/mkinitcpio/mkinitcpio.d/meson.build_research.md`

## Manifest Check
Processed all 3 listed source files in manifest order; all were readable text files, so no binary/unreadable metadata-only report was required.
