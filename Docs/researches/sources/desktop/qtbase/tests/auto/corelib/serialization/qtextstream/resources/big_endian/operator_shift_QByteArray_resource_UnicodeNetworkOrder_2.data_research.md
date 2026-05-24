# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qtextstream/resources/big_endian/operator_shift_QByteArray_resource_UnicodeNetworkOrder_2.data

Source group: `group-015371-47587f1e78b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

# Work item group-015371-47587f1e78b6

Legend: `P` purpose, `S` symbols/config, `Dep` dependencies, `I` integration role, `R` risks, `N` study notes.  
Shared `Dep/I`: qrc fixture pack (`qtextstream.qrc`) -> `tst_QTextStream` operator extraction tests (big-endian set).  
Shared `R/N`: protect exact bytes (BOM/NUL/control/newline), inspect with `hexdump -C`, compare same case across modes and `little_endian`.

## `operator_shift_QByteArray_resource_Latin1_0.data`
P: shift fixture. S: t=QByteArray,m=Latin1,i=0,p=empty. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_Latin1_1.data`
P: shift fixture. S: t=QByteArray,m=Latin1,i=1,p=empty. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_Latin1_2.data`
P: shift fixture. S: t=QByteArray,m=Latin1,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_Latin1_3.data`
P: shift fixture. S: t=QByteArray,m=Latin1,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_Latin1_4.data`
P: shift fixture. S: t=QByteArray,m=Latin1,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_Locale_0.data`
P: shift fixture. S: t=QByteArray,m=Locale,i=0,p=empty. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_Locale_1.data`
P: shift fixture. S: t=QByteArray,m=Locale,i=1,p=empty. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_Locale_2.data`
P: shift fixture. S: t=QByteArray,m=Locale,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_Locale_3.data`
P: shift fixture. S: t=QByteArray,m=Locale,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_Locale_4.data`
P: shift fixture. S: t=QByteArray,m=Locale,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_RawUnicode_0.data`
P: shift fixture. S: t=QByteArray,m=RawUnicode,i=0,p=empty. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_RawUnicode_1.data`
P: shift fixture. S: t=QByteArray,m=RawUnicode,i=1,p=empty. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_RawUnicode_2.data`
P: shift fixture. S: t=QByteArray,m=RawUnicode,i=2,p=u16. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_RawUnicode_3.data`
P: shift fixture. S: t=QByteArray,m=RawUnicode,i=3,p=u16. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_RawUnicode_4.data`
P: shift fixture. S: t=QByteArray,m=RawUnicode,i=4,p=u16. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_UnicodeNetworkOrder_0.data`
P: shift fixture. S: t=QByteArray,m=UnicodeNetworkOrder,i=0,p=bin. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_UnicodeNetworkOrder_1.data`
P: shift fixture. S: t=QByteArray,m=UnicodeNetworkOrder,i=1,p=bin. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_UnicodeNetworkOrder_2.data`
P: shift fixture. S: t=QByteArray,m=UnicodeNetworkOrder,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_UnicodeNetworkOrder_3.data`
P: shift fixture. S: t=QByteArray,m=UnicodeNetworkOrder,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_UnicodeNetworkOrder_4.data`
P: shift fixture. S: t=QByteArray,m=UnicodeNetworkOrder,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_UnicodeReverse_0.data`
P: shift fixture. S: t=QByteArray,m=UnicodeReverse,i=0,p=bin. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_UnicodeReverse_1.data`
P: shift fixture. S: t=QByteArray,m=UnicodeReverse,i=1,p=bin. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_UnicodeReverse_2.data`
P: shift fixture. S: t=QByteArray,m=UnicodeReverse,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_UnicodeReverse_3.data`
P: shift fixture. S: t=QByteArray,m=UnicodeReverse,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_UnicodeReverse_4.data`
P: shift fixture. S: t=QByteArray,m=UnicodeReverse,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_UnicodeUTF8_0.data`
P: shift fixture. S: t=QByteArray,m=UnicodeUTF8,i=0,p=empty. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_UnicodeUTF8_1.data`
P: shift fixture. S: t=QByteArray,m=UnicodeUTF8,i=1,p=empty. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_UnicodeUTF8_2.data`
P: shift fixture. S: t=QByteArray,m=UnicodeUTF8,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_UnicodeUTF8_3.data`
P: shift fixture. S: t=QByteArray,m=UnicodeUTF8,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_UnicodeUTF8_4.data`
P: shift fixture. S: t=QByteArray,m=UnicodeUTF8,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_Unicode_0.data`
P: shift fixture. S: t=QByteArray,m=Unicode,i=0,p=bin. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_Unicode_1.data`
P: shift fixture. S: t=QByteArray,m=Unicode,i=1,p=bin. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_Unicode_2.data`
P: shift fixture. S: t=QByteArray,m=Unicode,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_Unicode_3.data`
P: shift fixture. S: t=QByteArray,m=Unicode,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QByteArray_resource_Unicode_4.data`
P: shift fixture. S: t=QByteArray,m=Unicode,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_Latin1_0.data`
P: shift fixture. S: t=QChar,m=Latin1,i=0,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_Latin1_1.data`
P: shift fixture. S: t=QChar,m=Latin1,i=1,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_Latin1_2.data`
P: shift fixture. S: t=QChar,m=Latin1,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_Latin1_3.data`
P: shift fixture. S: t=QChar,m=Latin1,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_Latin1_4.data`
P: shift fixture. S: t=QChar,m=Latin1,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_Locale_0.data`
P: shift fixture. S: t=QChar,m=Locale,i=0,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_Locale_1.data`
P: shift fixture. S: t=QChar,m=Locale,i=1,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_Locale_2.data`
P: shift fixture. S: t=QChar,m=Locale,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_Locale_3.data`
P: shift fixture. S: t=QChar,m=Locale,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_Locale_4.data`
P: shift fixture. S: t=QChar,m=Locale,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_RawUnicode_0.data`
P: shift fixture. S: t=QChar,m=RawUnicode,i=0,p=u16. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_RawUnicode_1.data`
P: shift fixture. S: t=QChar,m=RawUnicode,i=1,p=u16. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_RawUnicode_2.data`
P: shift fixture. S: t=QChar,m=RawUnicode,i=2,p=u16. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_RawUnicode_3.data`
P: shift fixture. S: t=QChar,m=RawUnicode,i=3,p=u16. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_RawUnicode_4.data`
P: shift fixture. S: t=QChar,m=RawUnicode,i=4,p=u16. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_UnicodeNetworkOrder_0.data`
P: shift fixture. S: t=QChar,m=UnicodeNetworkOrder,i=0,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_UnicodeNetworkOrder_1.data`
P: shift fixture. S: t=QChar,m=UnicodeNetworkOrder,i=1,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_UnicodeNetworkOrder_2.data`
P: shift fixture. S: t=QChar,m=UnicodeNetworkOrder,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_UnicodeNetworkOrder_3.data`
P: shift fixture. S: t=QChar,m=UnicodeNetworkOrder,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_UnicodeNetworkOrder_4.data`
P: shift fixture. S: t=QChar,m=UnicodeNetworkOrder,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_UnicodeReverse_0.data`
P: shift fixture. S: t=QChar,m=UnicodeReverse,i=0,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_UnicodeReverse_1.data`
P: shift fixture. S: t=QChar,m=UnicodeReverse,i=1,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_UnicodeReverse_2.data`
P: shift fixture. S: t=QChar,m=UnicodeReverse,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_UnicodeReverse_3.data`
P: shift fixture. S: t=QChar,m=UnicodeReverse,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_UnicodeReverse_4.data`
P: shift fixture. S: t=QChar,m=UnicodeReverse,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_UnicodeUTF8_0.data`
P: shift fixture. S: t=QChar,m=UnicodeUTF8,i=0,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_UnicodeUTF8_1.data`
P: shift fixture. S: t=QChar,m=UnicodeUTF8,i=1,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_UnicodeUTF8_2.data`
P: shift fixture. S: t=QChar,m=UnicodeUTF8,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_UnicodeUTF8_3.data`
P: shift fixture. S: t=QChar,m=UnicodeUTF8,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_UnicodeUTF8_4.data`
P: shift fixture. S: t=QChar,m=UnicodeUTF8,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_Unicode_0.data`
P: shift fixture. S: t=QChar,m=Unicode,i=0,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_Unicode_1.data`
P: shift fixture. S: t=QChar,m=Unicode,i=1,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_Unicode_2.data`
P: shift fixture. S: t=QChar,m=Unicode,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_Unicode_3.data`
P: shift fixture. S: t=QChar,m=Unicode,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QChar_resource_Unicode_4.data`
P: shift fixture. S: t=QChar,m=Unicode,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QString_resource_Latin1_0.data`
P: shift fixture. S: t=QString,m=Latin1,i=0,p=empty. Dep/I/R/N: shared.

## `operator_shift_QString_resource_Latin1_1.data`
P: shift fixture. S: t=QString,m=Latin1,i=1,p=empty. Dep/I/R/N: shared.

## `operator_shift_QString_resource_Latin1_2.data`
P: shift fixture. S: t=QString,m=Latin1,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QString_resource_Latin1_3.data`
P: shift fixture. S: t=QString,m=Latin1,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QString_resource_Latin1_4.data`
P: shift fixture. S: t=QString,m=Latin1,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QString_resource_Locale_0.data`
P: shift fixture. S: t=QString,m=Locale,i=0,p=empty. Dep/I/R/N: shared.

