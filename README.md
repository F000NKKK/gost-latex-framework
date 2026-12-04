# GOST LaTeX Framework

Универсальное ядро технических и учебных документов. Профиль gost ориентирован на ГОСТ 7.32-2017; локальные требования подключаются расширениями. Никаких зависимостей от конкретного вуза.

```latex
\documentclass[type=Thesis,profile=gost]{gost-report}
\input{config/metadata}
\ReportBuild
```

LuaLaTeX. В Overleaf выберите main.tex и LuaLaTeX. Содержимое лежит в content/, оформление в styles/. Демонстрация examples/demo.tex. Подписанные бланки могут передаваться как config/assignment.pdf и config/review.pdf. Это общие заготовки, не утверждённые институциональные формы.

## Расширение

`extension=path/package` загружает пакет регистрации до выбора профиля и типа. `\ReportDeclareProfile{name}{parent}{overrides}`, `\ReportDeclareType{name}{parent}{overrides}`, `\ReportExtendProfile`, `\ReportExtendType`, `\ReportDeclarePage`, `\ReportReplacePage`, `\ReportSetFrontPages`, `\ReportSetBodyPages`, `\ReportDeclareField`, `\ReportSetup`. Родитель объявляется первым; один профиль и один тип выбираются на документ. Подробности: [API](docs/api.md).

Типы: Report, ExplanatoryNote, Thesis, Coursework, Courseproject, Lab, Calculation, Practice, Research. Типы описывают композицию; профили — оформление. Порядок: загрузка расширения → профиль → тип → метаданные пользователя → рендеринг.

## Инструменты

`python3 tools/project.py export --type Thesis` — переносимый ZIP. `python3 tools/project.py build --type Thesis` — сборка PDF. Внешний проект задаёт report-project.json и использует `python3 core/tools/project.py ...`. CI проверяет сборку и наследование. Нормативное соответствие каждого профиля проверяется отдельно; успешная компиляция не означает прохождение нормоконтроля.
