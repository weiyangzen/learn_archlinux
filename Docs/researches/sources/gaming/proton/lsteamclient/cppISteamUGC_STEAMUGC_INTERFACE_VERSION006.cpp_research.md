# Research: sources/gaming/proton/lsteamclient/cppISteamUGC_STEAMUGC_INTERFACE_VERSION006.cpp

Source group: `group-017962-5d97404852f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/lsteamclient/cppISteamUGC_STEAMUGC_INTERFACE_VERSION003.cpp`

- **Purpose:** Auto-generated thunk layer mapping serialized call-argument structs to `u_ISteamUGC_STEAMUGC_INTERFACE_VERSION003` C++ method calls.
- **Important symbols/config:** `NTSTATUS ... (void *args)` wrappers, paired `wow64_...` wrappers under `#if defined(__x86_64__) || defined(__aarch64__)`, `_ret` out-slot for Steam return values.
- **Dependencies:** `unix_private.h`; bridge types (`u_ISteamUGC...`, `u_SteamUGCDetails_t_128x`, `u_SteamParamStringArray_t`); path helpers `steamclient_dos_to_unix_path`, `steamclient_unix_path_to_dos_path`, `steamclient_free_path`.
- **Integration role:** Compatibility boundary between Wine/Proton call marshalling and native Steam client UGC v003 API; includes path normalization for content/preview/install folder paths.
- **Risks:** No defensive pointer validation; `NTSTATUS` always returns `0` (errors only in `_ret`); heavy boilerplate can hide generator mistakes (e.g., odd field name `eMatchingeMatchingUGCTypeFileType`); transient heap use in wow64 `SetItemTags`.
- **Study notes:** v003 exposes core query/create/update/subscription flows and `GetItemUpdateInfo`; `GetItemInstallInfo` uses legacy flag output (`pbLegacyItem`), useful as baseline for later version diffs.

---

### `sources/gaming/proton/lsteamclient/cppISteamUGC_STEAMUGC_INTERFACE_VERSION004.cpp`

- **Purpose:** Same auto-generated marshalling layer for UGC interface v004.
- **Important symbols/config:** Same wrapper pattern, including wow64 variants and `_ret` propagation.
- **Dependencies:** Same bridge/path-conversion helpers as v003.
- **Integration role:** Maintains ABI/API compatibility for apps expecting Steam UGC v004 while running through Proton’s Unix-side client bridge.
- **Risks:** Same structural risks as v003 (unchecked pointers, status flattening, generator-field-name oddities).
- **Study notes:** Compared to v003, adds download/state APIs (`GetItemState`, `GetItemDownloadInfo`, `DownloadItem`) and changes `GetItemInstallInfo` timestamp output (`punTimeStamp`) instead of legacy-item bool path; `GetItemUpdateInfo` no longer present.

---

### `sources/gaming/proton/lsteamclient/cppISteamUGC_STEAMUGC_INTERFACE_VERSION005.cpp`

- **Purpose:** Auto-generated thunk file for richer UGC v005 surface.
- **Important symbols/config:** New wrappers for detail-query APIs (`CreateQueryUGCDetailsRequest`, preview/metadata/children/stats/additional previews) and query-return toggles (`SetReturnMetadata`, `SetReturnChildren`, etc.).
- **Dependencies:** Same core bridge types; URL/path post-processing via `steamclient_unix_path_to_dos_path` in `GetQueryUGCAdditionalPreview`.
- **Integration role:** Expands Proton bridge coverage to newer workshop/query capabilities and favorites management while preserving legacy calls.
- **Risks:** URL/path conversion on preview fields could be sensitive if non-path URL strings are returned; repeated generated code increases silent regression risk.
- **Study notes:** Key v005 additions: query detail retrieval, item metadata set (`SetItemMetadata`), favorites (`AddItemToFavorites`/`RemoveItemFromFavorites`), and broader query filtering/return-shaping controls.

---

### `sources/gaming/proton/lsteamclient/cppISteamUGC_STEAMUGC_INTERFACE_VERSION006.cpp`

- **Purpose:** UGC v006 generated bridge, extending v005 behaviors.
- **Important symbols/config:** Adds language controls (`SetLanguage`, `SetItemUpdateLanguage`) and user vote calls (`SetUserItemVote`, `GetUserItemVote`), still with wow64 duplication.
- **Dependencies:** Same conversion helpers and `u_ISteamUGC_STEAMUGC_INTERFACE_VERSION006` interface type.
- **Integration role:** Supports clients needing localization-aware query/update behavior and workshop voting through the same thunk ABI.
- **Risks:** Same unchecked argument assumptions; functionally critical string params (language codes, metadata) pass through without validation/sanitization at this layer.
- **Study notes:** v006 is evolutionary: no architectural change, mostly additive API coverage over v005.

---

### `sources/gaming/proton/lsteamclient/cppISteamUGC_STEAMUGC_INTERFACE_VERSION007.cpp`

- **Purpose:** Generated marshalling layer for UGC v007 with key/value tag and server-workshop controls.
- **Important symbols/config:** New key/value query/update wrappers (`SetReturnKeyValueTags`, `GetQueryUGCNumKeyValueTags`, `GetQueryUGCKeyValueTag`, `AddRequiredKeyValueTag`, `AddItemKeyValueTag`, `RemoveItemKeyValueTags`), plus `BInitWorkshopForGameServer`, `SuspendDownloads`.
- **Dependencies:** Same core bridge; DOS↔Unix path conversion used in `BInitWorkshopForGameServer`.
- **Integration role:** Extends Proton’s Steam UGC compatibility into server/workshop initialization and finer metadata/tag workflows required by newer games/tools.
- **Risks:** Global side-effect API (`SuspendDownloads`) has no returned operation status in wrapper (void call); server folder path conversion correctness is critical.
- **Study notes:** v007 continues additive growth; practical milestone is key/value tag ecosystem + game-server workshop bootstrap, indicating transition from basic client UGC to operational workshop management features.