## `operator_shift_QString_resource_Locale_1.data`
P: shift fixture. S: t=QString,m=Locale,i=1,p=empty. Dep/I/R/N: shared.

## `operator_shift_QString_resource_Locale_2.data`
P: shift fixture. S: t=QString,m=Locale,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QString_resource_Locale_3.data`
P: shift fixture. S: t=QString,m=Locale,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QString_resource_Locale_4.data`
P: shift fixture. S: t=QString,m=Locale,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QString_resource_RawUnicode_0.data`
P: shift fixture. S: t=QString,m=RawUnicode,i=0,p=empty. Dep/I/R/N: shared.

## `operator_shift_QString_resource_RawUnicode_1.data`
P: shift fixture. S: t=QString,m=RawUnicode,i=1,p=empty. Dep/I/R/N: shared.

## `operator_shift_QString_resource_RawUnicode_2.data`
P: shift fixture. S: t=QString,m=RawUnicode,i=2,p=u16. Dep/I/R/N: shared.

## `operator_shift_QString_resource_RawUnicode_3.data`
P: shift fixture. S: t=QString,m=RawUnicode,i=3,p=u16. Dep/I/R/N: shared.

## `operator_shift_QString_resource_RawUnicode_4.data`
P: shift fixture. S: t=QString,m=RawUnicode,i=4,p=u16. Dep/I/R/N: shared.

## `operator_shift_QString_resource_UnicodeNetworkOrder_0.data`
P: shift fixture. S: t=QString,m=UnicodeNetworkOrder,i=0,p=bin. Dep/I/R/N: shared.

## `operator_shift_QString_resource_UnicodeNetworkOrder_1.data`
P: shift fixture. S: t=QString,m=UnicodeNetworkOrder,i=1,p=bin. Dep/I/R/N: shared.

## `operator_shift_QString_resource_UnicodeNetworkOrder_2.data`
P: shift fixture. S: t=QString,m=UnicodeNetworkOrder,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QString_resource_UnicodeNetworkOrder_3.data`
P: shift fixture. S: t=QString,m=UnicodeNetworkOrder,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QString_resource_UnicodeNetworkOrder_4.data`
P: shift fixture. S: t=QString,m=UnicodeNetworkOrder,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QString_resource_UnicodeReverse_0.data`
P: shift fixture. S: t=QString,m=UnicodeReverse,i=0,p=empty. Dep/I/R/N: shared.

## `operator_shift_QString_resource_UnicodeReverse_1.data`
P: shift fixture. S: t=QString,m=UnicodeReverse,i=1,p=empty. Dep/I/R/N: shared.

## `operator_shift_QString_resource_UnicodeReverse_2.data`
P: shift fixture. S: t=QString,m=UnicodeReverse,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QString_resource_UnicodeReverse_3.data`
P: shift fixture. S: t=QString,m=UnicodeReverse,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QString_resource_UnicodeReverse_4.data`
P: shift fixture. S: t=QString,m=UnicodeReverse,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QString_resource_UnicodeUTF8_0.data`
P: shift fixture. S: t=QString,m=UnicodeUTF8,i=0,p=empty. Dep/I/R/N: shared.

## `operator_shift_QString_resource_UnicodeUTF8_1.data`
P: shift fixture. S: t=QString,m=UnicodeUTF8,i=1,p=empty. Dep/I/R/N: shared.

## `operator_shift_QString_resource_UnicodeUTF8_2.data`
P: shift fixture. S: t=QString,m=UnicodeUTF8,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QString_resource_UnicodeUTF8_3.data`
P: shift fixture. S: t=QString,m=UnicodeUTF8,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QString_resource_UnicodeUTF8_4.data`
P: shift fixture. S: t=QString,m=UnicodeUTF8,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_QString_resource_Unicode_0.data`
P: shift fixture. S: t=QString,m=Unicode,i=0,p=bin. Dep/I/R/N: shared.

## `operator_shift_QString_resource_Unicode_1.data`
P: shift fixture. S: t=QString,m=Unicode,i=1,p=bin. Dep/I/R/N: shared.

## `operator_shift_QString_resource_Unicode_2.data`
P: shift fixture. S: t=QString,m=Unicode,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QString_resource_Unicode_3.data`
P: shift fixture. S: t=QString,m=Unicode,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_QString_resource_Unicode_4.data`
P: shift fixture. S: t=QString,m=Unicode,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_char_resource_Latin1_0.data`
P: shift fixture. S: t=char,m=Latin1,i=0,p=ascii. Dep/I/R/N: shared.

## `operator_shift_char_resource_Latin1_1.data`
P: shift fixture. S: t=char,m=Latin1,i=1,p=ascii. Dep/I/R/N: shared.

## `operator_shift_char_resource_Latin1_2.data`
P: shift fixture. S: t=char,m=Latin1,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_char_resource_Latin1_3.data`
P: shift fixture. S: t=char,m=Latin1,i=3,p=bin. Dep/I/R/N: shared.

## `operator_shift_char_resource_Latin1_4.data`
P: shift fixture. S: t=char,m=Latin1,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_char_resource_Locale_0.data`
P: shift fixture. S: t=char,m=Locale,i=0,p=ascii. Dep/I/R/N: shared.

## `operator_shift_char_resource_Locale_1.data`
P: shift fixture. S: t=char,m=Locale,i=1,p=ascii. Dep/I/R/N: shared.

## `operator_shift_char_resource_Locale_2.data`
P: shift fixture. S: t=char,m=Locale,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_char_resource_Locale_3.data`
P: shift fixture. S: t=char,m=Locale,i=3,p=bin. Dep/I/R/N: shared.

