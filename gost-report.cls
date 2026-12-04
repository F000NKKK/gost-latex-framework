\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{gost-report}[2026/12/04 v0.2 generic report]
\DeclareOption*{\PassOptionsToClass{\CurrentOption}{extarticle}}
\ProcessOptions\relax
\LoadClass[14pt,a4paper,oneside]{extarticle}
\IfFileExists{core/styles/gost-report.sty}{\RequirePackage{core/styles/gost-report}}{\RequirePackage{styles/gost-report}}
