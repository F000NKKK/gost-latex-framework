# GOST LaTeX Framework

[![Build](https://github.com/F000NKKK/gost-latex-framework/actions/workflows/latex.yml/badge.svg?branch=master)](https://github.com/F000NKKK/gost-latex-framework/actions/workflows/latex.yml)
[![Examples](https://img.shields.io/badge/PDF-examples-blue)](https://github.com/F000NKKK/gost-latex-framework/releases/latest)
[![Engine](https://img.shields.io/badge/engine-LuaLaTeX-008080)](https://www.luatex.org/)

Расширяемый LaTeX-фреймворк для технических, научных и учебных документов. Базовый профиль оформления ориентирован на ГОСТ 7.32-2017.

[Примеры PDF](#примеры) · [Быстрый старт](#быстрый-старт) · [API](docs/api.md) · [Расширения](#расширения)

## Возможности

- Наследуемые профили оформления и типы документов.
- Декларативные метаданные и композиция страниц.
- Автоматическое содержание, нумерация, формулы, таблицы, графики и приложения.
- Сборка PDF и экспорт автономных проектов для Overleaf.

## Примеры

Актуальные PDF публикуются автоматически после успешной сборки основной ветки. [Все сборки и файлы](https://github.com/F000NKKK/gost-latex-framework/releases).

| Документ | PDF |
| --- | --- |
| Отчёт | [report.pdf](https://github.com/F000NKKK/gost-latex-framework/releases/latest/download/report.pdf) |
| Демонстрация компонентов | [demo.pdf](https://github.com/F000NKKK/gost-latex-framework/releases/latest/download/demo.pdf) |
| ВКР | [thesis.pdf](https://github.com/F000NKKK/gost-latex-framework/releases/latest/download/thesis.pdf) |

## Быстрый старт

**Требования:** TeX Live с LuaLaTeX и latexmk; Python 3 для CLI.

```bash
git clone https://github.com/F000NKKK/gost-latex-framework.git
cd gost-latex-framework
latexmk -lualatex -halt-on-error main.tex
```

Минимальный документ:

```latex
\documentclass[type=Thesis,profile=gost]{gost-report}
\input{config/metadata}
\ReportBuild
```

Измените реквизиты в `config/metadata.tex`, а содержание — в `content/`. Тип документа и профиль указываются в параметрах класса.

## Типы документов

| Тип | Назначение |
| --- | --- |
| `Report` | Отчёт |
| `ExplanatoryNote` | Пояснительная записка |
| `Thesis` | Выпускная квалификационная работа |
| `Coursework` / `Courseproject` | Курсовая работа / проект |
| `Lab` | Лабораторная работа |
| `Calculation` | Расчётно-графическая работа |
| `Practice` | Отчёт о практике |
| `Research` | Научно-исследовательская работа |

## Overleaf

Скачайте [готовый проект ВКР](https://github.com/F000NKKK/gost-latex-framework/releases/latest/download/thesis-overleaf.zip) или экспортируйте нужный тип:

```bash
python3 tools/project.py export --type Thesis
python3 tools/project.py build --type Thesis
```

В Overleaf загрузите ZIP, выберите `main.tex` и компилятор LuaLaTeX.

## Расширения

Подключайте собственные профили, типы и компоненты через параметр класса `extension`. Интерфейс и примеры регистрации описаны в [документации API](docs/api.md).

- [OmSTU LaTeX Templates](https://github.com/F000NKKK/omstu-latex-templates) — профили ОмГТУ и АСОИУ (доступ по разрешению владельца).

## Документация и разработка

- [API и конфигурация проекта](docs/api.md)
- [Исходники демонстрационного отчёта](examples/demo.tex)
- [Тест наследования](tests/inheritance.tex)
- [CI и результаты проверок](https://github.com/F000NKKK/gost-latex-framework/actions/workflows/latex.yml)

Для предложений и сообщений об ошибках используйте [Issues](https://github.com/F000NKKK/gost-latex-framework/issues). Изменения должны проходить сборку и тесты наследования.

## Нормативная область

Базовое оформление предназначено для отчётов о НИР по ГОСТ 7.32-2017. Формы титульных листов и локальные требования уточняются профилем. Сборка PDF не является подтверждением прохождения нормоконтроля.