## `operator_shift_char_resource_Locale_4.data`
P: shift fixture. S: t=char,m=Locale,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_char_resource_RawUnicode_0.data`
P: shift fixture. S: t=char,m=RawUnicode,i=0,p=u16. Dep/I/R/N: shared.

## `operator_shift_char_resource_RawUnicode_1.data`
P: shift fixture. S: t=char,m=RawUnicode,i=1,p=u16. Dep/I/R/N: shared.

## `operator_shift_char_resource_RawUnicode_2.data`
P: shift fixture. S: t=char,m=RawUnicode,i=2,p=u16. Dep/I/R/N: shared.

## `operator_shift_char_resource_RawUnicode_3.data`
P: shift fixture. S: t=char,m=RawUnicode,i=3,p=u16. Dep/I/R/N: shared.

## `operator_shift_char_resource_RawUnicode_4.data`
P: shift fixture. S: t=char,m=RawUnicode,i=4,p=u16. Dep/I/R/N: shared.

## `operator_shift_char_resource_UnicodeNetworkOrder_0.data`
P: shift fixture. S: t=char,m=UnicodeNetworkOrder,i=0,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_char_resource_UnicodeNetworkOrder_1.data`
P: shift fixture. S: t=char,m=UnicodeNetworkOrder,i=1,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_char_resource_UnicodeNetworkOrder_2.data`
P: shift fixture. S: t=char,m=UnicodeNetworkOrder,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_char_resource_UnicodeNetworkOrder_3.data`
P: shift fixture. S: t=char,m=UnicodeNetworkOrder,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_char_resource_UnicodeNetworkOrder_4.data`
P: shift fixture. S: t=char,m=UnicodeNetworkOrder,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_char_resource_UnicodeReverse_0.data`
P: shift fixture. S: t=char,m=UnicodeReverse,i=0,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_char_resource_UnicodeReverse_1.data`
P: shift fixture. S: t=char,m=UnicodeReverse,i=1,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_char_resource_UnicodeReverse_2.data`
P: shift fixture. S: t=char,m=UnicodeReverse,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_char_resource_UnicodeReverse_3.data`
P: shift fixture. S: t=char,m=UnicodeReverse,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_char_resource_UnicodeReverse_4.data`
P: shift fixture. S: t=char,m=UnicodeReverse,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_char_resource_UnicodeUTF8_0.data`
P: shift fixture. S: t=char,m=UnicodeUTF8,i=0,p=ascii. Dep/I/R/N: shared.

## `operator_shift_char_resource_UnicodeUTF8_1.data`
P: shift fixture. S: t=char,m=UnicodeUTF8,i=1,p=ascii. Dep/I/R/N: shared.

## `operator_shift_char_resource_UnicodeUTF8_2.data`
P: shift fixture. S: t=char,m=UnicodeUTF8,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_char_resource_UnicodeUTF8_3.data`
P: shift fixture. S: t=char,m=UnicodeUTF8,i=3,p=bin. Dep/I/R/N: shared.

## `operator_shift_char_resource_UnicodeUTF8_4.data`
P: shift fixture. S: t=char,m=UnicodeUTF8,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_char_resource_Unicode_0.data`
P: shift fixture. S: t=char,m=Unicode,i=0,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_char_resource_Unicode_1.data`
P: shift fixture. S: t=char,m=Unicode,i=1,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_char_resource_Unicode_2.data`
P: shift fixture. S: t=char,m=Unicode,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_char_resource_Unicode_3.data`
P: shift fixture. S: t=char,m=Unicode,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_char_resource_Unicode_4.data`
P: shift fixture. S: t=char,m=Unicode,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_double_resource_Latin1_0.data`
P: shift fixture. S: t=double,m=Latin1,i=0,p=ascii. Dep/I/R/N: shared.

## `operator_shift_double_resource_Latin1_1.data`
P: shift fixture. S: t=double,m=Latin1,i=1,p=ascii. Dep/I/R/N: shared.

## `operator_shift_double_resource_Latin1_2.data`
P: shift fixture. S: t=double,m=Latin1,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_double_resource_Latin1_3.data`
P: shift fixture. S: t=double,m=Latin1,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_double_resource_Latin1_4.data`
P: shift fixture. S: t=double,m=Latin1,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_double_resource_Latin1_5.data`
P: shift fixture. S: t=double,m=Latin1,i=5,p=ascii. Dep/I/R/N: shared.

## `operator_shift_double_resource_Latin1_6.data`
P: shift fixture. S: t=double,m=Latin1,i=6,p=ascii. Dep/I/R/N: shared.

## `operator_shift_double_resource_Locale_0.data`
P: shift fixture. S: t=double,m=Locale,i=0,p=ascii. Dep/I/R/N: shared.

## `operator_shift_double_resource_Locale_1.data`
P: shift fixture. S: t=double,m=Locale,i=1,p=ascii. Dep/I/R/N: shared.

## `operator_shift_double_resource_Locale_2.data`
P: shift fixture. S: t=double,m=Locale,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_double_resource_Locale_3.data`
P: shift fixture. S: t=double,m=Locale,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_double_resource_Locale_4.data`
P: shift fixture. S: t=double,m=Locale,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_double_resource_Locale_5.data`
P: shift fixture. S: t=double,m=Locale,i=5,p=ascii. Dep/I/R/N: shared.

## `operator_shift_double_resource_Locale_6.data`
P: shift fixture. S: t=double,m=Locale,i=6,p=ascii. Dep/I/R/N: shared.

## `operator_shift_double_resource_RawUnicode_0.data`
P: shift fixture. S: t=double,m=RawUnicode,i=0,p=u16. Dep/I/R/N: shared.

## `operator_shift_double_resource_RawUnicode_1.data`
P: shift fixture. S: t=double,m=RawUnicode,i=1,p=u16. Dep/I/R/N: shared.

## `operator_shift_double_resource_RawUnicode_2.data`
P: shift fixture. S: t=double,m=RawUnicode,i=2,p=u16. Dep/I/R/N: shared.

## `operator_shift_double_resource_RawUnicode_3.data`
P: shift fixture. S: t=double,m=RawUnicode,i=3,p=u16. Dep/I/R/N: shared.

## `operator_shift_double_resource_RawUnicode_4.data`
P: shift fixture. S: t=double,m=RawUnicode,i=4,p=u16. Dep/I/R/N: shared.

## `operator_shift_double_resource_RawUnicode_5.data`
P: shift fixture. S: t=double,m=RawUnicode,i=5,p=u16. Dep/I/R/N: shared.

## `operator_shift_double_resource_RawUnicode_6.data`
P: shift fixture. S: t=double,m=RawUnicode,i=6,p=u16. Dep/I/R/N: shared.

## `operator_shift_double_resource_UnicodeNetworkOrder_0.data`
P: shift fixture. S: t=double,m=UnicodeNetworkOrder,i=0,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_double_resource_UnicodeNetworkOrder_1.data`
P: shift fixture. S: t=double,m=UnicodeNetworkOrder,i=1,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_double_resource_UnicodeNetworkOrder_2.data`
P: shift fixture. S: t=double,m=UnicodeNetworkOrder,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_double_resource_UnicodeNetworkOrder_3.data`
P: shift fixture. S: t=double,m=UnicodeNetworkOrder,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_double_resource_UnicodeNetworkOrder_4.data`
P: shift fixture. S: t=double,m=UnicodeNetworkOrder,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_double_resource_UnicodeNetworkOrder_5.data`
P: shift fixture. S: t=double,m=UnicodeNetworkOrder,i=5,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_double_resource_UnicodeNetworkOrder_6.data`
P: shift fixture. S: t=double,m=UnicodeNetworkOrder,i=6,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_double_resource_UnicodeReverse_0.data`
P: shift fixture. S: t=double,m=UnicodeReverse,i=0,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_double_resource_UnicodeReverse_1.data`
P: shift fixture. S: t=double,m=UnicodeReverse,i=1,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_double_resource_UnicodeReverse_2.data`
P: shift fixture. S: t=double,m=UnicodeReverse,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_double_resource_UnicodeReverse_3.data`
P: shift fixture. S: t=double,m=UnicodeReverse,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_double_resource_UnicodeReverse_4.data`
P: shift fixture. S: t=double,m=UnicodeReverse,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_double_resource_UnicodeReverse_5.data`
P: shift fixture. S: t=double,m=UnicodeReverse,i=5,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_double_resource_UnicodeReverse_6.data`
P: shift fixture. S: t=double,m=UnicodeReverse,i=6,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_double_resource_UnicodeUTF8_0.data`
P: shift fixture. S: t=double,m=UnicodeUTF8,i=0,p=ascii. Dep/I/R/N: shared.

## `operator_shift_double_resource_UnicodeUTF8_1.data`
P: shift fixture. S: t=double,m=UnicodeUTF8,i=1,p=ascii. Dep/I/R/N: shared.

