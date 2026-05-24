# Research: sources/virtualization-containers/libvirt/tests/xmconfigtest.c

Source group: `group-029679-246d57bdf86f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/vshtabletest.c`
- **Purpose:** Unit/regression tests for `vshTable` rendering logic used by virsh-style tabular output.
- **Important symbols/configuration:** `vshTableNew`, `vshTableRowAppend`, `vshTableRowAppendFlags`, `vshTablePrintToString`; flag coverage for `VSH_TABLE_CELL_SKIP_LEADING`, `...SKIP_TRAILING`, `...ALIGN_RIGHT`; locale gate `setlocale(LC_CTYPE, "en_US.UTF-8")`.
- **Dependencies:** GLib auto-cleanup macros (`g_autoptr`, `g_autofree`), `testutils` (`virTestRun`, `virTestCompareToString`, `virTestCompareToFile`), wide-char APIs (`mbrtowc`, `iswprint`), `../tools/vsh-table.h`.
- **Integration role:** Validates CLI output stability for headers/no-headers, row cardinality errors, Unicode width/printability, RTL text behavior, non-printable escaping, and multi-table independence.
- **Risks:** Locale- and libc-dependent Unicode classification can cause skips (`EXIT_AM_SKIP`) or brittle expected-layout mismatches; exact spacing golden outputs are sensitive to rendering algorithm changes.
- **Study notes:** Cross-check with `vsh-table` implementation for width calculations (combining/zero-width/non-printables) and inspect `vshtabletestdata/testRowsWithFlags.out` for flag semantics baseline.

## FILE: `sources/virtualization-containers/libvirt/tests/xlconfigtest.c`
- **Purpose:** Round-trip regression tests for Xen `xl.cfg(5)` ↔ domain XML conversions.
- **Important symbols/configuration:** `testCompareParseXML` (XML→`xenFormatXL`→cfg), `testCompareFormatXML` (cfg→`xenParseXL`→XML), `testReplaceVarsXML` replacing `/LIBXL_FIRMWARE_DIR`, global `driver` from `testXLInitDriver`, macros `DO_TEST*`.
- **Dependencies:** `libxl/xen_xl.h`, `libxl/libxl_conf.h`, `virConf*` parser/writer, `virDomainDefParse*` and `virDomainDefFormat`, Xen test harness (`testutilsxen.h`), preload mock `VIR_TEST_MAIN_PRELOAD(..., VIR_TEST_MOCK("xl"))`.
- **Integration role:** Protects libvirt Xen/libxl config compatibility using fixture pairs in `xlconfigdata`, including parse-only/format-only cases and compile-time feature-gated scenarios.
- **Risks:** Expected-output comparisons are strict and can fail on intended serializer changes; variable replacement only handles one placeholder pattern; fixed initial write buffer (`wrote=4096`) relies on `virConfWriteMem` behavior.
- **Study notes:** Review asymmetrical cases (`DO_TEST_PARSE` vs `DO_TEST_FORMAT`) to identify known non-roundtrippable constructs; track feature-macro guarded tests to understand optional libxl capabilities.

## FILE: `sources/virtualization-containers/libvirt/tests/xmconfigtest.c`
- **Purpose:** Regression tests for legacy Xen XM config ↔ domain XML conversion path.
- **Important symbols/configuration:** `testCompareParseXML` using `xenFormatXM`; `testCompareFormatXML` using `xenParseXM`; `DO_TEST_PARSE/DO_TEST_FORMAT/DO_TEST` macro matrix over `xmconfigdata`.
- **Dependencies:** `libxl/xen_xm.h`, `libxl/libxl_conf.h`, libvirt conf/domain helpers (`virConfReadString`, `virDomainDefParseFile`, `virDomainDefFormat`), Xen test driver bootstrap via `testXLInitDriver`.
- **Integration role:** Ensures old XM backend conversion behavior remains stable for many device/timer/network/disk/PCI fixture permutations.
- **Risks:** Same strict golden-file brittleness as XL tests; this suite validates conversion fidelity but not broader runtime semantics; global driver lifecycle assumes single-threaded test execution.
- **Study notes:** Compare with `xlconfigtest.c` to map divergence between XM and XL handling and identify migration/compatibility boundaries.

## FILE: `sources/virtualization-containers/libvirt/tests/xml2vmxtest.c`
- **Purpose:** Tests domain XML → VMware VMX formatting output across many fixture scenarios and virtual hardware versions.
- **Important symbols/configuration:** `testCapsInit` builds minimal VMware capabilities; `virVMXDomainXMLConfInit`; `testCompareFiles` calls `virVMXFormatConfig`; callback hooks in `virVMXContext`:
  - `testAutodetectSCSIControllerModel` forces `VIR_DOMAIN_CONTROLLER_MODEL_SCSI_LSILOGIC`
  - `testFormatVMXFileName` converts datastore syntax (`"[ds] path"`) to `/vmfs/volumes/...`
- **Dependencies:** `vmx/vmx.h`, libvirt capabilities/domain APIs, `testutils`; compiled only under `WITH_VMX` (otherwise returns `EXIT_AM_SKIP`).
- **Integration role:** Acts as golden-output safety net for VMware formatter logic (devices, networking modes, “in-the-wild” samples, firmware/datacenterpath behavior).
- **Risks:** One-way coverage (XML→VMX only) may miss inverse-parse regressions; filename formatter is intentionally strict and rejects relative paths; callback-fixed SCSI model can mask real autodetection behavior.
- **Study notes:** Inspect `xml2vmxdata` fixtures grouped by hardware version (4/7/8/9/10) to understand capability-era differences and serializer compatibility constraints.

