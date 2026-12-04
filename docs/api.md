# Framework API v0.4

## Registries

`\ReportDeclareProfile{name}{parent}{code}` and `\ReportDeclareType{name}{parent}{code}` register a single-parent definition; use an empty parent for a root. Declare parent first. Duplicate definitions and unknown names are errors. `\ReportExtendProfile{name}{code}` / `\ReportExtendType{name}{code}` append an override inherited by descendants. Register in an extension package passed through the class option `extension=path/package`. Profiles and types are selected exactly once during class loading, profile first. Changes to ordinary metadata belong after class selection. `\ReportCurrentType` and `\ReportCurrentProfile` expose selected names.

## Composition

`\ReportDeclarePage{name}{renderer}`, `\ReportReplacePage{name}{renderer}`, `\ReportRenderPage{name}`. `\ReportSetFrontPages{title,assignment,abstract,contents}`, `\ReportSetBodyPages{glossary,introduction,body,conclusion,references,appendices}` set ordered lists. `\ReportBuild` wraps begin/end document around `\ReportFrontMatter` and `\ReportBody`; custom documents may use these separately. `\ReportInputContent{name}` loads content/name.tex or framework defaults. `\ReportForm{path}{heading}{fallback}` embeds an existing PDF or renders fallback text. `\ReportHideFrontNumbers` hides page numbers through the contents without resetting the counter. `\ReportEnableFeature{name}` / `\ReportDisableFeature{name}` / `\ReportIfFeatureTF{name}{yes}{no}` provide optional capabilities; `long` and `thesis` are standard type features.

## Data and rendering

`\ReportDeclareField{key}{default}`, `\ReportSetup{key={value}}`, `\ReportField{key}`. Fields include organization, division, faculty, department, program, discipline, kind, subtitle, topic, code, author, student-short, group, supervisor, supervisor-role, head, reviewer, course, deadline, number, variant, city, year, content-dir, form-dir. Values are LaTeX, not unescaped plain text. `ReportTitlePage` wraps common title layout; `\ReportSignatureRow` provides a three-column signature row. `\ReportTitle` may be overridden or title page replaced. Semantic commands: `\ReportIntroduction`, `\ReportConclusion`, `\ReportAbstract{size}{keywords}{text}`, `\ReportContents`, `\ReportDefinitions`, `\ReportAbbreviations`, `\ReportSources`, `\ReportAppendix[status]{title}`. Tables and equations use ordinary LaTeX environments; `\reporttable{caption}{label}`, `\reportfigure[width]{file}{caption}{label}` simplify common cases.

## Project manifest

`report-project.json`: class, type, profile, optional extension, optional core (dependency directory), include (explicit paths relative to root). `tools/project.py export|build --root PATH --type TYPE --profile PROFILE --out DIR` prepares a standalone tree including the framework and default content. No GitHub credentials are copied. Source documents and metadata remain editable. This is a preliminary API, not a normative compliance certificate.

### Vertical spacing

`\ReportSetEquationSpacing{6bp}` selects the display-math gap above and below each formula; the default uses one body baseline. `\ReportHeadingBeforeSkip`, `\ReportHeadingAfterSkip`, `\ReportCaptionGap`, `\ReportFloatTextGap`, and `\ReportFloatGap` are lengths for profile-level customization. Appendix designation, status and title form one uninterrupted heading block with the body baseline and no extra blank line.

`ReportReferenceList` formats numbered source entries with a paragraph indent and no extra spacing. Use it after `\ReportSources`; ordinary numbered lists use a closing parenthesis. `tools/check_template.py` checks the generated title, page composition, pagination and compilation log. Extensions may specify `--title`, `--hidden-front` and `--review` to reflect local policy.

`\ReportDatedSignatureGap` — дополнительный вертикальный зазор между группами подписей в `\ReportDatedSignatureRow` (по умолчанию 3 мм).
