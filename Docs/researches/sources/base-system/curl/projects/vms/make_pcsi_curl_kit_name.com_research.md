# Research: sources/base-system/curl/projects/vms/make_pcsi_curl_kit_name.com

Source group: `group-001366-e88825891d4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/projects/vms/gnv_link_curl.com`
- **Purpose:** Post-build linker/orchestration script for OpenVMS/GNV: builds `gnv$libcurl.exe`, `curl.exe`, `gnv$curlmsg.exe`, and many docs examples against shared libs.
- **Key symbols/config:** `arch_name`, `parse_style`, `base_link_opt_file`, `share_link_opt_file`, `curl_ssl_libcrypto32`, `curl_ssl_libssl32`, `gnv_libcurl_share`; uses `define/user` indirection for SSL image selection.
- **Dependencies:** DCL tools (`cc`, `link`, `message`), generated libs (`curllib.olb` or `.lib.^.libs/libcurl.a`), zlib shared image (`gnv$libzshr32`), OpenSSL shared images (HP and/or GNV), optional `report_openssl_version.exe`.
- **Integration role:** Central bridge between GNV-style object/lib outputs and VMS native shareable image packaging; also emits `hp_ssl_release_info.txt` consumed by release/kit workflow.
- **Risks:** Very branchy architecture/version logic; manual OpenSSL version parsing is brittle; large repeated link blocks are maintenance-heavy; apparent text anomalies in snippet (e.g., missing quote on `rpt_obj`, stray `!$!`) are potential real script hazards.
- **Study notes:** Trace control flow by architecture (`VAX` vs non-VAX) first, then SSL-selection path, then final link phases (`libcurl`, `curl`, examples).

## `sources/base-system/curl/projects/vms/macro32_exactcase.patch`
- **Purpose:** Binary patch instructions for `macro32_exactcase.exe` to force exact-case behavior in Macro32 processing.
- **Key symbols/config:** Patch directives like `RE /I`, offsets (`^X00012B1D`), replacement `BICB2` instruction payload.
- **Dependencies:** Specific executable build/version of `macro32_exactcase.exe`; patch applicability is offset-sensitive.
- **Integration role:** Supports VAX transfer-vector generation/build steps where case preservation matters.
- **Risks:** Extremely fragile across Macro32 executable versions; offset mismatch can corrupt tool or silently fail.
- **Study notes:** Verify target binary checksum/version before applying; treat as tightly-coupled toolchain artifact.

## `sources/base-system/curl/projects/vms/make_gnv_curl_install.sh`
- **Purpose:** Shell wrapper to run GNV `make`, adjust `libcurl.pc`, then `make install`.
- **Key symbols/config:** Exports `GNV_CC_QUALIFIERS`, `GNV_CXX_QUALIFIERS`, `GNV_CC_NO_INC_PRIMARY=1`, `GNV_CC_MAIN_POSIX_EXIT=1`.
- **Dependencies:** GNV make toolchain, preconfigured build tree, `sed`, install permissions.
- **Integration role:** Minimal Unix-shell entrypoint for GNV-side build/install phase before DCL packaging.
- **Risks:** `sed` mutates `libcurl.pc` by commenting `Libs:` (tooling compatibility tradeoff); assumes location/context (`cd ../..`) and may break if invoked elsewhere.
- **Study notes:** Useful to compare with `setup_gnv_curl_build.com` to understand shell-vs-DCL responsibility split.

## `sources/base-system/curl/projects/vms/make_pcsi_curl_kit_name.com`
- **Purpose:** Computes canonical PCSI kit/product naming and exposes results via logical names.
- **Key symbols/config:** Requires `GNV_PCSI_PRODUCER`, `GNV_PCSI_PRODUCER_FULL_NAME`; defines `GNV_PCSI_KITNAME`, `GNV_PCSI_FILENAME_BASE`; parses `curlver.h` and optional `vms_eco_level.h`.
- **Dependencies:** OpenVMS lexical functions (`f$element`, `f$fao`, etc.), architecture metadata (`ARCH_NAME`), source header format stability.
- **Integration role:** Naming authority for downstream kit description/build scripts (`pcsi_product_gnv_curl.com` etc.).
- **Risks:** Tight coupling to `#define LIBCURL_VERSION` text format; daily-snapshot parsing assumes `x.y.z-YYYYMMDD`; ECO encoding conventions are custom and easy to drift.
- **Study notes:** Treat this as “single source of truth” for package identity; validate naming outputs early in release pipeline.

## `sources/base-system/curl/projects/vms/pcsi_gnv_curl_file_list.txt`
- **Purpose:** Declarative manifest of links, directories, and files for PCSI kit assembly.
- **Key symbols/config:** Simple line-based grammar (`link -> target`, directory records, file records).
- **Dependencies:** Staged tree content (`new_gnu:[...]`), parser behavior in PCSI description generation script(s).
- **Integration role:** Defines install payload footprint (binary, headers, `.pc`, manpages, alias links).
- **Risks:** Manual list can drift from staged artifacts; missing entries silently omit files; extra entries can break kit build.
- **Study notes:** Compare against `stage_curl_install.com` copy/remove list to detect manifest/staging inconsistencies.

