#!/usr/bin/env python3
"""Сборка DOCX-шаблона научной работы по ГОСТ (оформление)."""

from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

OUT = Path(__file__).resolve().parent / "Nauchnaya-rabota-shablon.docx"


def set_run_font(run, size=14, bold=False, italic=False):
    run.font.name = "Times New Roman"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic


def add_para(
    doc,
    text,
    *,
    align=WD_ALIGN_PARAGRAPH.JUSTIFY,
    size=14,
    bold=False,
    italic=False,
    first_line=True,
    space_after=0,
    space_before=0,
):
    p = doc.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    pf.space_after = Pt(space_after)
    pf.space_before = Pt(space_before)
    if first_line and align == WD_ALIGN_PARAGRAPH.JUSTIFY:
        pf.first_line_indent = Cm(1.25)
    else:
        pf.first_line_indent = Cm(0)
    run = p.add_run(text)
    set_run_font(run, size=size, bold=bold, italic=italic)
    return p


def add_heading_gost(doc, text, level=1):
    """Заголовок раздела: по центру, полужирный, без точки в конце."""
    size = 14 if level == 1 else 14
    p = add_para(
        doc,
        text,
        align=WD_ALIGN_PARAGRAPH.CENTER,
        size=size,
        bold=True,
        first_line=False,
        space_before=12,
        space_after=12,
    )
    return p


def configure_page(doc):
    section = doc.sections[0]
    # Типовые поля для студенческих работ (ГОСТ-ориентир)
    section.top_margin = Cm(2.0)
    section.bottom_margin = Cm(2.0)
    section.left_margin = Cm(3.0)
    section.right_margin = Cm(1.5)
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)


def build_title_page(doc):
    add_para(
        doc,
        "МИНИСТЕРСТВО НАУКИ И ВЫСШЕГО ОБРАЗОВАНИЯ РФ",
        align=WD_ALIGN_PARAGRAPH.CENTER,
        size=12,
        bold=True,
        first_line=False,
    )
    add_para(
        doc,
        "[ПОЛНОЕ НАЗВАНИЕ УЧЕБНОГО ЗАВЕДЕНИЯ]",
        align=WD_ALIGN_PARAGRAPH.CENTER,
        size=12,
        bold=True,
        first_line=False,
    )
    add_para(
        doc,
        "[Факультет / институт]",
        align=WD_ALIGN_PARAGRAPH.CENTER,
        size=12,
        first_line=False,
        space_after=6,
    )
    add_para(
        doc,
        "[Кафедра …]",
        align=WD_ALIGN_PARAGRAPH.CENTER,
        size=12,
        first_line=False,
        space_after=36,
    )

    add_para(
        doc,
        "НАУЧНАЯ РАБОТА",
        align=WD_ALIGN_PARAGRAPH.CENTER,
        size=16,
        bold=True,
        first_line=False,
        space_before=24,
    )
    add_para(
        doc,
        "по дисциплине",
        align=WD_ALIGN_PARAGRAPH.CENTER,
        size=14,
        first_line=False,
    )
    add_para(
        doc,
        "«[НАЗВАНИЕ ДИСЦИПЛИНЫ]»",
        align=WD_ALIGN_PARAGRAPH.CENTER,
        size=14,
        bold=True,
        first_line=False,
        space_after=12,
    )
    add_para(
        doc,
        "на тему",
        align=WD_ALIGN_PARAGRAPH.CENTER,
        size=14,
        first_line=False,
    )
    add_para(
        doc,
        "«[ТЕМА РАБОТЫ]»",
        align=WD_ALIGN_PARAGRAPH.CENTER,
        size=14,
        bold=True,
        first_line=False,
        space_after=48,
    )

    add_para(
        doc,
        "Выполнил(а): студент(ка) группы [ГРУППА]",
        align=WD_ALIGN_PARAGRAPH.RIGHT,
        size=14,
        first_line=False,
    )
    add_para(
        doc,
        "[ФИО СТУДЕНТА]",
        align=WD_ALIGN_PARAGRAPH.RIGHT,
        size=14,
        first_line=False,
        space_after=12,
    )
    add_para(
        doc,
        "Проверил(а): [должность, ФИО преподавателя]",
        align=WD_ALIGN_PARAGRAPH.RIGHT,
        size=14,
        first_line=False,
        space_after=48,
    )

    add_para(
        doc,
        "[Город] — [Год]",
        align=WD_ALIGN_PARAGRAPH.CENTER,
        size=14,
        first_line=False,
        space_before=36,
    )
    doc.add_page_break()


def build_contents(doc):
    add_heading_gost(doc, "СОДЕРЖАНИЕ")
    items = [
        "Введение ................................................................ 3",
        "1 Теоретическая часть .............................................. 4",
        "1.1 Основные понятия и определения .......................... 4",
        "1.2 Обзор источников ................................................ 5",
        "2 Практическая / исследовательская часть ................... 7",
        "2.1 Методы и материалы ............................................ 7",
        "2.2 Результаты .......................................................... 8",
        "2.3 Обсуждение результатов ....................................... 9",
        "Заключение ............................................................... 10",
        "Список использованных источников ........................... 11",
        "Приложения (при наличии) ......................................... 12",
    ]
    for item in items:
        add_para(doc, item, align=WD_ALIGN_PARAGRAPH.LEFT, first_line=False)
    doc.add_page_break()


