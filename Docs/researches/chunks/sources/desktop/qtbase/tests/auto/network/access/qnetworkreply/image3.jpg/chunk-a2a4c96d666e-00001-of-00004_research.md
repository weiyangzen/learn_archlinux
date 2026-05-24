## CHUNK: `sources/desktop/qtbase/tests/auto/network/access/qnetworkreply/image3.jpg` (bytes `0-262144`)

### Purpose
Binary JPEG fixture used by Qt Network auto-tests (not source code). It is uploaded as multipart form data in `tst_qnetworkreply.cpp` and validated by digest on server-side echo expectations.

### Important symbols/configuration seen in chunk
- JPEG markers present (`FFD8`, `FFE1`), with Exif header (`Exif\0\0`, TIFF little-endian `II*`).
- Exif metadata indicates:
  - `manufacturer=Nokia`
  - model string includes `N96`
  - timestamp strings like `2010:01:26 10:42:33`
- Embedded JFIF/JPEG tables and compressed image scan data begin in this chunk.

### Dependencies
- Consumed by test code at:
  - `sources/desktop/qtbase/tests/auto/network/access/qnetworkreply/tst_qnetworkreply.cpp:3026`
- Expected MD5 in test vector:
  - `ab0eb6fd4fcf8b4436254870b4513033`
- Related fixtures in same test set: `image1.jpg`, `image2.jpg`.

### Integration role
- In multipart test case `"3-images"`, this file is assigned to field `testImage3` via `QHttpPart::setBodyDevice(QFile*)`.
- The test verifies upload/body serialization integrity by comparing server-returned digest values against hardcoded expected hashes.

### Risks
- Any byte-level change (recompression, metadata strip, line-ending corruption in transport, Git filters) will break MD5-based assertions.
- Large binary fixtures increase repo/test-data weight and can be accidentally modified by tooling.
- Since fixture contains real metadata, privacy/sanitization expectations should be explicit if mirrored elsewhere.

### Study notes
- File-level facts from repo check:
  - Size: `887729` bytes
  - `file(1)`: baseline JPEG, 8-bit, `2592x1944`, 3 components, Exif Nokia
  - MD5 matches test expectation exactly.
- Chunk is only a partial binary window, so semantic “code logic” is in the consuming test, not in this file itself.
