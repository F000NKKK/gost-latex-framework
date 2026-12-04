\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{gost-report}[2026/12/04 v0.4 extensible report framework]
\RequirePackage{kvoptions}
\SetupKeyvalOptions{family=gostclass,prefix=gostclass@}
\DeclareStringOption[Report]{type}
\DeclareStringOption[gost]{profile}
\DeclareStringOption[]{extension}
\DeclareDefaultOption{\PassOptionsToClass{\CurrentOption}{extarticle}}
\ProcessKeyvalOptions*
\LoadClass[14pt,a4paper,oneside]{extarticle}
\IfFileExists{core/styles/gost-report.sty}{\RequirePackage{core/styles/gost-report}}{\RequirePackage{styles/gost-report}}
% Extensions register profiles, types and pages before the framework selects them.
\ifx\gostclass@extension\@empty\else
  \expandafter\RequirePackage\expandafter{\gostclass@extension}
\fi
\expandafter\ReportUseProfile\expandafter{\gostclass@profile}
\expandafter\ReportUseType\expandafter{\gostclass@type}
