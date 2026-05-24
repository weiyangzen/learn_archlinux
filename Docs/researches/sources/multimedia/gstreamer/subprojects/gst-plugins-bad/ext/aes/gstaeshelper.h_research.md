# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/aes/gstaeshelper.h

Source group: `group-024247-fcc4b9325424`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/aes/gstaes.c`
- Purpose: plugin entrypoint that registers AES elements with GStreamer (`aesenc`, `aesdec`).
- Important symbols/configuration: `plugin_init`, `GST_ELEMENT_REGISTER(...)`, `GST_PLUGIN_DEFINE(...)` with plugin name `aes`.
- Dependencies: local element headers `gstaesenc.h`, `gstaesdec.h`, and GStreamer plugin macros.
- Integration role: binds both transform elements into one loadable plugin module.
- Risks: `plugin_init` returns success if either registration succeeds (`aesdec || success`), so partial registration is possible.
- Study notes: verify expected behavior when one element fails registration; stricter “both required” semantics may be preferable.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/aes/gstaesdec.c`
- Purpose: `GstBaseTransform` element implementing AES decryption on buffers.
- Important symbols/configuration: `GstAesDec`; properties `cipher`, `serialize-iv`, `per-buffer-padding`, `key`, `iv`; vfuncs `transform`, `prepare_output_buffer`, `sink_event`, `start`, `stop`; OpenSSL calls `EVP_CipherInit_ex`, `EVP_CipherUpdate`, `EVP_CipherFinal_ex`.
- Dependencies: GStreamer core/base, OpenSSL EVP API, helper conversions from `gstaeshelper.*`.
- Integration role: sink/src caps are `ANY`; works as byte-level filter in arbitrary pipelines, supports IV from first buffer and per-buffer PKCS7 stripping.
- Risks: property getter returns raw `key`/`iv` buffers as C strings (binary vs string mismatch); key length is not strictly validated against selected cipher size; error paths in `transform` can exit without unmapping already mapped buffers; secret key/IV data not zeroized on stop/finalize.
- Study notes: compare padding mode symmetry with `aesenc`; test malformed padding, odd buffer boundaries, serialized-IV edge cases, and EOS finalization flow.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/aes/gstaesdec.h`
- Purpose: type/struct declaration for decryption element.
- Important symbols/configuration: `G_DECLARE_FINAL_TYPE(GstAesDec, ...)`, `struct _GstAesDec` fields for cipher/key/iv flags, EVP context, lock, and property lock state.
- Dependencies: `gstbasetransform.h`, `gstaeshelper.h` (enum/constants/OpenSSL types).
- Integration role: exposes element ABI shape used by `gstaesdec.c` and plugin registration.
- Risks: key buffer sized to `EVP_MAX_KEY_LENGTH` while supported modes are only 128/256-bit; no explicit secure memory handling contract.
- Study notes: macro set includes legacy-style casts in addition to `G_DECLARE_FINAL_TYPE`; mostly compatibility boilerplate.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/aes/gstaesenc.c`
- Purpose: `GstBaseTransform` element implementing AES encryption on buffers.
- Important symbols/configuration: `GstAesEnc`; same core properties as decryptor; per-buffer padding logic (`filter->padding`, `padded_block`); optional IV serialization into first output buffer.
- Dependencies: GStreamer base transform API, OpenSSL EVP API, helper routines for cipher names and hex conversion.
- Integration role: upstream plaintext buffers -> downstream ciphertext buffers; can either pad each buffer manually or let OpenSSL finalize PKCS7 at EOS.
- Risks: same key/IV getter string/binary mismatch; key-size enforcement relies on docs, not hard checks; `transform` cleanup may skip unmapping on failures; manual per-buffer padding behavior must match decryptor exactly or interoperability breaks; sensitive material not cleared before free.
- Study notes: validate interoperability matrix (`serialize-iv` on/off, `per-buffer-padding` on/off) with `aesdec`; check first-buffer handling and output size math for zero/short buffers.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/aes/gstaesenc.h`
- Purpose: type/struct declaration for encryption element.
- Important symbols/configuration: `struct _GstAesEnc` adds `padding` and `padded_block` fields beyond decryptor’s state.
- Dependencies: `gstaeshelper.h`, `gst/base/gstbasetransform.h`.
- Integration role: defines runtime state layout used by encryptor implementation and registration.
- Risks: `padded_block` is persistent internal buffer containing plaintext-derived bytes; no explicit cleanse on teardown.
- Study notes: header mirrors decryptor structure closely, simplifying paired maintenance.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/aes/gstaeshelper.c`
- Purpose: shared AES utility code for enum registration and hex/binary conversion.
- Important symbols/configuration: `gst_aes_cipher_get_type`, `gst_aes_cipher_enum_to_string`, `gst_aes_bytearray2hexstring`, `gst_aes_hexstring2bytearray`.
- Dependencies: GLib type system (`g_once_init_*`, `GEnumValue`), GStreamer logging macros.
- Integration role: central conversion/enum layer consumed by both enc/dec property and OpenSSL setup paths.
- Risks: `gst_aes_hexstring2bytearray` accepts odd-length hex by silently ignoring trailing nibble; does not enforce max output length; conversion APIs assume caller manages destination sizing; minor dead check (`if (!in || !out)`) after pointer increments.
- Study notes: add strict validation helpers (even length, expected exact key/IV length) to reduce duplicated checks in elements.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/aes/gstaeshelper.h`
- Purpose: shared constants, enum, property IDs, and helper prototypes for AES plugin components.
- Important symbols/configuration: `GstAesCipher` enum (`aes-128-cbc`, `aes-256-cbc`), defaults (`GST_AES_DEFAULT_*`), `GST_AES_BLOCK_SIZE=16`, `GST_AES_MAX_KEY_SIZE=32`, property enum IDs.
- Dependencies: GStreamer headers and OpenSSL headers (`evp.h`, etc.).
- Integration role: single source of truth for cipher modes, defaults, and utility APIs across enc/dec.
- Risks: constants imply stricter key limits than some runtime buffers; property enum shared across files requires ordering stability.
- Study notes: good candidate for adding explicit key/IV length macros keyed by cipher mode.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/aes/meson.build`
- Purpose: build wiring for the AES plugin module in `gst-plugins-bad`.
- Important symbols/configuration: `aes_sources`, `aes_headers`, doc source aggregation, `dependency('openssl', version: '>= 1.1.0', required: get_option('aes'))`, `-DHAVE_OPENSSL`, `library('gstaes', ...)`.
- Dependencies: OpenSSL 1.1+, GStreamer deps (`gstpbutils_dep`, `gstvideo_dep`), `gio_dep`, `libm`.
- Integration role: conditionally compiles/installs `gstaes` plugin and exposes local include dependency via `declare_dependency(...)`.
- Risks: plugin exists only when OpenSSL dep resolves; downstream behavior depends on `aes` Meson option; linked deps may include extras not directly used in shown sources.
- Study notes: confirm `get_option('aes')` default in parent Meson options to know whether AES is opt-in or default-enabled.

