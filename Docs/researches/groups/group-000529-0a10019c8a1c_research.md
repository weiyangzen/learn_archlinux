# Group Research Trace: `group-000529-0a10019c8a1c`

## Scope
Reviewed three `pacman` `libmakepkg/autodep` sources in manifest order:
- runtime dependency auto-detection (`library_depends.sh.in`)
- library ABI provide auto-detection (`library_provides.sh.in`)
- Meson install/generation wiring (`meson.build`)

## Group Summary
This group implements and ships Arch makepkg’s SONAME-based autodependency pipeline for libraries.  
At runtime, the two shell modules register autodep hooks and mutate `depends`/`provides` arrays based on ELF metadata (`readelf`, `ldd`) and `LIB_DIRS` prefix mapping. At build time, Meson transforms `.sh.in` templates and installs them under `$(datadir)/makepkg/autodep`, enabling runtime discovery.

## Cross-File Integration Notes
- `library_depends` and `library_provides` are complementary: one consumes shared library requirements, the other advertises provided SONAMEs.
- Both are gated by `check_option autodeps=y`, preserving opt-out behavior.
- `meson.build` is the delivery mechanism that ensures these hooks exist in installed environments.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/pacman/scripts/libmakepkg/autodep/library_depends.sh.in_research.md`
- `Docs/researches/sources/arch-packaging/pacman/scripts/libmakepkg/autodep/library_provides.sh.in_research.md`
- `Docs/researches/sources/arch-packaging/pacman/scripts/libmakepkg/autodep/meson.build_research.md`
