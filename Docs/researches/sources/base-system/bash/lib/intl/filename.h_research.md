# Research: sources/base-system/bash/lib/intl/filename.h
- Purpose: Cross-platform filename/path classification macro set.
- Important symbols/config: `ISSLASH`, `HAS_DEVICE`, `FILE_SYSTEM_PREFIX_LEN`, `IS_ABSOLUTE_FILE_NAME`, `IS_FILE_NAME_WITH_DIR`; Windows drive-letter logic.
- Dependencies: `<string.h>` only.
- Integration role: Used by locale path and catalog resolution code to branch on relative/absolute/device paths.
- Risks: Macro-only API can mis-handle unusual platform path semantics if assumptions change.
- Study notes: Includes deprecated compatibility aliases for older module consumers.
