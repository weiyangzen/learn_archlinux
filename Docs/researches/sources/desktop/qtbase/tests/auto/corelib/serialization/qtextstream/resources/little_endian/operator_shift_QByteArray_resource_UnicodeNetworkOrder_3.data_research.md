# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qtextstream/resources/little_endian/operator_shift_QByteArray_resource_UnicodeNetworkOrder_3.data

Source group: `group-015372-4ec9bcdbd01d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Common Context
- Scope: golden `QTextStream` extraction fixtures for Qt `qtextstream` autotests (`little_endian` resource set).
- Dependency/role: loaded by test resources to validate `operator>>` behavior across scalar/string targets and encodings.
- Global risk: byte-level edits (BOM/NUL/newline/control chars) can silently change decoding/tokenization expectations.

### operator_shift_QByteArray_resource_Latin1_0.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `Latin1`, case `0`, payload `empty`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: single-byte decode; baseline edge; compare same index across codecs.

### operator_shift_QByteArray_resource_Latin1_1.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `Latin1`, case `1`, payload `empty`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: single-byte decode; baseline edge; compare same index across codecs.

### operator_shift_QByteArray_resource_Latin1_2.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `Latin1`, case `2`, payload `foo`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_QByteArray_resource_Latin1_3.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `Latin1`, case `3`, payload `foo\nbar`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_QByteArray_resource_Latin1_4.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `Latin1`, case `4`, payload `long text`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_QByteArray_resource_Locale_0.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `Locale`, case `0`, payload `empty`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: locale-dependent decode; baseline edge; compare same index across codecs.

### operator_shift_QByteArray_resource_Locale_1.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `Locale`, case `1`, payload `empty`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: locale-dependent decode; baseline edge; compare same index across codecs.

### operator_shift_QByteArray_resource_Locale_2.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `Locale`, case `2`, payload `foo`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_QByteArray_resource_Locale_3.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `Locale`, case `3`, payload `foo\nbar`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_QByteArray_resource_Locale_4.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `Locale`, case `4`, payload `long text`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_QByteArray_resource_RawUnicode_0.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `RawUnicode`, case `0`, payload `empty`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; baseline edge; compare same index across codecs.

### operator_shift_QByteArray_resource_RawUnicode_1.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `RawUnicode`, case `1`, payload `empty`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; baseline edge; compare same index across codecs.

### operator_shift_QByteArray_resource_RawUnicode_2.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `RawUnicode`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_QByteArray_resource_RawUnicode_3.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `RawUnicode`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_QByteArray_resource_RawUnicode_4.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `RawUnicode`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_QByteArray_resource_UnicodeNetworkOrder_0.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `UnicodeNetworkOrder`, case `0`, payload `BOM+BE bytes`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; baseline edge; compare same index across codecs.

### operator_shift_QByteArray_resource_UnicodeNetworkOrder_1.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `UnicodeNetworkOrder`, case `1`, payload `BOM+BE bytes`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; baseline edge; compare same index across codecs.

### operator_shift_QByteArray_resource_UnicodeNetworkOrder_2.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `UnicodeNetworkOrder`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_QByteArray_resource_UnicodeNetworkOrder_3.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `UnicodeNetworkOrder`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_QByteArray_resource_UnicodeNetworkOrder_4.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `UnicodeNetworkOrder`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_QByteArray_resource_UnicodeReverse_0.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `UnicodeReverse`, case `0`, payload `BOM+LE bytes`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; baseline edge; compare same index across codecs.

### operator_shift_QByteArray_resource_UnicodeReverse_1.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `UnicodeReverse`, case `1`, payload `BOM+LE bytes`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; baseline edge; compare same index across codecs.

### operator_shift_QByteArray_resource_UnicodeReverse_2.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `UnicodeReverse`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_QByteArray_resource_UnicodeReverse_3.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `UnicodeReverse`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_QByteArray_resource_UnicodeReverse_4.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `UnicodeReverse`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_QByteArray_resource_UnicodeUTF8_0.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `UnicodeUTF8`, case `0`, payload `empty`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: UTF-8 path; baseline edge; compare same index across codecs.

### operator_shift_QByteArray_resource_UnicodeUTF8_1.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `UnicodeUTF8`, case `1`, payload `empty`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: UTF-8 path; baseline edge; compare same index across codecs.

### operator_shift_QByteArray_resource_UnicodeUTF8_2.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `UnicodeUTF8`, case `2`, payload `foo`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_QByteArray_resource_UnicodeUTF8_3.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `UnicodeUTF8`, case `3`, payload `foo\nbar`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_QByteArray_resource_UnicodeUTF8_4.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `UnicodeUTF8`, case `4`, payload `long text`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_QByteArray_resource_Unicode_0.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `Unicode`, case `0`, payload `BOM+LE bytes`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; baseline edge; compare same index across codecs.

### operator_shift_QByteArray_resource_Unicode_1.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `Unicode`, case `1`, payload `BOM+LE bytes`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; baseline edge; compare same index across codecs.

### operator_shift_QByteArray_resource_Unicode_2.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `Unicode`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_QByteArray_resource_Unicode_3.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `Unicode`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_QByteArray_resource_Unicode_4.data
- Purpose/symbols: `operator_shift`, target `QByteArray`, codec `Unicode`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QByteArray` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_QChar_resource_Latin1_0.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `Latin1`, case `0`, payload `A`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: single-byte decode; baseline edge; compare same index across codecs.

### operator_shift_QChar_resource_Latin1_1.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `Latin1`, case `1`, payload `B`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: single-byte decode; baseline edge; compare same index across codecs.

### operator_shift_QChar_resource_Latin1_2.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `Latin1`, case `2`, payload `Z`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_QChar_resource_Latin1_3.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `Latin1`, case `3`, payload `z`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_QChar_resource_Latin1_4.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `Latin1`, case `4`, payload `@`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_QChar_resource_Locale_0.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `Locale`, case `0`, payload `A`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: locale-dependent decode; baseline edge; compare same index across codecs.

### operator_shift_QChar_resource_Locale_1.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `Locale`, case `1`, payload `B`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: locale-dependent decode; baseline edge; compare same index across codecs.

### operator_shift_QChar_resource_Locale_2.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `Locale`, case `2`, payload `Z`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_QChar_resource_Locale_3.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `Locale`, case `3`, payload `z`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_QChar_resource_Locale_4.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `Locale`, case `4`, payload `@`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_QChar_resource_RawUnicode_0.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `RawUnicode`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; baseline edge; compare same index across codecs.

### operator_shift_QChar_resource_RawUnicode_1.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `RawUnicode`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; baseline edge; compare same index across codecs.

### operator_shift_QChar_resource_RawUnicode_2.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `RawUnicode`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_QChar_resource_RawUnicode_3.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `RawUnicode`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_QChar_resource_RawUnicode_4.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `RawUnicode`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_QChar_resource_UnicodeNetworkOrder_0.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `UnicodeNetworkOrder`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; baseline edge; compare same index across codecs.

### operator_shift_QChar_resource_UnicodeNetworkOrder_1.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `UnicodeNetworkOrder`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; baseline edge; compare same index across codecs.

### operator_shift_QChar_resource_UnicodeNetworkOrder_2.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `UnicodeNetworkOrder`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_QChar_resource_UnicodeNetworkOrder_3.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `UnicodeNetworkOrder`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_QChar_resource_UnicodeNetworkOrder_4.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `UnicodeNetworkOrder`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_QChar_resource_UnicodeReverse_0.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `UnicodeReverse`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; baseline edge; compare same index across codecs.

### operator_shift_QChar_resource_UnicodeReverse_1.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `UnicodeReverse`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; baseline edge; compare same index across codecs.

### operator_shift_QChar_resource_UnicodeReverse_2.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `UnicodeReverse`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_QChar_resource_UnicodeReverse_3.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `UnicodeReverse`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_QChar_resource_UnicodeReverse_4.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `UnicodeReverse`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_QChar_resource_UnicodeUTF8_0.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `UnicodeUTF8`, case `0`, payload `A`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: UTF-8 path; baseline edge; compare same index across codecs.

### operator_shift_QChar_resource_UnicodeUTF8_1.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `UnicodeUTF8`, case `1`, payload `B`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: UTF-8 path; baseline edge; compare same index across codecs.

### operator_shift_QChar_resource_UnicodeUTF8_2.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `UnicodeUTF8`, case `2`, payload `Z`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_QChar_resource_UnicodeUTF8_3.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `UnicodeUTF8`, case `3`, payload `z`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_QChar_resource_UnicodeUTF8_4.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `UnicodeUTF8`, case `4`, payload `@`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_QChar_resource_Unicode_0.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `Unicode`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; baseline edge; compare same index across codecs.

### operator_shift_QChar_resource_Unicode_1.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `Unicode`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; baseline edge; compare same index across codecs.

