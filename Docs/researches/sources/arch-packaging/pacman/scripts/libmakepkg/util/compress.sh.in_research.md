# Research: `compress.sh.in`

## Purpose
Provides stream-compression helpers for makepkg so tar data from stdin can be compressed consistently based on archive extension.

## Important Symbols / Config
- `compress_as(ext_or_filename)`: resolves compressor from extension and executes it in a pipeline.
- `get_compression_command(ext, outputvar)`: maps `.tar.*` formats to default fallback command arrays and optionally overrides via `COMPRESS${ext^^}` config arrays.
- Uses `array_build` (from `pkgbuild.sh`) to safely copy array values by reference name.
- Recognized formats: `gz`, `bz2`, `xz`, `zst`, `lrz`, `lzo`, `Z`, `lz4`, `lz`, and plain `.tar`.

## Dependencies
- Sources `util/message.sh` for `warning`.
- Sources `util/pkgbuild.sh` for `array_build`.
- Runtime tools: compressor binaries (`gzip`, `xz`, `zstd`, etc.) unless overridden by `COMPRESS*` arrays.

## Integration Role
Acts as the compression abstraction layer between packaging pipeline code and concrete compressor binaries/environment overrides.

## Risks
- Unknown extension silently degrades to passthrough (`cat`) after warning, which may create unexpectedly uncompressed artifacts.
- If configured `COMPRESS*` array is empty, fallback is used; if fallback binary is missing, failure occurs at execution time.

## Study Notes
- Extension extraction intentionally supports full filenames (including path) by isolating `.tar*` suffix.
- Env override is intentionally restricted to known suffixes; unknown `COMPRESS*` vars are ignored by design.