## `operator_shift_double_resource_UnicodeUTF8_2.data`
P: shift fixture. S: t=double,m=UnicodeUTF8,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_double_resource_UnicodeUTF8_3.data`
P: shift fixture. S: t=double,m=UnicodeUTF8,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_double_resource_UnicodeUTF8_4.data`
P: shift fixture. S: t=double,m=UnicodeUTF8,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_double_resource_UnicodeUTF8_5.data`
P: shift fixture. S: t=double,m=UnicodeUTF8,i=5,p=ascii. Dep/I/R/N: shared.

## `operator_shift_double_resource_UnicodeUTF8_6.data`
P: shift fixture. S: t=double,m=UnicodeUTF8,i=6,p=ascii. Dep/I/R/N: shared.

## `operator_shift_double_resource_Unicode_0.data`
P: shift fixture. S: t=double,m=Unicode,i=0,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_double_resource_Unicode_1.data`
P: shift fixture. S: t=double,m=Unicode,i=1,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_double_resource_Unicode_2.data`
P: shift fixture. S: t=double,m=Unicode,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_double_resource_Unicode_3.data`
P: shift fixture. S: t=double,m=Unicode,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_double_resource_Unicode_4.data`
P: shift fixture. S: t=double,m=Unicode,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_double_resource_Unicode_5.data`
P: shift fixture. S: t=double,m=Unicode,i=5,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_double_resource_Unicode_6.data`
P: shift fixture. S: t=double,m=Unicode,i=6,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_float_resource_Latin1_0.data`
P: shift fixture. S: t=float,m=Latin1,i=0,p=ascii. Dep/I/R/N: shared.

## `operator_shift_float_resource_Latin1_1.data`
P: shift fixture. S: t=float,m=Latin1,i=1,p=ascii. Dep/I/R/N: shared.

## `operator_shift_float_resource_Latin1_2.data`
P: shift fixture. S: t=float,m=Latin1,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_float_resource_Latin1_3.data`
P: shift fixture. S: t=float,m=Latin1,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_float_resource_Latin1_4.data`
P: shift fixture. S: t=float,m=Latin1,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_float_resource_Locale_0.data`
P: shift fixture. S: t=float,m=Locale,i=0,p=ascii. Dep/I/R/N: shared.

## `operator_shift_float_resource_Locale_1.data`
P: shift fixture. S: t=float,m=Locale,i=1,p=ascii. Dep/I/R/N: shared.

## `operator_shift_float_resource_Locale_2.data`
P: shift fixture. S: t=float,m=Locale,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_float_resource_Locale_3.data`
P: shift fixture. S: t=float,m=Locale,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_float_resource_Locale_4.data`
P: shift fixture. S: t=float,m=Locale,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_float_resource_RawUnicode_0.data`
P: shift fixture. S: t=float,m=RawUnicode,i=0,p=u16. Dep/I/R/N: shared.

## `operator_shift_float_resource_RawUnicode_1.data`
P: shift fixture. S: t=float,m=RawUnicode,i=1,p=u16. Dep/I/R/N: shared.

## `operator_shift_float_resource_RawUnicode_2.data`
P: shift fixture. S: t=float,m=RawUnicode,i=2,p=u16. Dep/I/R/N: shared.

## `operator_shift_float_resource_RawUnicode_3.data`
P: shift fixture. S: t=float,m=RawUnicode,i=3,p=u16. Dep/I/R/N: shared.

## `operator_shift_float_resource_RawUnicode_4.data`
P: shift fixture. S: t=float,m=RawUnicode,i=4,p=u16. Dep/I/R/N: shared.

## `operator_shift_float_resource_UnicodeNetworkOrder_0.data`
P: shift fixture. S: t=float,m=UnicodeNetworkOrder,i=0,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_float_resource_UnicodeNetworkOrder_1.data`
P: shift fixture. S: t=float,m=UnicodeNetworkOrder,i=1,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_float_resource_UnicodeNetworkOrder_2.data`
P: shift fixture. S: t=float,m=UnicodeNetworkOrder,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_float_resource_UnicodeNetworkOrder_3.data`
P: shift fixture. S: t=float,m=UnicodeNetworkOrder,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_float_resource_UnicodeNetworkOrder_4.data`
P: shift fixture. S: t=float,m=UnicodeNetworkOrder,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_float_resource_UnicodeReverse_0.data`
P: shift fixture. S: t=float,m=UnicodeReverse,i=0,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_float_resource_UnicodeReverse_1.data`
P: shift fixture. S: t=float,m=UnicodeReverse,i=1,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_float_resource_UnicodeReverse_2.data`
P: shift fixture. S: t=float,m=UnicodeReverse,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_float_resource_UnicodeReverse_3.data`
P: shift fixture. S: t=float,m=UnicodeReverse,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_float_resource_UnicodeReverse_4.data`
P: shift fixture. S: t=float,m=UnicodeReverse,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_float_resource_UnicodeUTF8_0.data`
P: shift fixture. S: t=float,m=UnicodeUTF8,i=0,p=ascii. Dep/I/R/N: shared.

## `operator_shift_float_resource_UnicodeUTF8_1.data`
P: shift fixture. S: t=float,m=UnicodeUTF8,i=1,p=ascii. Dep/I/R/N: shared.

## `operator_shift_float_resource_UnicodeUTF8_2.data`
P: shift fixture. S: t=float,m=UnicodeUTF8,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_float_resource_UnicodeUTF8_3.data`
P: shift fixture. S: t=float,m=UnicodeUTF8,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_float_resource_UnicodeUTF8_4.data`
P: shift fixture. S: t=float,m=UnicodeUTF8,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_float_resource_Unicode_0.data`
P: shift fixture. S: t=float,m=Unicode,i=0,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_float_resource_Unicode_1.data`
P: shift fixture. S: t=float,m=Unicode,i=1,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_float_resource_Unicode_2.data`
P: shift fixture. S: t=float,m=Unicode,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_float_resource_Unicode_3.data`
P: shift fixture. S: t=float,m=Unicode,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_float_resource_Unicode_4.data`
P: shift fixture. S: t=float,m=Unicode,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_Latin1_0.data`
P: shift fixture. S: t=int,m=Latin1,i=0,p=ascii. Dep/I/R/N: shared.

## `operator_shift_int_resource_Latin1_1.data`
P: shift fixture. S: t=int,m=Latin1,i=1,p=ascii. Dep/I/R/N: shared.

## `operator_shift_int_resource_Latin1_2.data`
P: shift fixture. S: t=int,m=Latin1,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_int_resource_Latin1_3.data`
P: shift fixture. S: t=int,m=Latin1,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_int_resource_Latin1_4.data`
P: shift fixture. S: t=int,m=Latin1,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_int_resource_Latin1_5.data`
P: shift fixture. S: t=int,m=Latin1,i=5,p=ascii. Dep/I/R/N: shared.

## `operator_shift_int_resource_Latin1_6.data`
P: shift fixture. S: t=int,m=Latin1,i=6,p=ascii. Dep/I/R/N: shared.

## `operator_shift_int_resource_Latin1_7.data`
P: shift fixture. S: t=int,m=Latin1,i=7,p=ascii. Dep/I/R/N: shared.

## `operator_shift_int_resource_Latin1_8.data`
P: shift fixture. S: t=int,m=Latin1,i=8,p=ascii. Dep/I/R/N: shared.

## `operator_shift_int_resource_Locale_0.data`
P: shift fixture. S: t=int,m=Locale,i=0,p=ascii. Dep/I/R/N: shared.

## `operator_shift_int_resource_Locale_1.data`
P: shift fixture. S: t=int,m=Locale,i=1,p=ascii. Dep/I/R/N: shared.

## `operator_shift_int_resource_Locale_2.data`
P: shift fixture. S: t=int,m=Locale,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_int_resource_Locale_3.data`
P: shift fixture. S: t=int,m=Locale,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_int_resource_Locale_4.data`
P: shift fixture. S: t=int,m=Locale,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_int_resource_Locale_5.data`
P: shift fixture. S: t=int,m=Locale,i=5,p=ascii. Dep/I/R/N: shared.

## `operator_shift_int_resource_Locale_6.data`
P: shift fixture. S: t=int,m=Locale,i=6,p=ascii. Dep/I/R/N: shared.

## `operator_shift_int_resource_Locale_7.data`
P: shift fixture. S: t=int,m=Locale,i=7,p=ascii. Dep/I/R/N: shared.

## `operator_shift_int_resource_Locale_8.data`
P: shift fixture. S: t=int,m=Locale,i=8,p=ascii. Dep/I/R/N: shared.

