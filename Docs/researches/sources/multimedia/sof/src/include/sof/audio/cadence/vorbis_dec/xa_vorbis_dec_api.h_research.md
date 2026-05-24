# Research: sources/multimedia/sof/src/include/sof/audio/cadence/vorbis_dec/xa_vorbis_dec_api.h

Source group: `group-025877-313a7caf4f08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/include/sof/audio/cadence/vorbis_dec/xa_vorbis_dec_api.h`

**Purpose**
- Public Cadence XA API header for the Vorbis decoder component.
- Defines decoder-specific config parameter IDs, codec-scoped error codes, and exports the codec entry symbol `xa_vorbis_dec`.

**Important symbols / configuration**
- `enum xa_config_param_vorbis_dec`:
  - Output/stream properties: sample rate, channel count, PCM word size.
  - Metadata/buffer controls: comment memory pointer/size.
  - Runtime/query controls: current bitrate getter, raw Vorbis mode, raw last packet granule position, max Ogg page size, runtime memory.
- `#define XA_CODEC_VORBIS_DEC 7`:
  - Codec ID used in standardized error code composition.
- Error enums (all built via `XA_ERROR_CODE(...)`):
  - Config nonfatal: grouped stream, bad param.
  - Config fatal: bad header/not Vorbis/bad info/version/books/codebook decode/invalid param.
  - Execute nonfatal: Ogg/Vorbis packet anomalies, insufficient data, flush in progress, invalid stream position, unexpected header packets.
  - Execute fatal: persistent/scratch alloc failures, corrupt stream, insufficient input buffer size.
- Exported API function object:
  - `xa_codec_func_t xa_vorbis_dec;` (extern "C" guarded for C++).

**Dependencies**
- Standard XA framework headers:
  - `xa_memory_standards.h`
  - `xa_apicmd_standards.h`
  - `xa_error_standards.h`
  - `xa_type_def.h`
- Relies on shared XA types/macros (`xa_codec_func_t`, `XA_ERROR_CODE`, severity/class enums).

**Integration role**
- Acts as the ABI contract between SOF/Cadence integration code and the Vorbis decoder implementation.
- Callers use these numeric config IDs and error codes with generic XA command/config pathways.

**Risks / gotchas**
- Numeric enum IDs are ABI-sensitive; reordering/changing values can break binary compatibility.
- `COMMENT_MEM_PTR`/`COMMENT_MEM_SIZE` and runtime memory params imply caller-managed memory; misuse can cause decode/runtime failures.
- Nonfatal execute errors indicate recoverable stream issues; treating them as fatal may reduce robustness.
- Raw Vorbis mode and granule-position controls require correct stream-mode handling to avoid position/sync issues.

**Study notes**
- Cross-check where these IDs are consumed in decoder control paths (`set/get config` handlers).
- Map each error code to handling policy in integration layer (retry/skip/fail).
- Verify how Ogg page size and input buffer sizing are validated to prevent `INSUFFICIENT_INP_BUF_SIZE`/corrupt-stream escalation.

