# TeXstudio completion list for UniPersian
# Availability depends on the engine and package options.
#include:babelbidi

# Package options; other options are passed to BabelBidi and Babel.
#keyvals:\usepackage/unipersian#c
persianprovide=
englishprovide=
encodings=
localize=#on,off
Kashida=#on,off
shahanshahi
quickindex
quickindex-variant1
quickindex-variant2
quickindex-variant=#one,two,three
#endkeyvals

\XePersian
\xepersianversion
\xepersiandate

# Persian fonts (XeTeX and LuaTeX)
\setpersiantextfont{font}
\setpersiantextfont[font features]{font}
\setpersiansansfont{font}
\setpersiansansfont[font features]{font}
\setpersianmonofont{font}
\setpersianmonofont[font features]{font}
\defpersianfont{command}{font}#d
\defpersianfont{command}[font features]{font}#d
\persianfont
\persiansffamily
\persianttfamily
\persianttdefault
\textpersiansf{text}
\textpersiantt{text}
\setiranicfont{font}
\setiranicfont[font features]{font}
\setnavarfont{font}
\setnavarfont[font features]{font}
\setpookfont{font}
\setpookfont[font features]{font}
\setsayehfont{font}
\setsayehfont[font features]{font}
\iranicfamily
\navarfamily
\pookfamily
\sayehfamily
\textiranic{text}
\textnavar{text}
\textpook{text}
\textsayeh{text}

# Persian text and lists
\begin{persian}
\end{persian}
\begin{persian*}
\end{persian*}
\begin{persianitems}
\end{persianitems}
\begin{parsiitems}
\end{parsiitems}
\prq
\plq

# Numerals and calendar
\harfi{counter}
\harfinumeral{number}
\adadi{counter}
\adadinumeral{number}
\tartibi{counter}
\tartibinumeral{number}
\Abjad{counter}
\Abjadnumeral{number}
\abjad{counter}
\abjadnumeral{number}
\PersianAlphs
\LatinAlphs
\persiantoday
\persianyear
\persianmonth
\persianday
\shahtoday
\shahyear

# Math digits (XeTeX and LuaTeX)
\setmathdigitfont{font}
\setmathdigitfont[font features]{font}
\setmathsfdigitfont{font}
\setmathsfdigitfont[font features]{font}
\setmathttdigitfont{font}
\setmathttdigitfont[font features]{font}
\DefaultMathDigits
\PersianMathDigits
\AutoMathDigits

# Kashida requires the Kashida option.
\KashidaOn
\KashidaOff
\ifwritexviii

# Persian names available with the localize option (XeTeX and LuaTeX).
\متن‌سیاه{text}
\شروع{environment}
\پایان{environment}
\شروع{همانطورکه‌هست}#V
\پایان{همانطورکه‌هست}
\شروع{همانطورکه‌هست*}#V
\پایان{همانطورکه‌هست*}

# Separately loaded packages: unipersian-listings and uperflag.
\fa{text}
\uperflag
\uperflag[width]