## `operator_shift_int_resource_RawUnicode_0.data`
P: shift fixture. S: t=int,m=RawUnicode,i=0,p=u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_RawUnicode_1.data`
P: shift fixture. S: t=int,m=RawUnicode,i=1,p=u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_RawUnicode_2.data`
P: shift fixture. S: t=int,m=RawUnicode,i=2,p=u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_RawUnicode_3.data`
P: shift fixture. S: t=int,m=RawUnicode,i=3,p=u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_RawUnicode_4.data`
P: shift fixture. S: t=int,m=RawUnicode,i=4,p=u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_RawUnicode_5.data`
P: shift fixture. S: t=int,m=RawUnicode,i=5,p=u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_RawUnicode_6.data`
P: shift fixture. S: t=int,m=RawUnicode,i=6,p=u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_RawUnicode_7.data`
P: shift fixture. S: t=int,m=RawUnicode,i=7,p=u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_RawUnicode_8.data`
P: shift fixture. S: t=int,m=RawUnicode,i=8,p=u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_UnicodeNetworkOrder_0.data`
P: shift fixture. S: t=int,m=UnicodeNetworkOrder,i=0,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_UnicodeNetworkOrder_1.data`
P: shift fixture. S: t=int,m=UnicodeNetworkOrder,i=1,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_UnicodeNetworkOrder_2.data`
P: shift fixture. S: t=int,m=UnicodeNetworkOrder,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_UnicodeNetworkOrder_3.data`
P: shift fixture. S: t=int,m=UnicodeNetworkOrder,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_UnicodeNetworkOrder_4.data`
P: shift fixture. S: t=int,m=UnicodeNetworkOrder,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_UnicodeNetworkOrder_5.data`
P: shift fixture. S: t=int,m=UnicodeNetworkOrder,i=5,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_UnicodeNetworkOrder_6.data`
P: shift fixture. S: t=int,m=UnicodeNetworkOrder,i=6,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_UnicodeNetworkOrder_7.data`
P: shift fixture. S: t=int,m=UnicodeNetworkOrder,i=7,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_UnicodeNetworkOrder_8.data`
P: shift fixture. S: t=int,m=UnicodeNetworkOrder,i=8,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_UnicodeReverse_0.data`
P: shift fixture. S: t=int,m=UnicodeReverse,i=0,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_UnicodeReverse_1.data`
P: shift fixture. S: t=int,m=UnicodeReverse,i=1,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_UnicodeReverse_2.data`
P: shift fixture. S: t=int,m=UnicodeReverse,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_UnicodeReverse_3.data`
P: shift fixture. S: t=int,m=UnicodeReverse,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_UnicodeReverse_4.data`
P: shift fixture. S: t=int,m=UnicodeReverse,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_UnicodeReverse_5.data`
P: shift fixture. S: t=int,m=UnicodeReverse,i=5,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_UnicodeReverse_6.data`
P: shift fixture. S: t=int,m=UnicodeReverse,i=6,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_UnicodeReverse_7.data`
P: shift fixture. S: t=int,m=UnicodeReverse,i=7,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_UnicodeReverse_8.data`
P: shift fixture. S: t=int,m=UnicodeReverse,i=8,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_UnicodeUTF8_0.data`
P: shift fixture. S: t=int,m=UnicodeUTF8,i=0,p=ascii. Dep/I/R/N: shared.

## `operator_shift_int_resource_UnicodeUTF8_1.data`
P: shift fixture. S: t=int,m=UnicodeUTF8,i=1,p=ascii. Dep/I/R/N: shared.

## `operator_shift_int_resource_UnicodeUTF8_2.data`
P: shift fixture. S: t=int,m=UnicodeUTF8,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_int_resource_UnicodeUTF8_3.data`
P: shift fixture. S: t=int,m=UnicodeUTF8,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_int_resource_UnicodeUTF8_4.data`
P: shift fixture. S: t=int,m=UnicodeUTF8,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_int_resource_UnicodeUTF8_5.data`
P: shift fixture. S: t=int,m=UnicodeUTF8,i=5,p=ascii. Dep/I/R/N: shared.

## `operator_shift_int_resource_UnicodeUTF8_6.data`
P: shift fixture. S: t=int,m=UnicodeUTF8,i=6,p=ascii. Dep/I/R/N: shared.

## `operator_shift_int_resource_UnicodeUTF8_7.data`
P: shift fixture. S: t=int,m=UnicodeUTF8,i=7,p=ascii. Dep/I/R/N: shared.

## `operator_shift_int_resource_UnicodeUTF8_8.data`
P: shift fixture. S: t=int,m=UnicodeUTF8,i=8,p=ascii. Dep/I/R/N: shared.

## `operator_shift_int_resource_Unicode_0.data`
P: shift fixture. S: t=int,m=Unicode,i=0,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_Unicode_1.data`
P: shift fixture. S: t=int,m=Unicode,i=1,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_Unicode_2.data`
P: shift fixture. S: t=int,m=Unicode,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_Unicode_3.data`
P: shift fixture. S: t=int,m=Unicode,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_Unicode_4.data`
P: shift fixture. S: t=int,m=Unicode,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_Unicode_5.data`
P: shift fixture. S: t=int,m=Unicode,i=5,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_Unicode_6.data`
P: shift fixture. S: t=int,m=Unicode,i=6,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_Unicode_7.data`
P: shift fixture. S: t=int,m=Unicode,i=7,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_int_resource_Unicode_8.data`
P: shift fixture. S: t=int,m=Unicode,i=8,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_Latin1_0.data`
P: shift fixture. S: t=long,m=Latin1,i=0,p=ascii. Dep/I/R/N: shared.

## `operator_shift_long_resource_Latin1_1.data`
P: shift fixture. S: t=long,m=Latin1,i=1,p=ascii. Dep/I/R/N: shared.

## `operator_shift_long_resource_Latin1_2.data`
P: shift fixture. S: t=long,m=Latin1,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_long_resource_Latin1_3.data`
P: shift fixture. S: t=long,m=Latin1,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_long_resource_Latin1_4.data`
P: shift fixture. S: t=long,m=Latin1,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_long_resource_Latin1_5.data`
P: shift fixture. S: t=long,m=Latin1,i=5,p=ascii. Dep/I/R/N: shared.

## `operator_shift_long_resource_Latin1_6.data`
P: shift fixture. S: t=long,m=Latin1,i=6,p=ascii. Dep/I/R/N: shared.

## `operator_shift_long_resource_Latin1_7.data`
P: shift fixture. S: t=long,m=Latin1,i=7,p=ascii. Dep/I/R/N: shared.

## `operator_shift_long_resource_Latin1_8.data`
P: shift fixture. S: t=long,m=Latin1,i=8,p=ascii. Dep/I/R/N: shared.

## `operator_shift_long_resource_Locale_0.data`
P: shift fixture. S: t=long,m=Locale,i=0,p=ascii. Dep/I/R/N: shared.

## `operator_shift_long_resource_Locale_1.data`
P: shift fixture. S: t=long,m=Locale,i=1,p=ascii. Dep/I/R/N: shared.

