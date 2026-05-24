## CHUNK Notes: `sources/desktop/gtk/testsuite/gdk/bad-image-data/invalid.4.png` (chunk-66f4b12eca1b-00002-of-00002)

- **Purpose**
  - This appears to be a **malformed PNG fixture** used by GTK/GDK bad-image-data tests to validate failure handling (reject invalid image data without crash/hang).

- **Important symbols / configuration visible in this chunk**
  - PNG structural markers are present in the tail region: `IDAT` and `IEND`.
  - The chunk is mostly high-entropy binary data, consistent with compressed PNG payload/corruption.
  - Literal text fragments like `<!-- ... -->`, `INVALID UTF8`, and `INVALID HTML` appear in this extracted view; these are notable because they indicate intentionally “weird” content around/inside binary parsing paths (or extraction-layer annotations), which is relevant for robustness testing.
  - Byte range (`262144-288470`) suggests this is the **end portion** of the file.

- **Dependencies**
  - Indirectly exercises GTK/GDK image decode paths (typically via gdk-pixbuf/libpng/zlib stack, depending on runtime loader path).
  - Relies on testsuite harness logic that expects decode failure behavior.

- **Integration role**
  - Acts as a negative corpus input in `testsuite/gdk/bad-image-data`, helping prevent regressions in malformed-image handling in desktop image loading.

- **Risks**
  - Re-encoding or “fixing” this file with image tools would destroy intentional corruption and invalidate test coverage.
  - Behavior can vary by decoder/library version if tests assert exact error strings instead of stable error class/domain.
  - If wrong loader entrypoints are used, malformed content could trigger inconsistent code paths across platforms.

- **Study notes**
  - Since this is only chunk 2/2, root invalidity cause is not fully provable from this slice alone.
  - Follow-up: inspect full file chunk map (`IHDR`/`IDAT`/CRC/order/tail bytes) with binary-safe tooling and cross-check corresponding test expectations (failure type, no-crash guarantee, timeout safety).
