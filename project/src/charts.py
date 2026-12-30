from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import analysis

COLOR = "#257de0"
CHARTS_DIR = Path(__file__).resolve().parent.parent / "charts"


def _style(ax):
    ax.grid(axis="y", color="#e5e5e5", linewidth=0.8)
    ax.set_axisbelow(True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)


def line_by_month(rows, path=CHARTS_DIR / "by_month.png"):
    months = analysis.sum_by_month(rows)
    labels = list(months)
    values = list(months.values())

    fig, ax = plt.subplots(figsize=(10, 4.5))
    ax.plot(range(len(values)), values, color=COLOR, linewidth=2)
    ax.set_title("Выручка по месяцам")
    ax.set_xlabel("Месяц заказа")
    ax.set_ylabel("Выручка, $")
    ticks = range(0, len(labels), 6)
    ax.set_xticks(list(ticks))
    ax.set_xticklabels([labels[i] for i in ticks])
    _style(ax)
    fig.savefig(path, dpi=160, bbox_inches="tight")
    plt.close(fig)


def bar_by_category(rows, path=CHARTS_DIR / "by_category.png"):
    sums = analysis.sum_by_group(rows, "Category")
    categories = sorted(sums, key=sums.get, reverse=True)
    values = [sums[c] for c in categories]

    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.bar(categories, values, color=COLOR, width=0.55)
    ax.set_title("Выручка по категориям")
    ax.set_xlabel("Категория")
    ax.set_ylabel("Выручка, $")
    ax.set_ylim(bottom=0)
    _style(ax)
    fig.savefig(path, dpi=160, bbox_inches="tight")
    plt.close(fig)


def hist_sales(rows, path=CHARTS_DIR / "hist_sales.png"):
    values = np.array([row["Sales"] for row in rows])
    limit = np.percentile(values, 99)
    shown = values[values <= limit]

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.hist(shown, bins=40, color=COLOR, edgecolor="white", linewidth=0.5)
    limit_text = f"{limit:,.0f}".replace(",", " ")
    ax.set_title(f"Распределение суммы строки заказа (99% строк, до {limit_text} $)")
    ax.set_xlabel("Sales, $")
    ax.set_ylabel("Число строк")
    _style(ax)
    fig.savefig(path, dpi=160, bbox_inches="tight")
    plt.close(fig)


def scatter_sales_profit(rows, path=CHARTS_DIR / "scatter_sales_profit.png"):
    sales = [row["Sales"] for row in rows]
    profit = [row["Profit"] for row in rows]

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(sales, profit, s=8, color=COLOR, alpha=0.35, linewidths=0)
    ax.axhline(0, color="#999999", linewidth=0.8)
    ax.set_title("Выручка и прибыль строк заказов")
    ax.set_xlabel("Sales, $")
    ax.set_ylabel("Profit, $")
    ax.grid(color="#e5e5e5", linewidth=0.8)
    ax.set_axisbelow(True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    fig.savefig(path, dpi=160, bbox_inches="tight")
    plt.close(fig)
