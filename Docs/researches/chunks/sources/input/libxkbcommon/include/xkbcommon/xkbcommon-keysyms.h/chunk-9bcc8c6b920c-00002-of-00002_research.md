## CHUNK Notes: `libxkbcommon/include/xkbcommon/xkbcommon-keysyms.h` (bytes 262144–264502)

### Purpose
This chunk is the tail of the keysym constant header. It finalizes a few `osf*` key definitions and then provides a **deprecated compatibility block** of legacy macro names that alias older vendor-specific symbols (mostly `hp*`). It ends at the file’s closing `#endif`.

### Important Symbols / Configuration
- Active keys in this visible tail:
  - `XKB_KEY_osfExtend`, `XKB_KEY_osfRestore`, `XKB_KEY_osfDelete`
- Deprecated compatibility macros:
  - System/editing aliases: `XKB_KEY_Reset`, `System`, `User`, `ClearLine`, `InsertLine`, `DeleteLine`, `InsertChar`, `DeleteChar`, `BackTab`, `KP_BackTab`
  - Obsolete extension markers: `XKB_KEY_Ext16bit_L`, `XKB_KEY_Ext16bit_R` (commented simply as deprecated)
  - Legacy accented/currency/vendor aliases: `mute_*`, `lira`, `guilder`, `IO`, `longminus`, `block`
- Comments explicitly mark these as deprecated and retained for backward compatibility.

### Dependencies
- C preprocessor macro resolution (`#define` aliases).
- The aliased targets (`hpReset`, `hpmute_acute`, etc.) must be defined elsewhere in the same header or included symbol set for semantic continuity.
- Include guard is implied; this chunk closes it with `#endif`.

### Integration Role
- Serves as a stable ABI/source-compatibility layer for downstream code still using old X11/HP-era keysym names.
- Prevents breakage in legacy codebases while steering users toward canonical names.

### Risks
- Continued use of deprecated names can hide technical debt and slow cleanup.
- Aliases with identical numeric values can reduce clarity during debugging/logging if mixed naming styles are used.
- The chunk starts mid-token (`04ff73`), confirming this is a partial view; any context about adjacent definitions is unavailable here.

### Study Notes
- Treat these macros as migration aids, not preferred API.
- For new code, use canonical non-deprecated key names.
- If auditing inputs, consider adding lint/checks that flag deprecated `XKB_KEY_*` aliases.
