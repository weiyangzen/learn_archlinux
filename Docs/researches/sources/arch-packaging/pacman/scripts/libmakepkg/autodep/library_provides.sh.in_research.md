# Research: `library_provides.sh.in`

## Purpose
Implements automatic `provides` population for shared libraries installed by a package.  
When `autodeps` is enabled, it inspects library directories in `$pkgdir`, detects shared objects with SONAMEs, and appends `prefix:soname` entries to `provides`.

## Important Symbols And Config
- `LIBMAKEPKG_AUTODEP_LIBRARY_PROVIDES_SH`: include guard.
- `MAKEPKG_LIBRARY=${MAKEPKG_LIBRARY:-'@libmakepkgdir@'}`: templated library root default.
- `autodep_functions+=('library_provides')`: registers module in autodep hook list.
- `library_provides()`: main scanner function.
- `LIB_DIRS`: provides `prefix:path` pairs to map directories to dependency namespace.
- `provides`: output array updated with discovered ABI provides.
- ELF checks:
  - `readelf -h` + grep `Type: ... DYN`: filters to shared objects.
  - `readelf -d` + sed `Library soname`: extracts SONAME.

## Dependencies And External Tools
- Shell utilities: `find`, `sort`, `grep`, `sed`, `mapfile`.
- Binary inspection: `readelf`.
- Packaging environment state: `check_option`, `LIB_DIRS`, `provides`, `$pkgdir`.

## Integration Role
Pairs with `library_depends.sh.in` in the same autodep module set:
- `library_provides` declares what ABI this package offers.
- `library_depends` declares ABI requirements of packaged executables.
Together they enable SONAME-driven dependency resolution in Arch packaging workflows.

## Risks And Edge Cases
- No deduplication before `provides+=`; repeated SONAMEs across matching files may duplicate entries.
- `find ... -maxdepth 1` only scans top-level files in each lib dir, not nested paths.
- Regex parsing of `readelf` output assumes stable formatting.
- Uses plain `for lib in ${LIB_DIRS[@]}` style expansion; whitespace in entries would be problematic (normally not expected).

## Study Notes
- Explicitly skips files without SONAME, preventing low-quality provides metadata.
- Directory existence is checked (`[[ -d "$pkgdir/$dir" ]]`) before scanning, reducing noise.
- Behavior is fully gated by `autodeps`, so manual `provides` remains possible when disabled.
