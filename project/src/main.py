from pathlib import Path
import analysis
import charts
from load_data import load_rows
from numpy_block import run_numpy_block

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "data" / "source.csv"
ANSWERS = ROOT / "results" / "answers.txt"
NUMPY_OUT = ROOT / "results" / "numpy_output.txt"


def money(value):
    return f"{value:,.0f}".replace(",", " ") + " $"


def build_answers(rows):
    category, category_sales = analysis.top_group(rows, "Category")
    month, month_sales = analysis.best_month(rows)
    years = analysis.sum_by_year(rows)
    east, west = analysis.compare_groups(rows, "Region", "East", "West")
    prices = analysis.unit_prices(rows)

    lines = [
        f"Строк в файле: {analysis.count_rows(rows)}",
        f"Общая выручка: {money(analysis.total(rows, 'Sales'))}",
        f"Самая доходная категория: {category} ({money(category_sales)})",
    ]
    for year, value in years.items():
        lines.append(f"Выручка в {year} году: {money(value)}")
    lines += [
        f"Месяц с максимальной выручкой: {month} ({money(month_sales)})",
        f"Выручка в регионе East: {money(east)}",
        f"Выручка в регионе West: {money(west)}",
        f"Средняя цена за штуку (Sales / Quantity): {analysis.average(prices):.2f} $",
        f"Средний чек: {money(analysis.average_check(rows))}",
    ]
    return lines


def main():
    rows = load_rows(SOURCE)
    lines = build_answers(rows)
    text = "\n".join(lines) + "\n"
    print(text)
    ANSWERS.write_text(text, encoding="utf-8")

    charts.line_by_month(rows)
    charts.bar_by_category(rows)
    charts.hist_sales(rows)
    charts.scatter_sales_profit(rows)

    print("--- NumPy ---")
    numpy_lines = run_numpy_block(rows)
    NUMPY_OUT.write_text("\n".join(numpy_lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