## `operator_shift_long_resource_Locale_2.data`
P: shift fixture. S: t=long,m=Locale,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_long_resource_Locale_3.data`
P: shift fixture. S: t=long,m=Locale,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_long_resource_Locale_4.data`
P: shift fixture. S: t=long,m=Locale,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_long_resource_Locale_5.data`
P: shift fixture. S: t=long,m=Locale,i=5,p=ascii. Dep/I/R/N: shared.

## `operator_shift_long_resource_Locale_6.data`
P: shift fixture. S: t=long,m=Locale,i=6,p=ascii. Dep/I/R/N: shared.

## `operator_shift_long_resource_Locale_7.data`
P: shift fixture. S: t=long,m=Locale,i=7,p=ascii. Dep/I/R/N: shared.

## `operator_shift_long_resource_Locale_8.data`
P: shift fixture. S: t=long,m=Locale,i=8,p=ascii. Dep/I/R/N: shared.

## `operator_shift_long_resource_RawUnicode_0.data`
P: shift fixture. S: t=long,m=RawUnicode,i=0,p=u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_RawUnicode_1.data`
P: shift fixture. S: t=long,m=RawUnicode,i=1,p=u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_RawUnicode_2.data`
P: shift fixture. S: t=long,m=RawUnicode,i=2,p=u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_RawUnicode_3.data`
P: shift fixture. S: t=long,m=RawUnicode,i=3,p=u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_RawUnicode_4.data`
P: shift fixture. S: t=long,m=RawUnicode,i=4,p=u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_RawUnicode_5.data`
P: shift fixture. S: t=long,m=RawUnicode,i=5,p=u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_RawUnicode_6.data`
P: shift fixture. S: t=long,m=RawUnicode,i=6,p=u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_RawUnicode_7.data`
P: shift fixture. S: t=long,m=RawUnicode,i=7,p=u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_RawUnicode_8.data`
P: shift fixture. S: t=long,m=RawUnicode,i=8,p=u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_UnicodeNetworkOrder_0.data`
P: shift fixture. S: t=long,m=UnicodeNetworkOrder,i=0,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_UnicodeNetworkOrder_1.data`
P: shift fixture. S: t=long,m=UnicodeNetworkOrder,i=1,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_UnicodeNetworkOrder_2.data`
P: shift fixture. S: t=long,m=UnicodeNetworkOrder,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_UnicodeNetworkOrder_3.data`
P: shift fixture. S: t=long,m=UnicodeNetworkOrder,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_UnicodeNetworkOrder_4.data`
P: shift fixture. S: t=long,m=UnicodeNetworkOrder,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_UnicodeNetworkOrder_5.data`
P: shift fixture. S: t=long,m=UnicodeNetworkOrder,i=5,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_UnicodeNetworkOrder_6.data`
P: shift fixture. S: t=long,m=UnicodeNetworkOrder,i=6,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_UnicodeNetworkOrder_7.data`
P: shift fixture. S: t=long,m=UnicodeNetworkOrder,i=7,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_UnicodeNetworkOrder_8.data`
P: shift fixture. S: t=long,m=UnicodeNetworkOrder,i=8,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_UnicodeReverse_0.data`
P: shift fixture. S: t=long,m=UnicodeReverse,i=0,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_UnicodeReverse_1.data`
P: shift fixture. S: t=long,m=UnicodeReverse,i=1,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_UnicodeReverse_2.data`
P: shift fixture. S: t=long,m=UnicodeReverse,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_UnicodeReverse_3.data`
P: shift fixture. S: t=long,m=UnicodeReverse,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_UnicodeReverse_4.data`
P: shift fixture. S: t=long,m=UnicodeReverse,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_UnicodeReverse_5.data`
P: shift fixture. S: t=long,m=UnicodeReverse,i=5,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_UnicodeReverse_6.data`
P: shift fixture. S: t=long,m=UnicodeReverse,i=6,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_UnicodeReverse_7.data`
P: shift fixture. S: t=long,m=UnicodeReverse,i=7,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_UnicodeReverse_8.data`
P: shift fixture. S: t=long,m=UnicodeReverse,i=8,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_UnicodeUTF8_0.data`
P: shift fixture. S: t=long,m=UnicodeUTF8,i=0,p=ascii. Dep/I/R/N: shared.

## `operator_shift_long_resource_UnicodeUTF8_1.data`
P: shift fixture. S: t=long,m=UnicodeUTF8,i=1,p=ascii. Dep/I/R/N: shared.

## `operator_shift_long_resource_UnicodeUTF8_2.data`
P: shift fixture. S: t=long,m=UnicodeUTF8,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_long_resource_UnicodeUTF8_3.data`
P: shift fixture. S: t=long,m=UnicodeUTF8,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_long_resource_UnicodeUTF8_4.data`
P: shift fixture. S: t=long,m=UnicodeUTF8,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_long_resource_UnicodeUTF8_5.data`
P: shift fixture. S: t=long,m=UnicodeUTF8,i=5,p=ascii. Dep/I/R/N: shared.

## `operator_shift_long_resource_UnicodeUTF8_6.data`
P: shift fixture. S: t=long,m=UnicodeUTF8,i=6,p=ascii. Dep/I/R/N: shared.

## `operator_shift_long_resource_UnicodeUTF8_7.data`
P: shift fixture. S: t=long,m=UnicodeUTF8,i=7,p=ascii. Dep/I/R/N: shared.

## `operator_shift_long_resource_UnicodeUTF8_8.data`
P: shift fixture. S: t=long,m=UnicodeUTF8,i=8,p=ascii. Dep/I/R/N: shared.

## `operator_shift_long_resource_Unicode_0.data`
P: shift fixture. S: t=long,m=Unicode,i=0,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_Unicode_1.data`
P: shift fixture. S: t=long,m=Unicode,i=1,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_Unicode_2.data`
P: shift fixture. S: t=long,m=Unicode,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_Unicode_3.data`
P: shift fixture. S: t=long,m=Unicode,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_Unicode_4.data`
P: shift fixture. S: t=long,m=Unicode,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_Unicode_5.data`
P: shift fixture. S: t=long,m=Unicode,i=5,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_Unicode_6.data`
P: shift fixture. S: t=long,m=Unicode,i=6,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_Unicode_7.data`
P: shift fixture. S: t=long,m=Unicode,i=7,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_long_resource_Unicode_8.data`
P: shift fixture. S: t=long,m=Unicode,i=8,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_short_resource_Latin1_0.data`
P: shift fixture. S: t=short,m=Latin1,i=0,p=ascii. Dep/I/R/N: shared.

## `operator_shift_short_resource_Latin1_1.data`
P: shift fixture. S: t=short,m=Latin1,i=1,p=ascii. Dep/I/R/N: shared.

## `operator_shift_short_resource_Latin1_2.data`
P: shift fixture. S: t=short,m=Latin1,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_short_resource_Latin1_3.data`
P: shift fixture. S: t=short,m=Latin1,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_short_resource_Latin1_4.data`
P: shift fixture. S: t=short,m=Latin1,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_short_resource_Locale_0.data`
P: shift fixture. S: t=short,m=Locale,i=0,p=ascii. Dep/I/R/N: shared.

## `operator_shift_short_resource_Locale_1.data`
P: shift fixture. S: t=short,m=Locale,i=1,p=ascii. Dep/I/R/N: shared.

## `operator_shift_short_resource_Locale_2.data`
P: shift fixture. S: t=short,m=Locale,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_short_resource_Locale_3.data`
P: shift fixture. S: t=short,m=Locale,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_short_resource_Locale_4.data`
P: shift fixture. S: t=short,m=Locale,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_short_resource_RawUnicode_0.data`
P: shift fixture. S: t=short,m=RawUnicode,i=0,p=u16. Dep/I/R/N: shared.

## `operator_shift_short_resource_RawUnicode_1.data`
P: shift fixture. S: t=short,m=RawUnicode,i=1,p=u16. Dep/I/R/N: shared.

## `operator_shift_short_resource_RawUnicode_2.data`
P: shift fixture. S: t=short,m=RawUnicode,i=2,p=u16. Dep/I/R/N: shared.

## `operator_shift_short_resource_RawUnicode_3.data`
P: shift fixture. S: t=short,m=RawUnicode,i=3,p=u16. Dep/I/R/N: shared.

## `operator_shift_short_resource_RawUnicode_4.data`
P: shift fixture. S: t=short,m=RawUnicode,i=4,p=u16. Dep/I/R/N: shared.

## `operator_shift_short_resource_UnicodeNetworkOrder_0.data`
P: shift fixture. S: t=short,m=UnicodeNetworkOrder,i=0,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_short_resource_UnicodeNetworkOrder_1.data`
P: shift fixture. S: t=short,m=UnicodeNetworkOrder,i=1,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_short_resource_UnicodeNetworkOrder_2.data`
P: shift fixture. S: t=short,m=UnicodeNetworkOrder,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_short_resource_UnicodeNetworkOrder_3.data`
P: shift fixture. S: t=short,m=UnicodeNetworkOrder,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_short_resource_UnicodeNetworkOrder_4.data`
P: shift fixture. S: t=short,m=UnicodeNetworkOrder,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_short_resource_UnicodeReverse_0.data`
P: shift fixture. S: t=short,m=UnicodeReverse,i=0,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_short_resource_UnicodeReverse_1.data`
P: shift fixture. S: t=short,m=UnicodeReverse,i=1,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_short_resource_UnicodeReverse_2.data`
P: shift fixture. S: t=short,m=UnicodeReverse,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_short_resource_UnicodeReverse_3.data`
P: shift fixture. S: t=short,m=UnicodeReverse,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_short_resource_UnicodeReverse_4.data`
P: shift fixture. S: t=short,m=UnicodeReverse,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_short_resource_UnicodeUTF8_0.data`
P: shift fixture. S: t=short,m=UnicodeUTF8,i=0,p=ascii. Dep/I/R/N: shared.