### operator_shift_QChar_resource_Unicode_2.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `Unicode`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_QChar_resource_Unicode_3.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `Unicode`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_QChar_resource_Unicode_4.data
- Purpose/symbols: `operator_shift`, target `QChar`, codec `Unicode`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QChar` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_QString_resource_Latin1_0.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `Latin1`, case `0`, payload `empty`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: single-byte decode; baseline edge; compare same index across codecs.

### operator_shift_QString_resource_Latin1_1.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `Latin1`, case `1`, payload `empty`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: single-byte decode; baseline edge; compare same index across codecs.

### operator_shift_QString_resource_Latin1_2.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `Latin1`, case `2`, payload `foo`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_QString_resource_Latin1_3.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `Latin1`, case `3`, payload `foo\nbar`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_QString_resource_Latin1_4.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `Latin1`, case `4`, payload `long text`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_QString_resource_Locale_0.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `Locale`, case `0`, payload `empty`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: locale-dependent decode; baseline edge; compare same index across codecs.

### operator_shift_QString_resource_Locale_1.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `Locale`, case `1`, payload `empty`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: locale-dependent decode; baseline edge; compare same index across codecs.

### operator_shift_QString_resource_Locale_2.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `Locale`, case `2`, payload `foo`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_QString_resource_Locale_3.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `Locale`, case `3`, payload `foo\nbar`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_QString_resource_Locale_4.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `Locale`, case `4`, payload `long text`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_QString_resource_RawUnicode_0.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `RawUnicode`, case `0`, payload `empty`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; baseline edge; compare same index across codecs.

### operator_shift_QString_resource_RawUnicode_1.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `RawUnicode`, case `1`, payload `empty`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; baseline edge; compare same index across codecs.

### operator_shift_QString_resource_RawUnicode_2.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `RawUnicode`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_QString_resource_RawUnicode_3.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `RawUnicode`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_QString_resource_RawUnicode_4.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `RawUnicode`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_QString_resource_UnicodeNetworkOrder_0.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `UnicodeNetworkOrder`, case `0`, payload `empty`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; baseline edge; compare same index across codecs.

### operator_shift_QString_resource_UnicodeNetworkOrder_1.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `UnicodeNetworkOrder`, case `1`, payload `empty`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; baseline edge; compare same index across codecs.

### operator_shift_QString_resource_UnicodeNetworkOrder_2.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `UnicodeNetworkOrder`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_QString_resource_UnicodeNetworkOrder_3.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `UnicodeNetworkOrder`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_QString_resource_UnicodeNetworkOrder_4.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `UnicodeNetworkOrder`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_QString_resource_UnicodeReverse_0.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `UnicodeReverse`, case `0`, payload `BOM+LE bytes`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; baseline edge; compare same index across codecs.

### operator_shift_QString_resource_UnicodeReverse_1.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `UnicodeReverse`, case `1`, payload `BOM+LE bytes`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; baseline edge; compare same index across codecs.

### operator_shift_QString_resource_UnicodeReverse_2.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `UnicodeReverse`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_QString_resource_UnicodeReverse_3.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `UnicodeReverse`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_QString_resource_UnicodeReverse_4.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `UnicodeReverse`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_QString_resource_UnicodeUTF8_0.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `UnicodeUTF8`, case `0`, payload `empty`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: UTF-8 path; baseline edge; compare same index across codecs.

### operator_shift_QString_resource_UnicodeUTF8_1.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `UnicodeUTF8`, case `1`, payload `empty`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: UTF-8 path; baseline edge; compare same index across codecs.

### operator_shift_QString_resource_UnicodeUTF8_2.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `UnicodeUTF8`, case `2`, payload `foo`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_QString_resource_UnicodeUTF8_3.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `UnicodeUTF8`, case `3`, payload `foo\nbar`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_QString_resource_UnicodeUTF8_4.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `UnicodeUTF8`, case `4`, payload `long text`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_QString_resource_Unicode_0.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `Unicode`, case `0`, payload `BOM+LE bytes`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; baseline edge; compare same index across codecs.

### operator_shift_QString_resource_Unicode_1.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `Unicode`, case `1`, payload `BOM+LE bytes`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; baseline edge; compare same index across codecs.

### operator_shift_QString_resource_Unicode_2.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `Unicode`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_QString_resource_Unicode_3.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `Unicode`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_QString_resource_Unicode_4.data
- Purpose/symbols: `operator_shift`, target `QString`, codec `Unicode`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> QString` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_char_resource_Latin1_0.data
- Purpose/symbols: `operator_shift`, target `char`, codec `Latin1`, case `0`, payload `A`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: single-byte decode; baseline edge; compare same index across codecs.

### operator_shift_char_resource_Latin1_1.data
- Purpose/symbols: `operator_shift`, target `char`, codec `Latin1`, case `1`, payload `B`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: single-byte decode; baseline edge; compare same index across codecs.

### operator_shift_char_resource_Latin1_2.data
- Purpose/symbols: `operator_shift`, target `char`, codec `Latin1`, case `2`, payload `Z`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_char_resource_Latin1_3.data
- Purpose/symbols: `operator_shift`, target `char`, codec `Latin1`, case `3`, payload `ctrl-0x0E`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_char_resource_Latin1_4.data
- Purpose/symbols: `operator_shift`, target `char`, codec `Latin1`, case `4`, payload `0`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_char_resource_Locale_0.data
- Purpose/symbols: `operator_shift`, target `char`, codec `Locale`, case `0`, payload `A`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: locale-dependent decode; baseline edge; compare same index across codecs.

### operator_shift_char_resource_Locale_1.data
- Purpose/symbols: `operator_shift`, target `char`, codec `Locale`, case `1`, payload `B`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: locale-dependent decode; baseline edge; compare same index across codecs.

### operator_shift_char_resource_Locale_2.data
- Purpose/symbols: `operator_shift`, target `char`, codec `Locale`, case `2`, payload `Z`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_char_resource_Locale_3.data
- Purpose/symbols: `operator_shift`, target `char`, codec `Locale`, case `3`, payload `ctrl-0x0E`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_char_resource_Locale_4.data
- Purpose/symbols: `operator_shift`, target `char`, codec `Locale`, case `4`, payload `0`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_char_resource_RawUnicode_0.data
- Purpose/symbols: `operator_shift`, target `char`, codec `RawUnicode`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; baseline edge; compare same index across codecs.

### operator_shift_char_resource_RawUnicode_1.data
- Purpose/symbols: `operator_shift`, target `char`, codec `RawUnicode`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; baseline edge; compare same index across codecs.

### operator_shift_char_resource_RawUnicode_2.data
- Purpose/symbols: `operator_shift`, target `char`, codec `RawUnicode`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_char_resource_RawUnicode_3.data
- Purpose/symbols: `operator_shift`, target `char`, codec `RawUnicode`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_char_resource_RawUnicode_4.data
- Purpose/symbols: `operator_shift`, target `char`, codec `RawUnicode`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_char_resource_UnicodeNetworkOrder_0.data
- Purpose/symbols: `operator_shift`, target `char`, codec `UnicodeNetworkOrder`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; baseline edge; compare same index across codecs.

### operator_shift_char_resource_UnicodeNetworkOrder_1.data
- Purpose/symbols: `operator_shift`, target `char`, codec `UnicodeNetworkOrder`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; baseline edge; compare same index across codecs.

### operator_shift_char_resource_UnicodeNetworkOrder_2.data
- Purpose/symbols: `operator_shift`, target `char`, codec `UnicodeNetworkOrder`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_char_resource_UnicodeNetworkOrder_3.data
- Purpose/symbols: `operator_shift`, target `char`, codec `UnicodeNetworkOrder`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_char_resource_UnicodeNetworkOrder_4.data
- Purpose/symbols: `operator_shift`, target `char`, codec `UnicodeNetworkOrder`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_char_resource_UnicodeReverse_0.data
- Purpose/symbols: `operator_shift`, target `char`, codec `UnicodeReverse`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; baseline edge; compare same index across codecs.

### operator_shift_char_resource_UnicodeReverse_1.data
- Purpose/symbols: `operator_shift`, target `char`, codec `UnicodeReverse`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; baseline edge; compare same index across codecs.

### operator_shift_char_resource_UnicodeReverse_2.data
- Purpose/symbols: `operator_shift`, target `char`, codec `UnicodeReverse`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_char_resource_UnicodeReverse_3.data
- Purpose/symbols: `operator_shift`, target `char`, codec `UnicodeReverse`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_char_resource_UnicodeReverse_4.data
- Purpose/symbols: `operator_shift`, target `char`, codec `UnicodeReverse`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_char_resource_UnicodeUTF8_0.data
- Purpose/symbols: `operator_shift`, target `char`, codec `UnicodeUTF8`, case `0`, payload `A`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: UTF-8 path; baseline edge; compare same index across codecs.

### operator_shift_char_resource_UnicodeUTF8_1.data
- Purpose/symbols: `operator_shift`, target `char`, codec `UnicodeUTF8`, case `1`, payload `B`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: UTF-8 path; baseline edge; compare same index across codecs.

### operator_shift_char_resource_UnicodeUTF8_2.data
- Purpose/symbols: `operator_shift`, target `char`, codec `UnicodeUTF8`, case `2`, payload `Z`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_char_resource_UnicodeUTF8_3.data
- Purpose/symbols: `operator_shift`, target `char`, codec `UnicodeUTF8`, case `3`, payload `ctrl-0x0E`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_char_resource_UnicodeUTF8_4.data
- Purpose/symbols: `operator_shift`, target `char`, codec `UnicodeUTF8`, case `4`, payload `0`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_char_resource_Unicode_0.data
- Purpose/symbols: `operator_shift`, target `char`, codec `Unicode`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; baseline edge; compare same index across codecs.

### operator_shift_char_resource_Unicode_1.data
- Purpose/symbols: `operator_shift`, target `char`, codec `Unicode`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; baseline edge; compare same index across codecs.

