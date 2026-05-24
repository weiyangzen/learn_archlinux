## CHUNK Research Notes: `sources/desktop/gtk/testsuite/gdk/bad-image-data/invalid.4.png` (partial bytes 0–262144)

### Purpose
`invalid.4.png` is a **negative test fixture** in GTK’s GDK testsuite (`bad-image-data/`). It exists to ensure image loading rejects malformed/unsafe PNG input.

### Important symbols / configuration
- No code symbols are defined in this binary file.
- Observable PNG structure in chunk:
  - PNG signature present.
  - `IHDR`, `iCCP`, and large `IDAT` content are visible.
  - File naming convention (`invalid.*.png`) matches other known-bad fixtures.
- Test harness linkage (from `testsuite/gdk/image.c`):
  - `g_test_build_filename (G_TEST_DIST, "bad-image-data", filename, NULL)`
  - `gdk_texture_new_from_filename (path, &error)`
  - Assertions require: `error != NULL` and returned texture `== NULL` (`test_load_image_fail`).

### Dependencies
- Consumed by GDK texture loading path for PNG decoding.
- Depends on the PNG decoder stack used by `gdk_texture_new_from_filename` in this build.

### Integration role
- Automatically discovered by directory scan in `bad-image-data/` and registered as test:
  - `/image/fail/invalid.4.png`
- Works as part of regression/security hardening coverage for image parser failure behavior.

### Risks
- If parser behavior becomes too permissive, this fixture may start loading successfully and fail the test (signal of potential validation regression).
- If parser error-handling regresses, malformed metadata/compressed payload could trigger crashes, excessive CPU, or memory pressure.
- Because this is a binary corpus file, accidental modification is hard to review and can silently weaken test intent.

### Study notes
- For deeper triage, compare this fixture against `invalid.1.png`–`invalid.3.png` to identify which corruption class `invalid.4.png` targets.
- Validate behavior under sanitizers/fuzz-like runs to confirm graceful failure path remains stable.