## `operator_shift_short_resource_UnicodeUTF8_1.data`
P: shift fixture. S: t=short,m=UnicodeUTF8,i=1,p=ascii. Dep/I/R/N: shared.

## `operator_shift_short_resource_UnicodeUTF8_2.data`
P: shift fixture. S: t=short,m=UnicodeUTF8,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_short_resource_UnicodeUTF8_3.data`
P: shift fixture. S: t=short,m=UnicodeUTF8,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_short_resource_UnicodeUTF8_4.data`
P: shift fixture. S: t=short,m=UnicodeUTF8,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_short_resource_Unicode_0.data`
P: shift fixture. S: t=short,m=Unicode,i=0,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_short_resource_Unicode_1.data`
P: shift fixture. S: t=short,m=Unicode,i=1,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_short_resource_Unicode_2.data`
P: shift fixture. S: t=short,m=Unicode,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_short_resource_Unicode_3.data`
P: shift fixture. S: t=short,m=Unicode,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_short_resource_Unicode_4.data`
P: shift fixture. S: t=short,m=Unicode,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_uint_resource_Latin1_0.data`
P: shift fixture. S: t=uint,m=Latin1,i=0,p=ascii. Dep/I/R/N: shared.

## `operator_shift_uint_resource_Latin1_1.data`
P: shift fixture. S: t=uint,m=Latin1,i=1,p=ascii. Dep/I/R/N: shared.

## `operator_shift_uint_resource_Latin1_2.data`
P: shift fixture. S: t=uint,m=Latin1,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_uint_resource_Latin1_3.data`
P: shift fixture. S: t=uint,m=Latin1,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_uint_resource_Latin1_4.data`
P: shift fixture. S: t=uint,m=Latin1,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_uint_resource_Locale_0.data`
P: shift fixture. S: t=uint,m=Locale,i=0,p=ascii. Dep/I/R/N: shared.

## `operator_shift_uint_resource_Locale_1.data`
P: shift fixture. S: t=uint,m=Locale,i=1,p=ascii. Dep/I/R/N: shared.

## `operator_shift_uint_resource_Locale_2.data`
P: shift fixture. S: t=uint,m=Locale,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_uint_resource_Locale_3.data`
P: shift fixture. S: t=uint,m=Locale,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_uint_resource_Locale_4.data`
P: shift fixture. S: t=uint,m=Locale,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_uint_resource_RawUnicode_0.data`
P: shift fixture. S: t=uint,m=RawUnicode,i=0,p=u16. Dep/I/R/N: shared.

## `operator_shift_uint_resource_RawUnicode_1.data`
P: shift fixture. S: t=uint,m=RawUnicode,i=1,p=u16. Dep/I/R/N: shared.

## `operator_shift_uint_resource_RawUnicode_2.data`
P: shift fixture. S: t=uint,m=RawUnicode,i=2,p=u16. Dep/I/R/N: shared.

## `operator_shift_uint_resource_RawUnicode_3.data`
P: shift fixture. S: t=uint,m=RawUnicode,i=3,p=u16. Dep/I/R/N: shared.

## `operator_shift_uint_resource_RawUnicode_4.data`
P: shift fixture. S: t=uint,m=RawUnicode,i=4,p=u16. Dep/I/R/N: shared.

## `operator_shift_uint_resource_UnicodeNetworkOrder_0.data`
P: shift fixture. S: t=uint,m=UnicodeNetworkOrder,i=0,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_uint_resource_UnicodeNetworkOrder_1.data`
P: shift fixture. S: t=uint,m=UnicodeNetworkOrder,i=1,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_uint_resource_UnicodeNetworkOrder_2.data`
P: shift fixture. S: t=uint,m=UnicodeNetworkOrder,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_uint_resource_UnicodeNetworkOrder_3.data`
P: shift fixture. S: t=uint,m=UnicodeNetworkOrder,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_uint_resource_UnicodeNetworkOrder_4.data`
P: shift fixture. S: t=uint,m=UnicodeNetworkOrder,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_uint_resource_UnicodeReverse_0.data`
P: shift fixture. S: t=uint,m=UnicodeReverse,i=0,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_uint_resource_UnicodeReverse_1.data`
P: shift fixture. S: t=uint,m=UnicodeReverse,i=1,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_uint_resource_UnicodeReverse_2.data`
P: shift fixture. S: t=uint,m=UnicodeReverse,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_uint_resource_UnicodeReverse_3.data`
P: shift fixture. S: t=uint,m=UnicodeReverse,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_uint_resource_UnicodeReverse_4.data`
P: shift fixture. S: t=uint,m=UnicodeReverse,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_uint_resource_UnicodeUTF8_0.data`
P: shift fixture. S: t=uint,m=UnicodeUTF8,i=0,p=ascii. Dep/I/R/N: shared.

## `operator_shift_uint_resource_UnicodeUTF8_1.data`
P: shift fixture. S: t=uint,m=UnicodeUTF8,i=1,p=ascii. Dep/I/R/N: shared.