### operator_shift_char_resource_Unicode_2.data
- Purpose/symbols: `operator_shift`, target `char`, codec `Unicode`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_char_resource_Unicode_3.data
- Purpose/symbols: `operator_shift`, target `char`, codec `Unicode`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_char_resource_Unicode_4.data
- Purpose/symbols: `operator_shift`, target `char`, codec `Unicode`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> char` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_double_resource_Latin1_0.data
- Purpose/symbols: `operator_shift`, target `double`, codec `Latin1`, case `0`, payload `A<num>B frame`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: single-byte decode; baseline edge; compare same index across codecs.

### operator_shift_double_resource_Latin1_1.data
- Purpose/symbols: `operator_shift`, target `double`, codec `Latin1`, case `1`, payload `A<num>B frame`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: single-byte decode; baseline edge; compare same index across codecs.

### operator_shift_double_resource_Latin1_2.data
- Purpose/symbols: `operator_shift`, target `double`, codec `Latin1`, case `2`, payload `A<num>B frame`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_double_resource_Latin1_3.data
- Purpose/symbols: `operator_shift`, target `double`, codec `Latin1`, case `3`, payload `A<num>B frame`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_double_resource_Latin1_4.data
- Purpose/symbols: `operator_shift`, target `double`, codec `Latin1`, case `4`, payload `A<num>B frame`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_double_resource_Latin1_5.data
- Purpose/symbols: `operator_shift`, target `double`, codec `Latin1`, case `5`, payload `A<num>B frame`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: single-byte decode; sign/magnitude extension; compare same index across codecs.

### operator_shift_double_resource_Latin1_6.data
- Purpose/symbols: `operator_shift`, target `double`, codec `Latin1`, case `6`, payload `A<num>B frame`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: single-byte decode; sign/magnitude extension; compare same index across codecs.

### operator_shift_double_resource_Locale_0.data
- Purpose/symbols: `operator_shift`, target `double`, codec `Locale`, case `0`, payload `A<num>B frame`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: locale-dependent decode; baseline edge; compare same index across codecs.

### operator_shift_double_resource_Locale_1.data
- Purpose/symbols: `operator_shift`, target `double`, codec `Locale`, case `1`, payload `A<num>B frame`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: locale-dependent decode; baseline edge; compare same index across codecs.

### operator_shift_double_resource_Locale_2.data
- Purpose/symbols: `operator_shift`, target `double`, codec `Locale`, case `2`, payload `A<num>B frame`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_double_resource_Locale_3.data
- Purpose/symbols: `operator_shift`, target `double`, codec `Locale`, case `3`, payload `A<num>B frame`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_double_resource_Locale_4.data
- Purpose/symbols: `operator_shift`, target `double`, codec `Locale`, case `4`, payload `A<num>B frame`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_double_resource_Locale_5.data
- Purpose/symbols: `operator_shift`, target `double`, codec `Locale`, case `5`, payload `A<num>B frame`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: locale-dependent decode; sign/magnitude extension; compare same index across codecs.

### operator_shift_double_resource_Locale_6.data
- Purpose/symbols: `operator_shift`, target `double`, codec `Locale`, case `6`, payload `A<num>B frame`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: locale-dependent decode; sign/magnitude extension; compare same index across codecs.

### operator_shift_double_resource_RawUnicode_0.data
- Purpose/symbols: `operator_shift`, target `double`, codec `RawUnicode`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; baseline edge; compare same index across codecs.

### operator_shift_double_resource_RawUnicode_1.data
- Purpose/symbols: `operator_shift`, target `double`, codec `RawUnicode`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; baseline edge; compare same index across codecs.

### operator_shift_double_resource_RawUnicode_2.data
- Purpose/symbols: `operator_shift`, target `double`, codec `RawUnicode`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_double_resource_RawUnicode_3.data
- Purpose/symbols: `operator_shift`, target `double`, codec `RawUnicode`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_double_resource_RawUnicode_4.data
- Purpose/symbols: `operator_shift`, target `double`, codec `RawUnicode`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_double_resource_RawUnicode_5.data
- Purpose/symbols: `operator_shift`, target `double`, codec `RawUnicode`, case `5`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; sign/magnitude extension; compare same index across codecs.

### operator_shift_double_resource_RawUnicode_6.data
- Purpose/symbols: `operator_shift`, target `double`, codec `RawUnicode`, case `6`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; sign/magnitude extension; compare same index across codecs.

### operator_shift_double_resource_UnicodeNetworkOrder_0.data
- Purpose/symbols: `operator_shift`, target `double`, codec `UnicodeNetworkOrder`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; baseline edge; compare same index across codecs.

### operator_shift_double_resource_UnicodeNetworkOrder_1.data
- Purpose/symbols: `operator_shift`, target `double`, codec `UnicodeNetworkOrder`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; baseline edge; compare same index across codecs.

### operator_shift_double_resource_UnicodeNetworkOrder_2.data
- Purpose/symbols: `operator_shift`, target `double`, codec `UnicodeNetworkOrder`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_double_resource_UnicodeNetworkOrder_3.data
- Purpose/symbols: `operator_shift`, target `double`, codec `UnicodeNetworkOrder`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_double_resource_UnicodeNetworkOrder_4.data
- Purpose/symbols: `operator_shift`, target `double`, codec `UnicodeNetworkOrder`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_double_resource_UnicodeNetworkOrder_5.data
- Purpose/symbols: `operator_shift`, target `double`, codec `UnicodeNetworkOrder`, case `5`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; sign/magnitude extension; compare same index across codecs.

### operator_shift_double_resource_UnicodeNetworkOrder_6.data
- Purpose/symbols: `operator_shift`, target `double`, codec `UnicodeNetworkOrder`, case `6`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; sign/magnitude extension; compare same index across codecs.

### operator_shift_double_resource_UnicodeReverse_0.data
- Purpose/symbols: `operator_shift`, target `double`, codec `UnicodeReverse`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; baseline edge; compare same index across codecs.

### operator_shift_double_resource_UnicodeReverse_1.data
- Purpose/symbols: `operator_shift`, target `double`, codec `UnicodeReverse`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; baseline edge; compare same index across codecs.

### operator_shift_double_resource_UnicodeReverse_2.data
- Purpose/symbols: `operator_shift`, target `double`, codec `UnicodeReverse`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_double_resource_UnicodeReverse_3.data
- Purpose/symbols: `operator_shift`, target `double`, codec `UnicodeReverse`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_double_resource_UnicodeReverse_4.data
- Purpose/symbols: `operator_shift`, target `double`, codec `UnicodeReverse`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_double_resource_UnicodeReverse_5.data
- Purpose/symbols: `operator_shift`, target `double`, codec `UnicodeReverse`, case `5`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; sign/magnitude extension; compare same index across codecs.

### operator_shift_double_resource_UnicodeReverse_6.data
- Purpose/symbols: `operator_shift`, target `double`, codec `UnicodeReverse`, case `6`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; sign/magnitude extension; compare same index across codecs.

### operator_shift_double_resource_UnicodeUTF8_0.data
- Purpose/symbols: `operator_shift`, target `double`, codec `UnicodeUTF8`, case `0`, payload `A<num>B frame`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: UTF-8 path; baseline edge; compare same index across codecs.

### operator_shift_double_resource_UnicodeUTF8_1.data
- Purpose/symbols: `operator_shift`, target `double`, codec `UnicodeUTF8`, case `1`, payload `A<num>B frame`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: UTF-8 path; baseline edge; compare same index across codecs.

### operator_shift_double_resource_UnicodeUTF8_2.data
- Purpose/symbols: `operator_shift`, target `double`, codec `UnicodeUTF8`, case `2`, payload `A<num>B frame`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_double_resource_UnicodeUTF8_3.data
- Purpose/symbols: `operator_shift`, target `double`, codec `UnicodeUTF8`, case `3`, payload `A<num>B frame`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_double_resource_UnicodeUTF8_4.data
- Purpose/symbols: `operator_shift`, target `double`, codec `UnicodeUTF8`, case `4`, payload `A<num>B frame`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_double_resource_UnicodeUTF8_5.data
- Purpose/symbols: `operator_shift`, target `double`, codec `UnicodeUTF8`, case `5`, payload `A<num>B frame`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: UTF-8 path; sign/magnitude extension; compare same index across codecs.

### operator_shift_double_resource_UnicodeUTF8_6.data
- Purpose/symbols: `operator_shift`, target `double`, codec `UnicodeUTF8`, case `6`, payload `A<num>B frame`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: UTF-8 path; sign/magnitude extension; compare same index across codecs.

### operator_shift_double_resource_Unicode_0.data
- Purpose/symbols: `operator_shift`, target `double`, codec `Unicode`, case `0`, payload `BOM+LE bytes`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; baseline edge; compare same index across codecs.

### operator_shift_double_resource_Unicode_1.data
- Purpose/symbols: `operator_shift`, target `double`, codec `Unicode`, case `1`, payload `BOM+LE bytes`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; baseline edge; compare same index across codecs.

### operator_shift_double_resource_Unicode_2.data
- Purpose/symbols: `operator_shift`, target `double`, codec `Unicode`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_double_resource_Unicode_3.data
- Purpose/symbols: `operator_shift`, target `double`, codec `Unicode`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_double_resource_Unicode_4.data
- Purpose/symbols: `operator_shift`, target `double`, codec `Unicode`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_double_resource_Unicode_5.data
- Purpose/symbols: `operator_shift`, target `double`, codec `Unicode`, case `5`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; sign/magnitude extension; compare same index across codecs.

### operator_shift_double_resource_Unicode_6.data
- Purpose/symbols: `operator_shift`, target `double`, codec `Unicode`, case `6`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> double` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; sign/magnitude extension; compare same index across codecs.

### operator_shift_float_resource_Latin1_0.data
- Purpose/symbols: `operator_shift`, target `float`, codec `Latin1`, case `0`, payload `A<num>B frame`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: single-byte decode; baseline edge; compare same index across codecs.

### operator_shift_float_resource_Latin1_1.data
- Purpose/symbols: `operator_shift`, target `float`, codec `Latin1`, case `1`, payload `A<num>B frame`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: single-byte decode; baseline edge; compare same index across codecs.

### operator_shift_float_resource_Latin1_2.data
- Purpose/symbols: `operator_shift`, target `float`, codec `Latin1`, case `2`, payload `A<num>B frame`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_float_resource_Latin1_3.data
- Purpose/symbols: `operator_shift`, target `float`, codec `Latin1`, case `3`, payload `A<num>B frame`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_float_resource_Latin1_4.data
- Purpose/symbols: `operator_shift`, target `float`, codec `Latin1`, case `4`, payload `A<num>B frame`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_float_resource_Locale_0.data
- Purpose/symbols: `operator_shift`, target `float`, codec `Locale`, case `0`, payload `A<num>B frame`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: locale-dependent decode; baseline edge; compare same index across codecs.

### operator_shift_float_resource_Locale_1.data
- Purpose/symbols: `operator_shift`, target `float`, codec `Locale`, case `1`, payload `A<num>B frame`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: locale-dependent decode; baseline edge; compare same index across codecs.

### operator_shift_float_resource_Locale_2.data
- Purpose/symbols: `operator_shift`, target `float`, codec `Locale`, case `2`, payload `A<num>B frame`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_float_resource_Locale_3.data
- Purpose/symbols: `operator_shift`, target `float`, codec `Locale`, case `3`, payload `A<num>B frame`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_float_resource_Locale_4.data
- Purpose/symbols: `operator_shift`, target `float`, codec `Locale`, case `4`, payload `A<num>B frame`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_float_resource_RawUnicode_0.data
- Purpose/symbols: `operator_shift`, target `float`, codec `RawUnicode`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; baseline edge; compare same index across codecs.

### operator_shift_float_resource_RawUnicode_1.data
- Purpose/symbols: `operator_shift`, target `float`, codec `RawUnicode`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; baseline edge; compare same index across codecs.

### operator_shift_float_resource_RawUnicode_2.data
- Purpose/symbols: `operator_shift`, target `float`, codec `RawUnicode`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_float_resource_RawUnicode_3.data
- Purpose/symbols: `operator_shift`, target `float`, codec `RawUnicode`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_float_resource_RawUnicode_4.data
- Purpose/symbols: `operator_shift`, target `float`, codec `RawUnicode`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_float_resource_UnicodeNetworkOrder_0.data
- Purpose/symbols: `operator_shift`, target `float`, codec `UnicodeNetworkOrder`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; baseline edge; compare same index across codecs.

