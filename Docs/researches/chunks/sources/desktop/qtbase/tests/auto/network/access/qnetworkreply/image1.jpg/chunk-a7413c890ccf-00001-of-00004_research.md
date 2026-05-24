## CHUNK Research: `sources/desktop/qtbase/tests/auto/network/access/qnetworkreply/image1.jpg` (bytes `0-262144`)

**Purpose**
- Binary JPEG fixture used by Qt network-access tests; this chunk is the file header + early compressed payload region.

**Important symbols / configuration observed**
- JPEG/EXIF structure is present (`Exif\0\0`, TIFF little-endian marker `II*`).
- EXIF strings visible in this chunk include `Nokia`, `N96`, and timestamp `2010:01:21 17:57:50` (repeated).
- Standard JPEG quantization/Huffman table blocks and entropy-coded scan data are present.
- Chunk appears to contain more than one JPEG segment stream (likely EXIF thumbnail + main image data; inference from repeated JPEG table/header patterns).

**Dependencies**
- Consumed as raw bytes by test code; decoding path depends on JPEG-capable image/network stack.
- In related `tst_qnetworkreply` usage, this file is attached as `image/jpeg` multipart body and validated by fixed MD5 expectations (so byte stability matters).

**Integration role**
- Acts as deterministic upload payload for `QNetworkReply`/multipart tests.
- Also used in upload-progress behavior tests where payload size matters (test comments indicate “large enough” file is required).

**Risks**
- Any byte change can break MD5-based assertions and multipart expected output.
- Re-encoding (even visually identical) will change entropy stream/tables/metadata and likely fail tests.
- Binary fixture diffs are low-visibility; accidental corruption is easy to miss without checksum checks.

**Study notes**
- This chunk is data-heavy and non-semantic by design; most value comes from format integrity, exact bytes, and size.
- For follow-up verification: inspect with `file`/`exiftool`, and compare `md5sum` against constants referenced by test code.