## `sources/base-system/curl/projects/vms/pcsi_product_gnv_curl.com`
- **Purpose:** End-to-end PCSI kit builder for curl, including prechecks, staging, metadata generation, and `PRODUCT PACKAGE`.
- **Key symbols/config:** Requires `GNV_PCSI_PRODUCER`, `GNV_PCSI_PRODUCER_FULL_NAME`, `STAGE_ROOT`; consumes `GNV_PCSI_KITNAME`; optional `COMPRESSED` arg.
- **Dependencies:** Multiple companion scripts (`MAKE_PCSI_CURL_KIT_NAME`, `BUILD_*`, `backup_*`, `stage_curl_install`), built binaries/libs, PCSI `product` utility.
- **Integration role:** Release packaging orchestrator tying build outputs + staged filesystem + PCSI descriptors into distributable kit.
- **Risks:** Many implicit prerequisites/logical names; architecture branching (`AXPVMS/I64VMS/VAXVMS`) is strict; sequencing failures can produce partial or stale kits.
- **Study notes:** Good starting point for understanding full release flow; map each `@script` call to its generated artifacts.

## `sources/base-system/curl/projects/vms/readme`
- **Purpose:** Human-facing VMS port/build/packaging guide and file catalog.
- **Key symbols/config:** Documents dual build modes (DCL vs GNV), key procedures, prerequisites, and known limitations.
- **Dependencies:** Accuracy depends on synchronization with scripts and current curl/VMS behavior.
- **Integration role:** Acts as release-notes input and operational reference for maintainers.
- **Risks:** Historical doc may lag implementation; contains typo-level inconsistencies (e.g., file extensions/wording) that can mislead automation users.
- **Study notes:** Use as orientation, then verify against actual `.com`/`.sh` scripts for truth.

## `sources/base-system/curl/projects/vms/report_openssl_version.c`
- **Purpose:** Runtime probe utility: `dlopen` OpenSSL image, resolve version symbol, print/set DCL symbol.
- **Key symbols/config:** Looks up `SSLeay_version`/`ssleay_version`/`SSLEAY_VERSION`; optionally sets CLI local symbol via `LIB$SET_SYMBOL`.
- **Dependencies:** `dlfcn`, OpenSSL headers/constants, VMS descriptor APIs (`descrip.h`, `libclidef.h`, `stsdef.h`).
- **Integration role:** Used by `gnv_link_curl.com` to choose acceptable SSL shared images and capture version strings.
- **Risks:** Argument checks appear inconsistent in snippet (`argc < 1` and `argc > 1` with `argv[2]` use), which can cause invalid access; also calls `dlclose` before using function pointer, relying on image staying mapped.
- **Study notes:** High-priority review target; correctness here directly affects SSL selection and shared-image compatibility logic.

## `sources/base-system/curl/projects/vms/setup_gnv_curl_build.com`
- **Purpose:** Prepares VMS/GNV build environment, include paths, compiler wrappers, and linker option templates for curl/libtests/examples.
- **Key symbols/config:** Defines `cc`/`cxx` with `/names=(shortened,as_is)` and repository, logical names (`gnv_hacks`, `gnv_packages_vms`, `decc$system_include`), generates `gnv$conftest.opt`, `gnv_libcurl_linker.opt`, `gnv_template_linker.opt`.
- **Dependencies:** GNV install/logicals (`gnv$gnu`, `gnv$zlib_include`), optional Kerberos/OpenSSL shared images, project tree layout.
- **Integration role:** Environment bootstrap called before configure/make so generated artifacts link correctly on VMS.
- **Risks:** Heavy dependence on logical-name environment; subtle parse-style and include-path issues can cause hard-to-diagnose compile/link failures.
- **Study notes:** Understand this script before debugging any GNV configure/build/link issue; it seeds most downstream `.opt` behavior.

## `sources/base-system/curl/projects/vms/stage_curl_install.com`
- **Purpose:** Stages or removes curl deliverables in `new_gnu:[*...]` for self-tests and PCSI packaging.
- **Key symbols/config:** `remove_files` mode from `p1`; directory list assembly; hardlink alias creation (`set file/enter` for `curl.`).
- **Dependencies:** Built artifacts (`curl.exe`, `gnv$libcurl.exe`, headers/manpages, `libcurl.pc`, `curl-config`); helper generators for missing `libcurl.pc`/`curl-config`.
- **Integration role:** Materializes install image used by PCSI packaging (`pcsi_product_gnv_curl.com`) and test workflows.
- **Risks:** Manual file lists can drift from true install set; remove path may leave stale dirs/permissions; assumes specific source output locations.
- **Study notes:** Cross-check with `pcsi_gnv_curl_file_list.txt` regularly to keep staged content and packaged manifest aligned.

## `sources/base-system/curl/projects/vms/vms_eco_level.h`
- **Purpose:** Single macro source for VMS ECO level tagging in kit versioning.
- **Key symbols/config:** `#define VMS_ECO_LEVEL "0"`.
- **Dependencies:** Parsed by `make_pcsi_curl_kit_name.com`.
- **Integration role:** Allows packaging-only revision bumps without changing upstream curl version.
- **Risks:** Manual increment/reset discipline required; wrong ECO value yields misleading kit identity.
- **Study notes:** Treat as release-control knob; reset to `"0"` when base curl version changes, increment only for VMS kit respins.

