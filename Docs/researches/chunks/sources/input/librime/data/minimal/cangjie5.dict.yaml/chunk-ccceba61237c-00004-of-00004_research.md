### CHUNK Notes — `sources/input/librime/data/minimal/cangjie5.dict.yaml` (chunk `00004/00004`)

**Purpose**
- This chunk is a dictionary-entry block: each line maps one Han character/variant to a Cangjie code (`<char>\t<code>`).
- It appears to be the tail of the file and focuses on very rare/extension ideographs and symbols.

**Important symbols / configuration visible in chunk**
- Core structure is tab-delimited pairs, e.g. `𫐠	yd`, `𫍀	yrc`, `𪫳	yvp`.
- Codes are heavily concentrated under `y...` prefixes, suggesting this section groups entries in that code space.
- There are apparent duplicate-code cases mapping multiple characters to the same code (normal for IME candidate lists), e.g. `ygph` appears for different characters.
- First visible line has a replacement-like glyph `��	ybta`, which may indicate an encoding/glyph issue in source or rendering.

**Dependencies**
- Depends on Rime/Librime dictionary parsing conventions for `.dict.yaml` entry lines.
- Requires Unicode-safe handling and fonts that support CJK Extension characters; otherwise entries may render as tofu/replacement symbols.
- Depends on full-file YAML header/config (not present in this chunk) for dictionary metadata and behavior.

**Integration role**
- Serves as lexical data, not executable logic.
- Likely broadens Cangjie5 coverage with low-frequency characters so they can be input via corresponding codes in Rime schema builds.

**Risks**
- Potential encoding corruption risk (`��` line) can break lookup quality or introduce invalid entries.
- Rare-character support is environment-dependent (font/display), which can make QA difficult.
- Duplicate mappings increase candidate ambiguity; ordering behavior depends on full dictionary/sorting config not shown here.

**Study notes**
- Verify the full file header and global options in earlier chunks (name/version/sort/use settings).
- Validate this tail block with a dictionary build/check step to catch malformed lines.
- Audit replacement/tofu-like entries and confirm whether they are intentional compatibility placeholders or data errors.