### operator_shift_float_resource_UnicodeNetworkOrder_1.data
- Purpose/symbols: `operator_shift`, target `float`, codec `UnicodeNetworkOrder`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; baseline edge; compare same index across codecs.

### operator_shift_float_resource_UnicodeNetworkOrder_2.data
- Purpose/symbols: `operator_shift`, target `float`, codec `UnicodeNetworkOrder`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_float_resource_UnicodeNetworkOrder_3.data
- Purpose/symbols: `operator_shift`, target `float`, codec `UnicodeNetworkOrder`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_float_resource_UnicodeNetworkOrder_4.data
- Purpose/symbols: `operator_shift`, target `float`, codec `UnicodeNetworkOrder`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_float_resource_UnicodeReverse_0.data
- Purpose/symbols: `operator_shift`, target `float`, codec `UnicodeReverse`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; baseline edge; compare same index across codecs.

### operator_shift_float_resource_UnicodeReverse_1.data
- Purpose/symbols: `operator_shift`, target `float`, codec `UnicodeReverse`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; baseline edge; compare same index across codecs.

### operator_shift_float_resource_UnicodeReverse_2.data
- Purpose/symbols: `operator_shift`, target `float`, codec `UnicodeReverse`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_float_resource_UnicodeReverse_3.data
- Purpose/symbols: `operator_shift`, target `float`, codec `UnicodeReverse`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_float_resource_UnicodeReverse_4.data
- Purpose/symbols: `operator_shift`, target `float`, codec `UnicodeReverse`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_float_resource_UnicodeUTF8_0.data
- Purpose/symbols: `operator_shift`, target `float`, codec `UnicodeUTF8`, case `0`, payload `A<num>B frame`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: UTF-8 path; baseline edge; compare same index across codecs.

### operator_shift_float_resource_UnicodeUTF8_1.data
- Purpose/symbols: `operator_shift`, target `float`, codec `UnicodeUTF8`, case `1`, payload `A<num>B frame`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: UTF-8 path; baseline edge; compare same index across codecs.

### operator_shift_float_resource_UnicodeUTF8_2.data
- Purpose/symbols: `operator_shift`, target `float`, codec `UnicodeUTF8`, case `2`, payload `A<num>B frame`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_float_resource_UnicodeUTF8_3.data
- Purpose/symbols: `operator_shift`, target `float`, codec `UnicodeUTF8`, case `3`, payload `A<num>B frame`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_float_resource_UnicodeUTF8_4.data
- Purpose/symbols: `operator_shift`, target `float`, codec `UnicodeUTF8`, case `4`, payload `A<num>B frame`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_float_resource_Unicode_0.data
- Purpose/symbols: `operator_shift`, target `float`, codec `Unicode`, case `0`, payload `BOM+LE bytes`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; baseline edge; compare same index across codecs.

### operator_shift_float_resource_Unicode_1.data
- Purpose/symbols: `operator_shift`, target `float`, codec `Unicode`, case `1`, payload `BOM+LE bytes`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; baseline edge; compare same index across codecs.

### operator_shift_float_resource_Unicode_2.data
- Purpose/symbols: `operator_shift`, target `float`, codec `Unicode`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_float_resource_Unicode_3.data
- Purpose/symbols: `operator_shift`, target `float`, codec `Unicode`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_float_resource_Unicode_4.data
- Purpose/symbols: `operator_shift`, target `float`, codec `Unicode`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> float` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_int_resource_Latin1_0.data
- Purpose/symbols: `operator_shift`, target `int`, codec `Latin1`, case `0`, payload `A<num>B frame`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: single-byte decode; baseline edge; compare same index across codecs.

### operator_shift_int_resource_Latin1_1.data
- Purpose/symbols: `operator_shift`, target `int`, codec `Latin1`, case `1`, payload `A<num>B frame`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: single-byte decode; baseline edge; compare same index across codecs.

### operator_shift_int_resource_Latin1_2.data
- Purpose/symbols: `operator_shift`, target `int`, codec `Latin1`, case `2`, payload `A<num>B frame`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_int_resource_Latin1_3.data
- Purpose/symbols: `operator_shift`, target `int`, codec `Latin1`, case `3`, payload `A<num>B frame`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_int_resource_Latin1_4.data
- Purpose/symbols: `operator_shift`, target `int`, codec `Latin1`, case `4`, payload `A<num>B frame`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_int_resource_Latin1_5.data
- Purpose/symbols: `operator_shift`, target `int`, codec `Latin1`, case `5`, payload `A<num>B frame`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: single-byte decode; sign/magnitude extension; compare same index across codecs.

### operator_shift_int_resource_Latin1_6.data
- Purpose/symbols: `operator_shift`, target `int`, codec `Latin1`, case `6`, payload `A<num>B frame`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: single-byte decode; sign/magnitude extension; compare same index across codecs.

### operator_shift_int_resource_Latin1_7.data
- Purpose/symbols: `operator_shift`, target `int`, codec `Latin1`, case `7`, payload `A<num>B frame`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: single-byte decode; sign/magnitude extension; compare same index across codecs.

### operator_shift_int_resource_Latin1_8.data
- Purpose/symbols: `operator_shift`, target `int`, codec `Latin1`, case `8`, payload `A<num>B frame`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: single-byte decode; sign/magnitude extension; compare same index across codecs.

### operator_shift_int_resource_Locale_0.data
- Purpose/symbols: `operator_shift`, target `int`, codec `Locale`, case `0`, payload `A<num>B frame`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: locale-dependent decode; baseline edge; compare same index across codecs.

### operator_shift_int_resource_Locale_1.data
- Purpose/symbols: `operator_shift`, target `int`, codec `Locale`, case `1`, payload `A<num>B frame`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: locale-dependent decode; baseline edge; compare same index across codecs.

### operator_shift_int_resource_Locale_2.data
- Purpose/symbols: `operator_shift`, target `int`, codec `Locale`, case `2`, payload `A<num>B frame`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_int_resource_Locale_3.data
- Purpose/symbols: `operator_shift`, target `int`, codec `Locale`, case `3`, payload `A<num>B frame`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_int_resource_Locale_4.data
- Purpose/symbols: `operator_shift`, target `int`, codec `Locale`, case `4`, payload `A<num>B frame`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_int_resource_Locale_5.data
- Purpose/symbols: `operator_shift`, target `int`, codec `Locale`, case `5`, payload `A<num>B frame`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: locale-dependent decode; sign/magnitude extension; compare same index across codecs.

### operator_shift_int_resource_Locale_6.data
- Purpose/symbols: `operator_shift`, target `int`, codec `Locale`, case `6`, payload `A<num>B frame`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: locale-dependent decode; sign/magnitude extension; compare same index across codecs.

### operator_shift_int_resource_Locale_7.data
- Purpose/symbols: `operator_shift`, target `int`, codec `Locale`, case `7`, payload `A<num>B frame`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: locale-dependent decode; sign/magnitude extension; compare same index across codecs.

### operator_shift_int_resource_Locale_8.data
- Purpose/symbols: `operator_shift`, target `int`, codec `Locale`, case `8`, payload `A<num>B frame`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: locale-dependent decode; sign/magnitude extension; compare same index across codecs.

### operator_shift_int_resource_RawUnicode_0.data
- Purpose/symbols: `operator_shift`, target `int`, codec `RawUnicode`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; baseline edge; compare same index across codecs.

### operator_shift_int_resource_RawUnicode_1.data
- Purpose/symbols: `operator_shift`, target `int`, codec `RawUnicode`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; baseline edge; compare same index across codecs.

### operator_shift_int_resource_RawUnicode_2.data
- Purpose/symbols: `operator_shift`, target `int`, codec `RawUnicode`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_int_resource_RawUnicode_3.data
- Purpose/symbols: `operator_shift`, target `int`, codec `RawUnicode`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_int_resource_RawUnicode_4.data
- Purpose/symbols: `operator_shift`, target `int`, codec `RawUnicode`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_int_resource_RawUnicode_5.data
- Purpose/symbols: `operator_shift`, target `int`, codec `RawUnicode`, case `5`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; sign/magnitude extension; compare same index across codecs.

### operator_shift_int_resource_RawUnicode_6.data
- Purpose/symbols: `operator_shift`, target `int`, codec `RawUnicode`, case `6`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; sign/magnitude extension; compare same index across codecs.

### operator_shift_int_resource_RawUnicode_7.data
- Purpose/symbols: `operator_shift`, target `int`, codec `RawUnicode`, case `7`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; sign/magnitude extension; compare same index across codecs.

### operator_shift_int_resource_RawUnicode_8.data
- Purpose/symbols: `operator_shift`, target `int`, codec `RawUnicode`, case `8`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; sign/magnitude extension; compare same index across codecs.

### operator_shift_int_resource_UnicodeNetworkOrder_0.data
- Purpose/symbols: `operator_shift`, target `int`, codec `UnicodeNetworkOrder`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; baseline edge; compare same index across codecs.

### operator_shift_int_resource_UnicodeNetworkOrder_1.data
- Purpose/symbols: `operator_shift`, target `int`, codec `UnicodeNetworkOrder`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; baseline edge; compare same index across codecs.

### operator_shift_int_resource_UnicodeNetworkOrder_2.data
- Purpose/symbols: `operator_shift`, target `int`, codec `UnicodeNetworkOrder`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_int_resource_UnicodeNetworkOrder_3.data
- Purpose/symbols: `operator_shift`, target `int`, codec `UnicodeNetworkOrder`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_int_resource_UnicodeNetworkOrder_4.data
- Purpose/symbols: `operator_shift`, target `int`, codec `UnicodeNetworkOrder`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_int_resource_UnicodeNetworkOrder_5.data
- Purpose/symbols: `operator_shift`, target `int`, codec `UnicodeNetworkOrder`, case `5`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; sign/magnitude extension; compare same index across codecs.

### operator_shift_int_resource_UnicodeNetworkOrder_6.data
- Purpose/symbols: `operator_shift`, target `int`, codec `UnicodeNetworkOrder`, case `6`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; sign/magnitude extension; compare same index across codecs.

### operator_shift_int_resource_UnicodeNetworkOrder_7.data
- Purpose/symbols: `operator_shift`, target `int`, codec `UnicodeNetworkOrder`, case `7`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; sign/magnitude extension; compare same index across codecs.

### operator_shift_int_resource_UnicodeNetworkOrder_8.data
- Purpose/symbols: `operator_shift`, target `int`, codec `UnicodeNetworkOrder`, case `8`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; sign/magnitude extension; compare same index across codecs.

### operator_shift_int_resource_UnicodeReverse_0.data
- Purpose/symbols: `operator_shift`, target `int`, codec `UnicodeReverse`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; baseline edge; compare same index across codecs.

### operator_shift_int_resource_UnicodeReverse_1.data
- Purpose/symbols: `operator_shift`, target `int`, codec `UnicodeReverse`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; baseline edge; compare same index across codecs.

### operator_shift_int_resource_UnicodeReverse_2.data
- Purpose/symbols: `operator_shift`, target `int`, codec `UnicodeReverse`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_int_resource_UnicodeReverse_3.data
- Purpose/symbols: `operator_shift`, target `int`, codec `UnicodeReverse`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_int_resource_UnicodeReverse_4.data
- Purpose/symbols: `operator_shift`, target `int`, codec `UnicodeReverse`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_int_resource_UnicodeReverse_5.data
- Purpose/symbols: `operator_shift`, target `int`, codec `UnicodeReverse`, case `5`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; sign/magnitude extension; compare same index across codecs.

### operator_shift_int_resource_UnicodeReverse_6.data
- Purpose/symbols: `operator_shift`, target `int`, codec `UnicodeReverse`, case `6`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; sign/magnitude extension; compare same index across codecs.

### operator_shift_int_resource_UnicodeReverse_7.data
- Purpose/symbols: `operator_shift`, target `int`, codec `UnicodeReverse`, case `7`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; sign/magnitude extension; compare same index across codecs.

### operator_shift_int_resource_UnicodeReverse_8.data
- Purpose/symbols: `operator_shift`, target `int`, codec `UnicodeReverse`, case `8`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; sign/magnitude extension; compare same index across codecs.

### operator_shift_int_resource_UnicodeUTF8_0.data
- Purpose/symbols: `operator_shift`, target `int`, codec `UnicodeUTF8`, case `0`, payload `A<num>B frame`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: UTF-8 path; baseline edge; compare same index across codecs.

### operator_shift_int_resource_UnicodeUTF8_1.data
- Purpose/symbols: `operator_shift`, target `int`, codec `UnicodeUTF8`, case `1`, payload `A<num>B frame`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: UTF-8 path; baseline edge; compare same index across codecs.

### operator_shift_int_resource_UnicodeUTF8_2.data
- Purpose/symbols: `operator_shift`, target `int`, codec `UnicodeUTF8`, case `2`, payload `A<num>B frame`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_int_resource_UnicodeUTF8_3.data
- Purpose/symbols: `operator_shift`, target `int`, codec `UnicodeUTF8`, case `3`, payload `A<num>B frame`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_int_resource_UnicodeUTF8_4.data
- Purpose/symbols: `operator_shift`, target `int`, codec `UnicodeUTF8`, case `4`, payload `A<num>B frame`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_int_resource_UnicodeUTF8_5.data
- Purpose/symbols: `operator_shift`, target `int`, codec `UnicodeUTF8`, case `5`, payload `A<num>B frame`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: UTF-8 path; sign/magnitude extension; compare same index across codecs.

### operator_shift_int_resource_UnicodeUTF8_6.data
- Purpose/symbols: `operator_shift`, target `int`, codec `UnicodeUTF8`, case `6`, payload `A<num>B frame`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: UTF-8 path; sign/magnitude extension; compare same index across codecs.

### operator_shift_int_resource_UnicodeUTF8_7.data
- Purpose/symbols: `operator_shift`, target `int`, codec `UnicodeUTF8`, case `7`, payload `A<num>B frame`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: UTF-8 path; sign/magnitude extension; compare same index across codecs.

### operator_shift_int_resource_UnicodeUTF8_8.data
- Purpose/symbols: `operator_shift`, target `int`, codec `UnicodeUTF8`, case `8`, payload `A<num>B frame`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: UTF-8 path; sign/magnitude extension; compare same index across codecs.

### operator_shift_int_resource_Unicode_0.data
- Purpose/symbols: `operator_shift`, target `int`, codec `Unicode`, case `0`, payload `BOM+LE bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; baseline edge; compare same index across codecs.

