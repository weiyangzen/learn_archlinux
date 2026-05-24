# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/qcom-lpass/wsa-macro/four-speakers/init.conf

Source group: `group-023086-91ddd0eb8a8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/qcom-lpass/wsa-macro/four-speakers/init.conf`

**Purpose**
- Defines initial ALSA UCM boot-time mixer state for a Qualcomm LPASS WSA macro “four-speakers” codec profile.
- Ensures deterministic default speaker gain and disables specific compressor paths at startup.

**Important symbols / configuration**
- `BootSequence [ ... ]`: UCM action list executed during device/profile initialization.
- `cset "name='WSA WSA_RX{0,1} Digital Volume' 84"`: sets primary WSA RX digital playback volumes to `84`.
- `cset "name='WSA2 WSA_RX{0,1} Digital Volume' 84"`: mirrors same volume on second WSA block.
- `cset "name='WSA WSA_COMP{1,2} Switch' 0"` and `WSA2 ...`: disables compressor switches on both WSA instances.

**Dependencies**
- ALSA control names must exactly exist in the active kernel codec driver topology (e.g., `WSA`, `WSA2`, RX, COMP controls).
- Consumed by ALSA UCM2 (`alsa-ucm-conf`) loader; relies on UCM parser supporting `BootSequence` and `cset`.

**Integration role**
- Acts as baseline initialization for this codec variant before higher-level use-case routes (playback/capture verbs) apply.
- Harmonizes behavior across dual WSA blocks in a four-speaker hardware layout.

**Risks / edge cases**
- Hardcoded value `84` may be platform-specific; wrong scaling can cause low output, clipping, or unsafe loudness depending on control range.
- Forcing compressors off (`0`) may reduce protection/processing expected on some products.
- Control-name drift across kernel/firmware versions can cause silent init failures or partial application.

**Study notes**
- Validate control ranges and TLV dB mapping for `Digital Volume` to interpret what `84` means acoustically.
- Check related verb/usecase `.conf` files to see if these defaults are later overridden.
- Confirm whether compressor disable is a policy choice (sound quality) or workaround (stability/distortion).