## `operator_shift_uint_resource_UnicodeUTF8_2.data`
P: shift fixture. S: t=uint,m=UnicodeUTF8,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_uint_resource_UnicodeUTF8_3.data`
P: shift fixture. S: t=uint,m=UnicodeUTF8,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_uint_resource_UnicodeUTF8_4.data`
P: shift fixture. S: t=uint,m=UnicodeUTF8,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_uint_resource_Unicode_0.data`
P: shift fixture. S: t=uint,m=Unicode,i=0,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_uint_resource_Unicode_1.data`
P: shift fixture. S: t=uint,m=Unicode,i=1,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_uint_resource_Unicode_2.data`
P: shift fixture. S: t=uint,m=Unicode,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_uint_resource_Unicode_3.data`
P: shift fixture. S: t=uint,m=Unicode,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_uint_resource_Unicode_4.data`
P: shift fixture. S: t=uint,m=Unicode,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_Latin1_0.data`
P: shift fixture. S: t=ulong,m=Latin1,i=0,p=ascii. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_Latin1_1.data`
P: shift fixture. S: t=ulong,m=Latin1,i=1,p=ascii. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_Latin1_2.data`
P: shift fixture. S: t=ulong,m=Latin1,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_Latin1_3.data`
P: shift fixture. S: t=ulong,m=Latin1,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_Latin1_4.data`
P: shift fixture. S: t=ulong,m=Latin1,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_Locale_0.data`
P: shift fixture. S: t=ulong,m=Locale,i=0,p=ascii. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_Locale_1.data`
P: shift fixture. S: t=ulong,m=Locale,i=1,p=ascii. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_Locale_2.data`
P: shift fixture. S: t=ulong,m=Locale,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_Locale_3.data`
P: shift fixture. S: t=ulong,m=Locale,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_Locale_4.data`
P: shift fixture. S: t=ulong,m=Locale,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_RawUnicode_0.data`
P: shift fixture. S: t=ulong,m=RawUnicode,i=0,p=u16. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_RawUnicode_1.data`
P: shift fixture. S: t=ulong,m=RawUnicode,i=1,p=u16. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_RawUnicode_2.data`
P: shift fixture. S: t=ulong,m=RawUnicode,i=2,p=u16. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_RawUnicode_3.data`
P: shift fixture. S: t=ulong,m=RawUnicode,i=3,p=u16. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_RawUnicode_4.data`
P: shift fixture. S: t=ulong,m=RawUnicode,i=4,p=u16. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_UnicodeNetworkOrder_0.data`
P: shift fixture. S: t=ulong,m=UnicodeNetworkOrder,i=0,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_UnicodeNetworkOrder_1.data`
P: shift fixture. S: t=ulong,m=UnicodeNetworkOrder,i=1,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_UnicodeNetworkOrder_2.data`
P: shift fixture. S: t=ulong,m=UnicodeNetworkOrder,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_UnicodeNetworkOrder_3.data`
P: shift fixture. S: t=ulong,m=UnicodeNetworkOrder,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_UnicodeNetworkOrder_4.data`
P: shift fixture. S: t=ulong,m=UnicodeNetworkOrder,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_UnicodeReverse_0.data`
P: shift fixture. S: t=ulong,m=UnicodeReverse,i=0,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_UnicodeReverse_1.data`
P: shift fixture. S: t=ulong,m=UnicodeReverse,i=1,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_UnicodeReverse_2.data`
P: shift fixture. S: t=ulong,m=UnicodeReverse,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_UnicodeReverse_3.data`
P: shift fixture. S: t=ulong,m=UnicodeReverse,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_UnicodeReverse_4.data`
P: shift fixture. S: t=ulong,m=UnicodeReverse,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_UnicodeUTF8_0.data`
P: shift fixture. S: t=ulong,m=UnicodeUTF8,i=0,p=ascii. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_UnicodeUTF8_1.data`
P: shift fixture. S: t=ulong,m=UnicodeUTF8,i=1,p=ascii. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_UnicodeUTF8_2.data`
P: shift fixture. S: t=ulong,m=UnicodeUTF8,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_UnicodeUTF8_3.data`
P: shift fixture. S: t=ulong,m=UnicodeUTF8,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_UnicodeUTF8_4.data`
P: shift fixture. S: t=ulong,m=UnicodeUTF8,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_Unicode_0.data`
P: shift fixture. S: t=ulong,m=Unicode,i=0,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_Unicode_1.data`
P: shift fixture. S: t=ulong,m=Unicode,i=1,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_Unicode_2.data`
P: shift fixture. S: t=ulong,m=Unicode,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_Unicode_3.data`
P: shift fixture. S: t=ulong,m=Unicode,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_ulong_resource_Unicode_4.data`
P: shift fixture. S: t=ulong,m=Unicode,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_Latin1_0.data`
P: shift fixture. S: t=ushort,m=Latin1,i=0,p=ascii. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_Latin1_1.data`
P: shift fixture. S: t=ushort,m=Latin1,i=1,p=ascii. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_Latin1_2.data`
P: shift fixture. S: t=ushort,m=Latin1,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_Latin1_3.data`
P: shift fixture. S: t=ushort,m=Latin1,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_Latin1_4.data`
P: shift fixture. S: t=ushort,m=Latin1,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_Locale_0.data`
P: shift fixture. S: t=ushort,m=Locale,i=0,p=ascii. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_Locale_1.data`
P: shift fixture. S: t=ushort,m=Locale,i=1,p=ascii. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_Locale_2.data`
P: shift fixture. S: t=ushort,m=Locale,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_Locale_3.data`
P: shift fixture. S: t=ushort,m=Locale,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_Locale_4.data`
P: shift fixture. S: t=ushort,m=Locale,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_RawUnicode_0.data`
P: shift fixture. S: t=ushort,m=RawUnicode,i=0,p=u16. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_RawUnicode_1.data`
P: shift fixture. S: t=ushort,m=RawUnicode,i=1,p=u16. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_RawUnicode_2.data`
P: shift fixture. S: t=ushort,m=RawUnicode,i=2,p=u16. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_RawUnicode_3.data`
P: shift fixture. S: t=ushort,m=RawUnicode,i=3,p=u16. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_RawUnicode_4.data`
P: shift fixture. S: t=ushort,m=RawUnicode,i=4,p=u16. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_UnicodeNetworkOrder_0.data`
P: shift fixture. S: t=ushort,m=UnicodeNetworkOrder,i=0,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_UnicodeNetworkOrder_1.data`
P: shift fixture. S: t=ushort,m=UnicodeNetworkOrder,i=1,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_UnicodeNetworkOrder_2.data`
P: shift fixture. S: t=ushort,m=UnicodeNetworkOrder,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_UnicodeNetworkOrder_3.data`
P: shift fixture. S: t=ushort,m=UnicodeNetworkOrder,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_UnicodeNetworkOrder_4.data`
P: shift fixture. S: t=ushort,m=UnicodeNetworkOrder,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_UnicodeReverse_0.data`
P: shift fixture. S: t=ushort,m=UnicodeReverse,i=0,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_UnicodeReverse_1.data`
P: shift fixture. S: t=ushort,m=UnicodeReverse,i=1,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_UnicodeReverse_2.data`
P: shift fixture. S: t=ushort,m=UnicodeReverse,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_UnicodeReverse_3.data`
P: shift fixture. S: t=ushort,m=UnicodeReverse,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_UnicodeReverse_4.data`
P: shift fixture. S: t=ushort,m=UnicodeReverse,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_UnicodeUTF8_0.data`
P: shift fixture. S: t=ushort,m=UnicodeUTF8,i=0,p=ascii. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_UnicodeUTF8_1.data`
P: shift fixture. S: t=ushort,m=UnicodeUTF8,i=1,p=ascii. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_UnicodeUTF8_2.data`
P: shift fixture. S: t=ushort,m=UnicodeUTF8,i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_UnicodeUTF8_3.data`
P: shift fixture. S: t=ushort,m=UnicodeUTF8,i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_UnicodeUTF8_4.data`
P: shift fixture. S: t=ushort,m=UnicodeUTF8,i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_Unicode_0.data`
P: shift fixture. S: t=ushort,m=Unicode,i=0,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_Unicode_1.data`
P: shift fixture. S: t=ushort,m=Unicode,i=1,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_Unicode_2.data`
P: shift fixture. S: t=ushort,m=Unicode,i=2,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_Unicode_3.data`
P: shift fixture. S: t=ushort,m=Unicode,i=3,p=bom+u16. Dep/I/R/N: shared.

## `operator_shift_ushort_resource_Unicode_4.data`
P: shift fixture. S: t=ushort,m=Unicode,i=4,p=bom+u16. Dep/I/R/N: shared.

## `operator_shiftright_resource0.data`
P: shiftright fixture. S: i=0,p=ascii. Dep/I/R/N: shared.

## `operator_shiftright_resource1.data`
P: shiftright fixture. S: i=1,p=ascii. Dep/I/R/N: shared.

## `operator_shiftright_resource10.data`
P: shiftright fixture. S: i=10,p=ascii. Dep/I/R/N: shared.

## `operator_shiftright_resource11.data`
P: shiftright fixture. S: i=11,p=ascii. Dep/I/R/N: shared.

## `operator_shiftright_resource12.data`
P: shiftright fixture. S: i=12,p=ascii. Dep/I/R/N: shared.

## `operator_shiftright_resource2.data`
P: shiftright fixture. S: i=2,p=ascii. Dep/I/R/N: shared.

## `operator_shiftright_resource20.data`
P: shiftright fixture. S: i=20,p=bin. Dep/I/R/N: shared.

## `operator_shiftright_resource21.data`
P: shiftright fixture. S: i=21,p=bin. Dep/I/R/N: shared.

## `operator_shiftright_resource3.data`
P: shiftright fixture. S: i=3,p=ascii. Dep/I/R/N: shared.

## `operator_shiftright_resource4.data`
P: shiftright fixture. S: i=4,p=ascii. Dep/I/R/N: shared.

## `operator_shiftright_resource5.data`
P: shiftright fixture. S: i=5,p=ascii. Dep/I/R/N: shared.

## `operator_shiftright_resource6.data`
P: shiftright fixture. S: i=6,p=ascii. Dep/I/R/N: shared.

## `operator_shiftright_resource7.data`
P: shiftright fixture. S: i=7,p=ascii. Dep/I/R/N: shared.

## `operator_shiftright_resource8.data`
P: shiftright fixture. S: i=8,p=ascii. Dep/I/R/N: shared.

## `operator_shiftright_resource9.data`
P: shiftright fixture. S: i=9,p=ascii. Dep/I/R/N: shared.