### operator_shift_int_resource_Unicode_1.data
- Purpose/symbols: `operator_shift`, target `int`, codec `Unicode`, case `1`, payload `BOM+LE bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; baseline edge; compare same index across codecs.

### operator_shift_int_resource_Unicode_2.data
- Purpose/symbols: `operator_shift`, target `int`, codec `Unicode`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_int_resource_Unicode_3.data
- Purpose/symbols: `operator_shift`, target `int`, codec `Unicode`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_int_resource_Unicode_4.data
- Purpose/symbols: `operator_shift`, target `int`, codec `Unicode`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_int_resource_Unicode_5.data
- Purpose/symbols: `operator_shift`, target `int`, codec `Unicode`, case `5`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; sign/magnitude extension; compare same index across codecs.

### operator_shift_int_resource_Unicode_6.data
- Purpose/symbols: `operator_shift`, target `int`, codec `Unicode`, case `6`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; sign/magnitude extension; compare same index across codecs.

### operator_shift_int_resource_Unicode_7.data
- Purpose/symbols: `operator_shift`, target `int`, codec `Unicode`, case `7`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; sign/magnitude extension; compare same index across codecs.

### operator_shift_int_resource_Unicode_8.data
- Purpose/symbols: `operator_shift`, target `int`, codec `Unicode`, case `8`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> int` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; sign/magnitude extension; compare same index across codecs.

### operator_shift_long_resource_Latin1_0.data
- Purpose/symbols: `operator_shift`, target `long`, codec `Latin1`, case `0`, payload `A<num>B frame`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: single-byte decode; baseline edge; compare same index across codecs.

### operator_shift_long_resource_Latin1_1.data
- Purpose/symbols: `operator_shift`, target `long`, codec `Latin1`, case `1`, payload `A<num>B frame`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: single-byte decode; baseline edge; compare same index across codecs.

### operator_shift_long_resource_Latin1_2.data
- Purpose/symbols: `operator_shift`, target `long`, codec `Latin1`, case `2`, payload `A<num>B frame`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_long_resource_Latin1_3.data
- Purpose/symbols: `operator_shift`, target `long`, codec `Latin1`, case `3`, payload `A<num>B frame`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_long_resource_Latin1_4.data
- Purpose/symbols: `operator_shift`, target `long`, codec `Latin1`, case `4`, payload `A<num>B frame`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_long_resource_Latin1_5.data
- Purpose/symbols: `operator_shift`, target `long`, codec `Latin1`, case `5`, payload `A<num>B frame`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: single-byte decode; sign/magnitude extension; compare same index across codecs.

### operator_shift_long_resource_Latin1_6.data
- Purpose/symbols: `operator_shift`, target `long`, codec `Latin1`, case `6`, payload `A<num>B frame`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: single-byte decode; sign/magnitude extension; compare same index across codecs.

### operator_shift_long_resource_Latin1_7.data
- Purpose/symbols: `operator_shift`, target `long`, codec `Latin1`, case `7`, payload `A<num>B frame`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: single-byte decode; sign/magnitude extension; compare same index across codecs.

### operator_shift_long_resource_Latin1_8.data
- Purpose/symbols: `operator_shift`, target `long`, codec `Latin1`, case `8`, payload `A<num>B frame`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: single-byte decode; sign/magnitude extension; compare same index across codecs.

### operator_shift_long_resource_Locale_0.data
- Purpose/symbols: `operator_shift`, target `long`, codec `Locale`, case `0`, payload `A<num>B frame`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: locale-dependent decode; baseline edge; compare same index across codecs.

### operator_shift_long_resource_Locale_1.data
- Purpose/symbols: `operator_shift`, target `long`, codec `Locale`, case `1`, payload `A<num>B frame`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: locale-dependent decode; baseline edge; compare same index across codecs.

### operator_shift_long_resource_Locale_2.data
- Purpose/symbols: `operator_shift`, target `long`, codec `Locale`, case `2`, payload `A<num>B frame`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_long_resource_Locale_3.data
- Purpose/symbols: `operator_shift`, target `long`, codec `Locale`, case `3`, payload `A<num>B frame`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_long_resource_Locale_4.data
- Purpose/symbols: `operator_shift`, target `long`, codec `Locale`, case `4`, payload `A<num>B frame`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_long_resource_Locale_5.data
- Purpose/symbols: `operator_shift`, target `long`, codec `Locale`, case `5`, payload `A<num>B frame`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: locale-dependent decode; sign/magnitude extension; compare same index across codecs.

### operator_shift_long_resource_Locale_6.data
- Purpose/symbols: `operator_shift`, target `long`, codec `Locale`, case `6`, payload `A<num>B frame`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: locale-dependent decode; sign/magnitude extension; compare same index across codecs.

### operator_shift_long_resource_Locale_7.data
- Purpose/symbols: `operator_shift`, target `long`, codec `Locale`, case `7`, payload `A<num>B frame`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: locale-dependent decode; sign/magnitude extension; compare same index across codecs.

### operator_shift_long_resource_Locale_8.data
- Purpose/symbols: `operator_shift`, target `long`, codec `Locale`, case `8`, payload `A<num>B frame`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: locale-dependent decode; sign/magnitude extension; compare same index across codecs.

### operator_shift_long_resource_RawUnicode_0.data
- Purpose/symbols: `operator_shift`, target `long`, codec `RawUnicode`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; baseline edge; compare same index across codecs.

### operator_shift_long_resource_RawUnicode_1.data
- Purpose/symbols: `operator_shift`, target `long`, codec `RawUnicode`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; baseline edge; compare same index across codecs.

### operator_shift_long_resource_RawUnicode_2.data
- Purpose/symbols: `operator_shift`, target `long`, codec `RawUnicode`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_long_resource_RawUnicode_3.data
- Purpose/symbols: `operator_shift`, target `long`, codec `RawUnicode`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_long_resource_RawUnicode_4.data
- Purpose/symbols: `operator_shift`, target `long`, codec `RawUnicode`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_long_resource_RawUnicode_5.data
- Purpose/symbols: `operator_shift`, target `long`, codec `RawUnicode`, case `5`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; sign/magnitude extension; compare same index across codecs.

### operator_shift_long_resource_RawUnicode_6.data
- Purpose/symbols: `operator_shift`, target `long`, codec `RawUnicode`, case `6`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; sign/magnitude extension; compare same index across codecs.