def build_body(doc):
    add_heading_gost(doc, "ВВЕДЕНИЕ")
    add_para(
        doc,
        "[Актуальность темы]. Кратко опишите, почему тема важна "
        "сейчас (2–3 предложения).",
    )
    add_para(
        doc,
        "Цель работы: [сформулировать цель одной фразой].",
    )
    add_para(
        doc,
        "Задачи работы:",
    )
    for i, t in enumerate(
        [
            "[задача 1 — изучить…]",
            "[задача 2 — проанализировать…]",
            "[задача 3 — провести… / сравнить…]",
            "[задача 4 — сформулировать выводы…]",
        ],
        start=1,
    ):
        add_para(doc, f"{i}. {t}", first_line=False)

    add_para(
        doc,
        "Объект исследования: […]. Предмет исследования: […].",
    )
    add_para(
        doc,
        "Методы исследования: [анализ литературы, сравнение, "
        "статистическая обработка, опрос, эксперимент и т.д.].",
    )
    add_para(
        doc,
        "Практическая значимость: [для кого и зачем полезны результаты].",
        space_after=6,
    )

    add_heading_gost(doc, "1 ТЕОРЕТИЧЕСКАЯ ЧАСТЬ")
    add_heading_gost(doc, "1.1 Основные понятия и определения", level=2)
    add_para(
        doc,
        "[Дайте определения всех терминов, которые встречаются в работе. "
        "Преподаватель при защите спрашивает именно это.]",
    )
    add_para(
        doc,
        "Пример оформления определения: Под p-значением (p-value) понимают "
        "вероятность получить наблюдаемый (или более экстремальный) результат "
        "при условии, что верна нулевая гипотеза [1].",
    )
    add_para(
        doc,
        "Пример: Коэффициент корреляции r характеризует силу и направление "
        "линейной связи между двумя признаками; принимает значения от −1 до 1 [2].",
    )

    add_heading_gost(doc, "1.2 Обзор источников", level=2)
    add_para(
        doc,
        "[Краткий обзор 5–10 источников 2022 года и новее. "
        "Каждый абзац — 1–2 источника с ссылкой [N].]",
    )
    add_para(
        doc,
        "По данным современных исследований, … [3; 4]. Иной подход "
        "предложен в работе … [5].",
    )

    add_heading_gost(doc, "2 ПРАКТИЧЕСКАЯ / ИССЛЕДОВАТЕЛЬСКАЯ ЧАСТЬ")
    add_heading_gost(doc, "2.1 Методы и материалы", level=2)
    add_para(
        doc,
        "[Что делали, на какой выборке/данных, какими инструментами. "
        "Если упоминаете тест, шкалу или методику — сразу расшифруйте "
        "название и зачем применяли.]",
    )
    add_para(
        doc,
        "Важно: не оставляйте «голые» аббревиатуры. Вместо «проведён тест AB265» "
        "пишите: «проведён тест [полное название] (условно AB265) — [что измеряет]».",
    )

    add_heading_gost(doc, "2.2 Результаты", level=2)
    add_para(
        doc,
        "[Таблица / рисунок + текст. Все буквенные обозначения (p, r, n, M, σ, % и т.д.) "
        "расшифруйте в тексте или под таблицей.]",
    )
    add_para(
        doc,
        "Пример: Получено значение r = 0,62 при p < 0,05 (n = 40), что указывает "
        "на умеренную положительную связь.",
    )

    add_heading_gost(doc, "2.3 Обсуждение результатов", level=2)
    add_para(
        doc,
        "[Сравните свои результаты с источниками. Объясните, почему так вышло. "
        "Укажите ограничения исследования.]",
    )

    add_heading_gost(doc, "ЗАКЛЮЧЕНИЕ")
    add_para(
        doc,
        "[1–2 абзаца: цель достигнута / не достигнута; по пунктам — что сделано "
        "по каждой задаче; итоговый вывод; перспективы.]",
    )
    for i in range(1, 5):
        add_para(doc, f"{i}. [Вывод по задаче {i}.]", first_line=False)

    doc.add_page_break()
    add_heading_gost(doc, "СПИСОК ИСПОЛЬЗОВАННЫХ ИСТОЧНИКОВ")
    add_para(
        doc,
        "Требования преподавателя: источники с 2022 года и новее; "
        "расположение в алфавитном порядке. Ниже — образцы оформления "
        "(замените на свои реальные источники).",
        italic=True,
        first_line=False,
        space_after=12,
    )

    samples = [
        "1. Иванов И. И. Название статьи // Название журнала. — 2023. — Т. 12, № 3. — С. 45–52.",
        "2. Петрова А. А., Сидоров В. В. Название книги. — Москва : Издательство, 2022. — 256 с.",
        "3. Смирнов К. К. Название статьи // Вестник … . — 2024. — № 1. — С. 10–18.",
        "4. Указ / Приказ / ГОСТ (если нужен по теме) … — 2022 (или новее).",
        "5. Author A. B. Article title // Journal Name. — 2023. — Vol. 10, No. 2. — P. 100–110. "
        "(Для англоязычных источников приложите сертификат английского языка уровня A1.)",
    ]
    for s in samples:
        add_para(doc, s, align=WD_ALIGN_PARAGRAPH.LEFT, first_line=False, space_after=6)

    doc.add_page_break()
    add_heading_gost(doc, "ПРИЛОЖЕНИЕ А")
    add_para(
        doc,
        "[Таблицы большого объёма, скриншоты, анкеты, дополнительные расчёты. "
        "В тексте на приложение должна быть ссылка.]",
        first_line=False,
    )


def main():
    doc = Document()
    configure_page(doc)
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(14)
    style._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")

    build_title_page(doc)
    build_contents(doc)
    build_body(doc)
    doc.save(OUT)
    print(f"Saved: {OUT}")


if __name__ == "__main__":
    main()
