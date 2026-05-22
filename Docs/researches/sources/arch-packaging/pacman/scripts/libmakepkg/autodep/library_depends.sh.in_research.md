# Research: `library_depends.sh.in`

## Purpose
Implements `makepkg` autodependency detection for ELF runtime library requirements.  
When `autodeps` is enabled, it scans executable files in `$pkgdir`, extracts needed shared libraries, and appends missing `prefix:soname` entries into `depends`.

## Important Symbols And Config
- `LIBMAKEPKG_AUTODEP_LIBRARY_DEPENDS_SH`: include guard to prevent double sourcing.
- `MAKEPKG_LIBRARY=${MAKEPKG_LIBRARY:-'@libmakepkgdir@'}`: template-time default for libmakepkg path.
- `autodep_functions+=('library_depends')`: registers this hook in autodep pipeline.
- `library_depends()`: main function.
- `check_option "autodeps" "y"`: gate for enabling behavior.
- `LIB_DIRS`: expected `prefix:path` mapping used to convert resolved library paths into dependency prefixes.
- `depends`: target array mutated with discovered dependencies.
- `run_pacman -T "$prefix:$sofile"`: existence check to avoid adding unsatisfiable or bootstrap-breaking deps.

## Dependencies And External Tools
- Shell utilities: `find`, `sort`, `sed`.
- Binary introspection: `readelf -d` (for `NEEDED` entries), `ldd` (for concrete path resolution).
- Packaging environment helpers: `check_option`, `run_pacman`, arrays (`LIB_DIRS`, `depends`), and `$pkgdir`.

## Integration Role
This file is one of the `libmakepkg/autodep` modules.  
`meson.build` installs it into makepkg’s autodep data directory; at runtime it complements `library_provides.sh.in` by generating consumer-side dependency metadata.

## Risks And Edge Cases
- Uses unquoted `$filename`/`$sofile` in command contexts; unusual characters in paths could misparse.
- `ldd` output parsing via regex is fragile to format variation.
- Scans only executable files (`-perm -u+x`), so non-executable ELF artifacts with runtime deps are ignored.
- Libraries bundled inside package are intentionally skipped (`$pkgdir/$libpath` check); incorrect path resolution may under-report deps.

## Study Notes
- Dependency key format is consistently `prefix:soname`, matching Arch’s autodep model.
- Final append is deduplicated by `sort -u` before writing into `depends`.
- Bootstrapping safety is explicit: only dependencies currently satisfiable in package DB are auto-added.