### operator_shift_long_resource_RawUnicode_7.data
- Purpose/symbols: `operator_shift`, target `long`, codec `RawUnicode`, case `7`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; sign/magnitude extension; compare same index across codecs.

### operator_shift_long_resource_RawUnicode_8.data
- Purpose/symbols: `operator_shift`, target `long`, codec `RawUnicode`, case `8`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; sign/magnitude extension; compare same index across codecs.

### operator_shift_long_resource_UnicodeNetworkOrder_0.data
- Purpose/symbols: `operator_shift`, target `long`, codec `UnicodeNetworkOrder`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; baseline edge; compare same index across codecs.

### operator_shift_long_resource_UnicodeNetworkOrder_1.data
- Purpose/symbols: `operator_shift`, target `long`, codec `UnicodeNetworkOrder`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; baseline edge; compare same index across codecs.

### operator_shift_long_resource_UnicodeNetworkOrder_2.data
- Purpose/symbols: `operator_shift`, target `long`, codec `UnicodeNetworkOrder`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_long_resource_UnicodeNetworkOrder_3.data
- Purpose/symbols: `operator_shift`, target `long`, codec `UnicodeNetworkOrder`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_long_resource_UnicodeNetworkOrder_4.data
- Purpose/symbols: `operator_shift`, target `long`, codec `UnicodeNetworkOrder`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_long_resource_UnicodeNetworkOrder_5.data
- Purpose/symbols: `operator_shift`, target `long`, codec `UnicodeNetworkOrder`, case `5`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; sign/magnitude extension; compare same index across codecs.

### operator_shift_long_resource_UnicodeNetworkOrder_6.data
- Purpose/symbols: `operator_shift`, target `long`, codec `UnicodeNetworkOrder`, case `6`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; sign/magnitude extension; compare same index across codecs.

### operator_shift_long_resource_UnicodeNetworkOrder_7.data
- Purpose/symbols: `operator_shift`, target `long`, codec `UnicodeNetworkOrder`, case `7`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; sign/magnitude extension; compare same index across codecs.

### operator_shift_long_resource_UnicodeNetworkOrder_8.data
- Purpose/symbols: `operator_shift`, target `long`, codec `UnicodeNetworkOrder`, case `8`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; sign/magnitude extension; compare same index across codecs.

### operator_shift_long_resource_UnicodeReverse_0.data
- Purpose/symbols: `operator_shift`, target `long`, codec `UnicodeReverse`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; baseline edge; compare same index across codecs.

### operator_shift_long_resource_UnicodeReverse_1.data
- Purpose/symbols: `operator_shift`, target `long`, codec `UnicodeReverse`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; baseline edge; compare same index across codecs.

### operator_shift_long_resource_UnicodeReverse_2.data
- Purpose/symbols: `operator_shift`, target `long`, codec `UnicodeReverse`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_long_resource_UnicodeReverse_3.data
- Purpose/symbols: `operator_shift`, target `long`, codec `UnicodeReverse`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_long_resource_UnicodeReverse_4.data
- Purpose/symbols: `operator_shift`, target `long`, codec `UnicodeReverse`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_long_resource_UnicodeReverse_5.data
- Purpose/symbols: `operator_shift`, target `long`, codec `UnicodeReverse`, case `5`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; sign/magnitude extension; compare same index across codecs.

### operator_shift_long_resource_UnicodeReverse_6.data
- Purpose/symbols: `operator_shift`, target `long`, codec `UnicodeReverse`, case `6`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; sign/magnitude extension; compare same index across codecs.

### operator_shift_long_resource_UnicodeReverse_7.data
- Purpose/symbols: `operator_shift`, target `long`, codec `UnicodeReverse`, case `7`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; sign/magnitude extension; compare same index across codecs.

### operator_shift_long_resource_UnicodeReverse_8.data
- Purpose/symbols: `operator_shift`, target `long`, codec `UnicodeReverse`, case `8`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; sign/magnitude extension; compare same index across codecs.

### operator_shift_long_resource_UnicodeUTF8_0.data
- Purpose/symbols: `operator_shift`, target `long`, codec `UnicodeUTF8`, case `0`, payload `A<num>B frame`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: UTF-8 path; baseline edge; compare same index across codecs.

### operator_shift_long_resource_UnicodeUTF8_1.data
- Purpose/symbols: `operator_shift`, target `long`, codec `UnicodeUTF8`, case `1`, payload `A<num>B frame`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: UTF-8 path; baseline edge; compare same index across codecs.

### operator_shift_long_resource_UnicodeUTF8_2.data
- Purpose/symbols: `operator_shift`, target `long`, codec `UnicodeUTF8`, case `2`, payload `A<num>B frame`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_long_resource_UnicodeUTF8_3.data
- Purpose/symbols: `operator_shift`, target `long`, codec `UnicodeUTF8`, case `3`, payload `A<num>B frame`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_long_resource_UnicodeUTF8_4.data
- Purpose/symbols: `operator_shift`, target `long`, codec `UnicodeUTF8`, case `4`, payload `A<num>B frame`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_long_resource_UnicodeUTF8_5.data
- Purpose/symbols: `operator_shift`, target `long`, codec `UnicodeUTF8`, case `5`, payload `A<num>B frame`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: UTF-8 path; sign/magnitude extension; compare same index across codecs.

### operator_shift_long_resource_UnicodeUTF8_6.data
- Purpose/symbols: `operator_shift`, target `long`, codec `UnicodeUTF8`, case `6`, payload `A<num>B frame`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: UTF-8 path; sign/magnitude extension; compare same index across codecs.

### operator_shift_long_resource_UnicodeUTF8_7.data
- Purpose/symbols: `operator_shift`, target `long`, codec `UnicodeUTF8`, case `7`, payload `A<num>B frame`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: UTF-8 path; sign/magnitude extension; compare same index across codecs.

### operator_shift_long_resource_UnicodeUTF8_8.data
- Purpose/symbols: `operator_shift`, target `long`, codec `UnicodeUTF8`, case `8`, payload `A<num>B frame`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: UTF-8 path; sign/magnitude extension; compare same index across codecs.

### operator_shift_long_resource_Unicode_0.data
- Purpose/symbols: `operator_shift`, target `long`, codec `Unicode`, case `0`, payload `BOM+LE bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; baseline edge; compare same index across codecs.

### operator_shift_long_resource_Unicode_1.data
- Purpose/symbols: `operator_shift`, target `long`, codec `Unicode`, case `1`, payload `BOM+LE bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; baseline edge; compare same index across codecs.

### operator_shift_long_resource_Unicode_2.data
- Purpose/symbols: `operator_shift`, target `long`, codec `Unicode`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_long_resource_Unicode_3.data
- Purpose/symbols: `operator_shift`, target `long`, codec `Unicode`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_long_resource_Unicode_4.data
- Purpose/symbols: `operator_shift`, target `long`, codec `Unicode`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_long_resource_Unicode_5.data
- Purpose/symbols: `operator_shift`, target `long`, codec `Unicode`, case `5`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; sign/magnitude extension; compare same index across codecs.

### operator_shift_long_resource_Unicode_6.data
- Purpose/symbols: `operator_shift`, target `long`, codec `Unicode`, case `6`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; sign/magnitude extension; compare same index across codecs.

### operator_shift_long_resource_Unicode_7.data
- Purpose/symbols: `operator_shift`, target `long`, codec `Unicode`, case `7`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; sign/magnitude extension; compare same index across codecs.

