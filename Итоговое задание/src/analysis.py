import os
import numpy as np
import matplotlib.pyplot as plt
from load_data import load_sales_data


def calc_row_revenue(row):
    return row["price"] * row["quantity"]


def calc_total_revenue(records):
    return sum(calc_row_revenue(row) for row in records)


def group_revenue_by_key(records, key):
    totals = {}
    for row in records:
        group_name = row[key]
        totals[group_name] = totals.get(group_name, 0.0) + calc_row_revenue(row)
    return totals


def get_top_group(totals_dict):
    """Возвращает пару (ключ, значение) с максимальной выручкой."""
    return max(totals_dict.items(), key=lambda item: item[1])


def calc_average_check(records):
    if not records:
        return 0.0
    
    return calc_total_revenue(records) / len(records)


def save_answers(filepath, lines):
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, mode="w", encoding="utf-8") as file:
        for line in lines:
            file.write(line + "\n")


def run_numpy_block(records):
    revenues = [calc_row_revenue(row) for row in records]
    values = np.array(revenues)

    print("\n--- Блок NumPy ---")
    print("Форма одномерного массива выручки:", values.shape)
    print(f"Среднее: {values.mean():.2f}, Максимум: {values.max():.2f}")

    above_average = values[values > values.mean()]
    print("Количество заказов выше среднего чека:", len(above_average))

    table = np.array([[row["price"], row["quantity"]] for row in records])
    print("Форма двумерной таблицы (цена, количество):", table.shape)
    print("Первые 3 строки и 2 столбца:\n", table[:3, :2])


def build_charts(records, by_month, by_category, charts_dir="charts"):
    os.makedirs(charts_dir, exist_ok=True)

    # 1. Линейный график — выручка по месяцам
    months = sorted(by_month.keys())
    month_values = [by_month[m] for m in months]

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(months, month_values, marker="o", linewidth=2, color="#1f77b4")
    ax.set_title("Динамика выручки по месяцам (2026)")
    ax.set_xlabel("Месяц")
    ax.set_ylabel("Выручка, руб.")
    ax.grid(True, linestyle="--", alpha=0.5)
    fig.savefig(os.path.join(charts_dir, "by_month.png"), dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 2. Столбчатая диаграмма — выручка по категориям (ось Y с нуля)
    sorted_cats = sorted(by_category.items(), key=lambda x: x[1], reverse=True)
    cat_names = [item[0] for item in sorted_cats]
    cat_values = [item[1] for item in sorted_cats]

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.bar(cat_names, cat_values, color="#2ca02c")
    ax.set_ylim(bottom=0)
    ax.set_title("Выручка по товарным категориям")
    ax.set_xlabel("Категория")
    ax.set_ylabel("Выручка, руб.")
    plt.xticks(rotation=20)
    fig.savefig(os.path.join(charts_dir, "by_category.png"), dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 3. Гистограмма — распределение суммы заказа (выручки)
    revenues = [calc_row_revenue(row) for row in records]

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.hist(revenues, bins=20, color="#ff7f0e", edgecolor="black")
    ax.set_title("Распределение суммы заказа")
    ax.set_xlabel("Сумма заказа, руб.")
    ax.set_ylabel("Количество заказов")
    fig.savefig(os.path.join(charts_dir, "revenue_hist.png"), dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 4. Точечный график (scatter) — цена товара и количество в заказе
    prices = [row["price"] for row in records]
    quantities = [row["quantity"] for row in records]

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.scatter(prices, quantities, alpha=0.6, color="#9467bd")
    ax.set_title("Зависимость количества единиц от цены товара")
    ax.set_xlabel("Цена за единицу, руб.")
    ax.set_ylabel("Количество, шт.")
    fig.savefig(os.path.join(charts_dir, "price_vs_quantity.png"), dpi=160, bbox_inches="tight")
    plt.close(fig)


def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    csv_path = os.path.join(base_dir, "data", "source.csv")
    answers_path = os.path.join(base_dir, "results", "answers.txt")
    charts_path = os.path.join(base_dir, "charts")

    records = load_sales_data(csv_path)


    row_count = len(records)
    total_rev = calc_total_revenue(records)
    by_category = group_revenue_by_key(records, "category")
    top_cat, top_cat_val = get_top_group(by_category)
    by_month = group_revenue_by_key(records, "month")
    by_city = group_revenue_by_key(records, "city")
    avg_check = calc_average_check(records)

    rostov_rev = by_city.get("Rostov-on-Don", 0.0)
    moscow_rev = by_city.get("Moscow", 0.0)

    answers = [
        f"1. Строк прочитано из файла: {row_count}",
        f"2. Общая выручка: {total_rev:,.2f} руб.".replace(",", " "),
        f"3. Самая доходная категория: {top_cat} ({top_cat_val:,.2f} руб.)".replace(",", " "),
        "4. Выручка по месяцам:",
    ]
    for m in sorted(by_month.keys()):
        answers.append(f"   - {m}: {by_month[m]:,.2f} руб.".replace(",", " "))

    answers.extend([
        (
            f"5. Сравнение городов: Rostov-on-Don ({rostov_rev:,.2f} руб.) "
            f"против Moscow ({moscow_rev:,.2f} руб.)"
        ).replace(",", " "),
        f"6. Средний чек (выручка на заказ): {avg_check:,.2f} руб.".replace(",", " "),
    ])

    for line in answers:
        print(line)

    save_answers("results/answers.txt", answers)
    run_numpy_block(records)
    build_charts(records, by_month, by_category)
    print("\nГотово! Результаты сохранены в results/answers.txt, графики — в папку charts/.")


if __name__ == "__main__":
    main()