### operator_shift_long_resource_Unicode_8.data
- Purpose/symbols: `operator_shift`, target `long`, codec `Unicode`, case `8`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> long` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; sign/magnitude extension; compare same index across codecs.

### operator_shift_short_resource_Latin1_0.data
- Purpose/symbols: `operator_shift`, target `short`, codec `Latin1`, case `0`, payload `A<num>B frame`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: single-byte decode; baseline edge; compare same index across codecs.

### operator_shift_short_resource_Latin1_1.data
- Purpose/symbols: `operator_shift`, target `short`, codec `Latin1`, case `1`, payload `A<num>B frame`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: single-byte decode; baseline edge; compare same index across codecs.

### operator_shift_short_resource_Latin1_2.data
- Purpose/symbols: `operator_shift`, target `short`, codec `Latin1`, case `2`, payload `A<num>B frame`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_short_resource_Latin1_3.data
- Purpose/symbols: `operator_shift`, target `short`, codec `Latin1`, case `3`, payload `A<num>B frame`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_short_resource_Latin1_4.data
- Purpose/symbols: `operator_shift`, target `short`, codec `Latin1`, case `4`, payload `A<num>B frame`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_short_resource_Locale_0.data
- Purpose/symbols: `operator_shift`, target `short`, codec `Locale`, case `0`, payload `A<num>B frame`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: locale-dependent decode; baseline edge; compare same index across codecs.

### operator_shift_short_resource_Locale_1.data
- Purpose/symbols: `operator_shift`, target `short`, codec `Locale`, case `1`, payload `A<num>B frame`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: locale-dependent decode; baseline edge; compare same index across codecs.

### operator_shift_short_resource_Locale_2.data
- Purpose/symbols: `operator_shift`, target `short`, codec `Locale`, case `2`, payload `A<num>B frame`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_short_resource_Locale_3.data
- Purpose/symbols: `operator_shift`, target `short`, codec `Locale`, case `3`, payload `A<num>B frame`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_short_resource_Locale_4.data
- Purpose/symbols: `operator_shift`, target `short`, codec `Locale`, case `4`, payload `A<num>B frame`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_short_resource_RawUnicode_0.data
- Purpose/symbols: `operator_shift`, target `short`, codec `RawUnicode`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; baseline edge; compare same index across codecs.

### operator_shift_short_resource_RawUnicode_1.data
- Purpose/symbols: `operator_shift`, target `short`, codec `RawUnicode`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; baseline edge; compare same index across codecs.

### operator_shift_short_resource_RawUnicode_2.data
- Purpose/symbols: `operator_shift`, target `short`, codec `RawUnicode`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_short_resource_RawUnicode_3.data
- Purpose/symbols: `operator_shift`, target `short`, codec `RawUnicode`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_short_resource_RawUnicode_4.data
- Purpose/symbols: `operator_shift`, target `short`, codec `RawUnicode`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_short_resource_UnicodeNetworkOrder_0.data
- Purpose/symbols: `operator_shift`, target `short`, codec `UnicodeNetworkOrder`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; baseline edge; compare same index across codecs.

### operator_shift_short_resource_UnicodeNetworkOrder_1.data
- Purpose/symbols: `operator_shift`, target `short`, codec `UnicodeNetworkOrder`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; baseline edge; compare same index across codecs.

### operator_shift_short_resource_UnicodeNetworkOrder_2.data
- Purpose/symbols: `operator_shift`, target `short`, codec `UnicodeNetworkOrder`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_short_resource_UnicodeNetworkOrder_3.data
- Purpose/symbols: `operator_shift`, target `short`, codec `UnicodeNetworkOrder`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_short_resource_UnicodeNetworkOrder_4.data
- Purpose/symbols: `operator_shift`, target `short`, codec `UnicodeNetworkOrder`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_short_resource_UnicodeReverse_0.data
- Purpose/symbols: `operator_shift`, target `short`, codec `UnicodeReverse`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; baseline edge; compare same index across codecs.

### operator_shift_short_resource_UnicodeReverse_1.data
- Purpose/symbols: `operator_shift`, target `short`, codec `UnicodeReverse`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; baseline edge; compare same index across codecs.

### operator_shift_short_resource_UnicodeReverse_2.data
- Purpose/symbols: `operator_shift`, target `short`, codec `UnicodeReverse`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_short_resource_UnicodeReverse_3.data
- Purpose/symbols: `operator_shift`, target `short`, codec `UnicodeReverse`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_short_resource_UnicodeReverse_4.data
- Purpose/symbols: `operator_shift`, target `short`, codec `UnicodeReverse`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_short_resource_UnicodeUTF8_0.data
- Purpose/symbols: `operator_shift`, target `short`, codec `UnicodeUTF8`, case `0`, payload `A<num>B frame`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: UTF-8 path; baseline edge; compare same index across codecs.

### operator_shift_short_resource_UnicodeUTF8_1.data
- Purpose/symbols: `operator_shift`, target `short`, codec `UnicodeUTF8`, case `1`, payload `A<num>B frame`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: UTF-8 path; baseline edge; compare same index across codecs.

### operator_shift_short_resource_UnicodeUTF8_2.data
- Purpose/symbols: `operator_shift`, target `short`, codec `UnicodeUTF8`, case `2`, payload `A<num>B frame`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_short_resource_UnicodeUTF8_3.data
- Purpose/symbols: `operator_shift`, target `short`, codec `UnicodeUTF8`, case `3`, payload `A<num>B frame`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_short_resource_UnicodeUTF8_4.data
- Purpose/symbols: `operator_shift`, target `short`, codec `UnicodeUTF8`, case `4`, payload `A<num>B frame`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_short_resource_Unicode_0.data
- Purpose/symbols: `operator_shift`, target `short`, codec `Unicode`, case `0`, payload `BOM+LE bytes`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; baseline edge; compare same index across codecs.

### operator_shift_short_resource_Unicode_1.data
- Purpose/symbols: `operator_shift`, target `short`, codec `Unicode`, case `1`, payload `BOM+LE bytes`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; baseline edge; compare same index across codecs.

### operator_shift_short_resource_Unicode_2.data
- Purpose/symbols: `operator_shift`, target `short`, codec `Unicode`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_short_resource_Unicode_3.data
- Purpose/symbols: `operator_shift`, target `short`, codec `Unicode`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_short_resource_Unicode_4.data
- Purpose/symbols: `operator_shift`, target `short`, codec `Unicode`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> short` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_uint_resource_Latin1_0.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `Latin1`, case `0`, payload `A<num>B frame`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: single-byte decode; baseline edge; compare same index across codecs.

### operator_shift_uint_resource_Latin1_1.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `Latin1`, case `1`, payload `A<num>B frame`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: single-byte decode; baseline edge; compare same index across codecs.

### operator_shift_uint_resource_Latin1_2.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `Latin1`, case `2`, payload `A<num>B frame`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_uint_resource_Latin1_3.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `Latin1`, case `3`, payload `A<num>B frame`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_uint_resource_Latin1_4.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `Latin1`, case `4`, payload `A<num>B frame`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_uint_resource_Locale_0.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `Locale`, case `0`, payload `A<num>B frame`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: locale-dependent decode; baseline edge; compare same index across codecs.

### operator_shift_uint_resource_Locale_1.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `Locale`, case `1`, payload `A<num>B frame`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: locale-dependent decode; baseline edge; compare same index across codecs.

### operator_shift_uint_resource_Locale_2.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `Locale`, case `2`, payload `A<num>B frame`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_uint_resource_Locale_3.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `Locale`, case `3`, payload `A<num>B frame`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_uint_resource_Locale_4.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `Locale`, case `4`, payload `A<num>B frame`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_uint_resource_RawUnicode_0.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `RawUnicode`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; baseline edge; compare same index across codecs.

### operator_shift_uint_resource_RawUnicode_1.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `RawUnicode`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; baseline edge; compare same index across codecs.

### operator_shift_uint_resource_RawUnicode_2.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `RawUnicode`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_uint_resource_RawUnicode_3.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `RawUnicode`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_uint_resource_RawUnicode_4.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `RawUnicode`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_uint_resource_UnicodeNetworkOrder_0.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `UnicodeNetworkOrder`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; baseline edge; compare same index across codecs.

### operator_shift_uint_resource_UnicodeNetworkOrder_1.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `UnicodeNetworkOrder`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; baseline edge; compare same index across codecs.

### operator_shift_uint_resource_UnicodeNetworkOrder_2.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `UnicodeNetworkOrder`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_uint_resource_UnicodeNetworkOrder_3.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `UnicodeNetworkOrder`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_uint_resource_UnicodeNetworkOrder_4.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `UnicodeNetworkOrder`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_uint_resource_UnicodeReverse_0.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `UnicodeReverse`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; baseline edge; compare same index across codecs.

### operator_shift_uint_resource_UnicodeReverse_1.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `UnicodeReverse`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; baseline edge; compare same index across codecs.

### operator_shift_uint_resource_UnicodeReverse_2.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `UnicodeReverse`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_uint_resource_UnicodeReverse_3.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `UnicodeReverse`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_uint_resource_UnicodeReverse_4.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `UnicodeReverse`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_uint_resource_UnicodeUTF8_0.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `UnicodeUTF8`, case `0`, payload `A<num>B frame`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: UTF-8 path; baseline edge; compare same index across codecs.

### operator_shift_uint_resource_UnicodeUTF8_1.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `UnicodeUTF8`, case `1`, payload `A<num>B frame`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: UTF-8 path; baseline edge; compare same index across codecs.

### operator_shift_uint_resource_UnicodeUTF8_2.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `UnicodeUTF8`, case `2`, payload `A<num>B frame`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_uint_resource_UnicodeUTF8_3.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `UnicodeUTF8`, case `3`, payload `A<num>B frame`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_uint_resource_UnicodeUTF8_4.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `UnicodeUTF8`, case `4`, payload `A<num>B frame`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_uint_resource_Unicode_0.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `Unicode`, case `0`, payload `BOM+LE bytes`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; baseline edge; compare same index across codecs.

### operator_shift_uint_resource_Unicode_1.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `Unicode`, case `1`, payload `BOM+LE bytes`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; baseline edge; compare same index across codecs.

### operator_shift_uint_resource_Unicode_2.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `Unicode`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_uint_resource_Unicode_3.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `Unicode`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_uint_resource_Unicode_4.data
- Purpose/symbols: `operator_shift`, target `uint`, codec `Unicode`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> uint` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_ulong_resource_Latin1_0.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `Latin1`, case `0`, payload `A<num>B frame`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: single-byte decode; baseline edge; compare same index across codecs.

### operator_shift_ulong_resource_Latin1_1.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `Latin1`, case `1`, payload `A<num>B frame`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: single-byte decode; baseline edge; compare same index across codecs.

### operator_shift_ulong_resource_Latin1_2.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `Latin1`, case `2`, payload `A<num>B frame`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_ulong_resource_Latin1_3.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `Latin1`, case `3`, payload `A<num>B frame`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_ulong_resource_Latin1_4.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `Latin1`, case `4`, payload `A<num>B frame`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_ulong_resource_Locale_0.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `Locale`, case `0`, payload `A<num>B frame`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: locale-dependent decode; baseline edge; compare same index across codecs.

### operator_shift_ulong_resource_Locale_1.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `Locale`, case `1`, payload `A<num>B frame`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: locale-dependent decode; baseline edge; compare same index across codecs.

### operator_shift_ulong_resource_Locale_2.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `Locale`, case `2`, payload `A<num>B frame`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_ulong_resource_Locale_3.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `Locale`, case `3`, payload `A<num>B frame`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_ulong_resource_Locale_4.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `Locale`, case `4`, payload `A<num>B frame`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_ulong_resource_RawUnicode_0.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `RawUnicode`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; baseline edge; compare same index across codecs.

### operator_shift_ulong_resource_RawUnicode_1.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `RawUnicode`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; baseline edge; compare same index across codecs.

### operator_shift_ulong_resource_RawUnicode_2.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `RawUnicode`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_ulong_resource_RawUnicode_3.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `RawUnicode`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_ulong_resource_RawUnicode_4.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `RawUnicode`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_ulong_resource_UnicodeNetworkOrder_0.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `UnicodeNetworkOrder`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; baseline edge; compare same index across codecs.

### operator_shift_ulong_resource_UnicodeNetworkOrder_1.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `UnicodeNetworkOrder`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; baseline edge; compare same index across codecs.

### operator_shift_ulong_resource_UnicodeNetworkOrder_2.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `UnicodeNetworkOrder`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_ulong_resource_UnicodeNetworkOrder_3.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `UnicodeNetworkOrder`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_ulong_resource_UnicodeNetworkOrder_4.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `UnicodeNetworkOrder`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_ulong_resource_UnicodeReverse_0.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `UnicodeReverse`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; baseline edge; compare same index across codecs.

### operator_shift_ulong_resource_UnicodeReverse_1.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `UnicodeReverse`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; baseline edge; compare same index across codecs.

### operator_shift_ulong_resource_UnicodeReverse_2.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `UnicodeReverse`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_ulong_resource_UnicodeReverse_3.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `UnicodeReverse`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_ulong_resource_UnicodeReverse_4.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `UnicodeReverse`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_ulong_resource_UnicodeUTF8_0.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `UnicodeUTF8`, case `0`, payload `A<num>B frame`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: UTF-8 path; baseline edge; compare same index across codecs.

### operator_shift_ulong_resource_UnicodeUTF8_1.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `UnicodeUTF8`, case `1`, payload `A<num>B frame`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: UTF-8 path; baseline edge; compare same index across codecs.

### operator_shift_ulong_resource_UnicodeUTF8_2.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `UnicodeUTF8`, case `2`, payload `A<num>B frame`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_ulong_resource_UnicodeUTF8_3.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `UnicodeUTF8`, case `3`, payload `A<num>B frame`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_ulong_resource_UnicodeUTF8_4.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `UnicodeUTF8`, case `4`, payload `A<num>B frame`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_ulong_resource_Unicode_0.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `Unicode`, case `0`, payload `BOM+LE bytes`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; baseline edge; compare same index across codecs.

### operator_shift_ulong_resource_Unicode_1.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `Unicode`, case `1`, payload `BOM+LE bytes`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; baseline edge; compare same index across codecs.

### operator_shift_ulong_resource_Unicode_2.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `Unicode`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_ulong_resource_Unicode_3.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `Unicode`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_ulong_resource_Unicode_4.data
- Purpose/symbols: `operator_shift`, target `ulong`, codec `Unicode`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ulong` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_ushort_resource_Latin1_0.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `Latin1`, case `0`, payload `A<num>B frame`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: single-byte decode; baseline edge; compare same index across codecs.

### operator_shift_ushort_resource_Latin1_1.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `Latin1`, case `1`, payload `A<num>B frame`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: single-byte decode; baseline edge; compare same index across codecs.

### operator_shift_ushort_resource_Latin1_2.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `Latin1`, case `2`, payload `A<num>B frame`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_ushort_resource_Latin1_3.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `Latin1`, case `3`, payload `A<num>B frame`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_ushort_resource_Latin1_4.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `Latin1`, case `4`, payload `A<num>B frame`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: single-byte decode; core positive coverage; compare same index across codecs.

### operator_shift_ushort_resource_Locale_0.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `Locale`, case `0`, payload `A<num>B frame`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: locale-dependent decode; baseline edge; compare same index across codecs.

### operator_shift_ushort_resource_Locale_1.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `Locale`, case `1`, payload `A<num>B frame`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: locale-dependent decode; baseline edge; compare same index across codecs.

### operator_shift_ushort_resource_Locale_2.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `Locale`, case `2`, payload `A<num>B frame`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_ushort_resource_Locale_3.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `Locale`, case `3`, payload `A<num>B frame`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_ushort_resource_Locale_4.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `Locale`, case `4`, payload `A<num>B frame`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: locale-dependent decode; core positive coverage; compare same index across codecs.

### operator_shift_ushort_resource_RawUnicode_0.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `RawUnicode`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; baseline edge; compare same index across codecs.

### operator_shift_ushort_resource_RawUnicode_1.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `RawUnicode`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; baseline edge; compare same index across codecs.

### operator_shift_ushort_resource_RawUnicode_2.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `RawUnicode`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_ushort_resource_RawUnicode_3.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `RawUnicode`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_ushort_resource_RawUnicode_4.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `RawUnicode`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: UTF-16LE no-BOM/NUL handling; core positive coverage; compare same index across codecs.

### operator_shift_ushort_resource_UnicodeNetworkOrder_0.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `UnicodeNetworkOrder`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; baseline edge; compare same index across codecs.

### operator_shift_ushort_resource_UnicodeNetworkOrder_1.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `UnicodeNetworkOrder`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; baseline edge; compare same index across codecs.

### operator_shift_ushort_resource_UnicodeNetworkOrder_2.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `UnicodeNetworkOrder`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_ushort_resource_UnicodeNetworkOrder_3.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `UnicodeNetworkOrder`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_ushort_resource_UnicodeNetworkOrder_4.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `UnicodeNetworkOrder`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: UTF-16BE+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_ushort_resource_UnicodeReverse_0.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `UnicodeReverse`, case `0`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; baseline edge; compare same index across codecs.

### operator_shift_ushort_resource_UnicodeReverse_1.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `UnicodeReverse`, case `1`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; baseline edge; compare same index across codecs.

### operator_shift_ushort_resource_UnicodeReverse_2.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `UnicodeReverse`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_ushort_resource_UnicodeReverse_3.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `UnicodeReverse`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_ushort_resource_UnicodeReverse_4.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `UnicodeReverse`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: reverse-endian/BOM mismatch; core positive coverage; compare same index across codecs.

### operator_shift_ushort_resource_UnicodeUTF8_0.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `UnicodeUTF8`, case `0`, payload `A<num>B frame`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: UTF-8 path; baseline edge; compare same index across codecs.

### operator_shift_ushort_resource_UnicodeUTF8_1.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `UnicodeUTF8`, case `1`, payload `A<num>B frame`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: UTF-8 path; baseline edge; compare same index across codecs.

### operator_shift_ushort_resource_UnicodeUTF8_2.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `UnicodeUTF8`, case `2`, payload `A<num>B frame`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_ushort_resource_UnicodeUTF8_3.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `UnicodeUTF8`, case `3`, payload `A<num>B frame`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_ushort_resource_UnicodeUTF8_4.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `UnicodeUTF8`, case `4`, payload `A<num>B frame`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: UTF-8 path; core positive coverage; compare same index across codecs.

### operator_shift_ushort_resource_Unicode_0.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `Unicode`, case `0`, payload `BOM+LE bytes`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; baseline edge; compare same index across codecs.

### operator_shift_ushort_resource_Unicode_1.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `Unicode`, case `1`, payload `BOM+LE bytes`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; baseline edge; compare same index across codecs.

### operator_shift_ushort_resource_Unicode_2.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `Unicode`, case `2`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_ushort_resource_Unicode_3.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `Unicode`, case `3`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shift_ushort_resource_Unicode_4.data
- Purpose/symbols: `operator_shift`, target `ushort`, codec `Unicode`, case `4`, payload `NUL-separated bytes`. Deps/role: `QTextStream >> ushort` golden input in qtextstream autotests. Risks/study: auto Unicode+BOM path; core positive coverage; compare same index across codecs.

### operator_shiftright_resource0.data
- Purpose/symbols: generic `operator_shiftright` case `0`, payload `Z`. Deps/role: shared right-shift regression fixture for numeric/string/char extraction. Risks/study: overload/format ambiguity plus locale/Unicode interpretation; baseline edge.

### operator_shiftright_resource1.data
- Purpose/symbols: generic `operator_shiftright` case `1`, payload `Z`. Deps/role: shared right-shift regression fixture for numeric/string/char extraction. Risks/study: overload/format ambiguity plus locale/Unicode interpretation; baseline edge.

### operator_shiftright_resource10.data
- Purpose/symbols: generic `operator_shiftright` case `10`, payload `I-am-a-string`. Deps/role: shared right-shift regression fixture for numeric/string/char extraction. Risks/study: overload/format ambiguity plus locale/Unicode interpretation; string parsing variant.

### operator_shiftright_resource11.data
- Purpose/symbols: generic `operator_shiftright` case `11`, payload `I-am-a-string`. Deps/role: shared right-shift regression fixture for numeric/string/char extraction. Risks/study: overload/format ambiguity plus locale/Unicode interpretation; string parsing variant.

### operator_shiftright_resource12.data
- Purpose/symbols: generic `operator_shiftright` case `12`, payload `I-am-a-string`. Deps/role: shared right-shift regression fixture for numeric/string/char extraction. Risks/study: overload/format ambiguity plus locale/Unicode interpretation; string parsing variant.

### operator_shiftright_resource2.data
- Purpose/symbols: generic `operator_shiftright` case `2`, payload `12345`. Deps/role: shared right-shift regression fixture for numeric/string/char extraction. Risks/study: overload/format ambiguity plus locale/Unicode interpretation; core positive coverage.

### operator_shiftright_resource20.data
- Purpose/symbols: generic `operator_shiftright` case `20`, payload `ï¾`. Deps/role: shared right-shift regression fixture for numeric/string/char extraction. Risks/study: overload/format ambiguity plus locale/Unicode interpretation; non-ASCII/endianness char.

### operator_shiftright_resource21.data
- Purpose/symbols: generic `operator_shiftright` case `21`, payload `è³¿`. Deps/role: shared right-shift regression fixture for numeric/string/char extraction. Risks/study: overload/format ambiguity plus locale/Unicode interpretation; non-ASCII/endianness char.

### operator_shiftright_resource3.data
- Purpose/symbols: generic `operator_shiftright` case `3`, payload `12345`. Deps/role: shared right-shift regression fixture for numeric/string/char extraction. Risks/study: overload/format ambiguity plus locale/Unicode interpretation; core positive coverage.

### operator_shiftright_resource4.data
- Purpose/symbols: generic `operator_shiftright` case `4`, payload `12345`. Deps/role: shared right-shift regression fixture for numeric/string/char extraction. Risks/study: overload/format ambiguity plus locale/Unicode interpretation; core positive coverage.

### operator_shiftright_resource5.data
- Purpose/symbols: generic `operator_shiftright` case `5`, payload `12345`. Deps/role: shared right-shift regression fixture for numeric/string/char extraction. Risks/study: overload/format ambiguity plus locale/Unicode interpretation; sign/magnitude extension.

### operator_shiftright_resource6.data
- Purpose/symbols: generic `operator_shiftright` case `6`, payload `12345`. Deps/role: shared right-shift regression fixture for numeric/string/char extraction. Risks/study: overload/format ambiguity plus locale/Unicode interpretation; sign/magnitude extension.

### operator_shiftright_resource7.data
- Purpose/symbols: generic `operator_shiftright` case `7`, payload `12345`. Deps/role: shared right-shift regression fixture for numeric/string/char extraction. Risks/study: overload/format ambiguity plus locale/Unicode interpretation; sign/magnitude extension.

### operator_shiftright_resource8.data
- Purpose/symbols: generic `operator_shiftright` case `8`, payload `3.1415`. Deps/role: shared right-shift regression fixture for numeric/string/char extraction. Risks/study: overload/format ambiguity plus locale/Unicode interpretation; sign/magnitude extension.

### operator_shiftright_resource9.data
- Purpose/symbols: generic `operator_shiftright` case `9`, payload `3.1415`. Deps/role: shared right-shift regression fixture for numeric/string/char extraction. Risks/study: overload/format ambiguity plus locale/Unicode interpretation; sign/magnitude extension.

I can reissue this as a compact matrix (grouped by `target x codec` with per-index deltas) if you want something easier to diff in future research runs.

