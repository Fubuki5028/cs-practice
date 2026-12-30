def count_rows(rows):
    # Сколько строк в данных.
    return len(rows)


def total(rows, column):
    # Сумма числового столбца.
    return sum(row[column] for row in rows)


def sum_by_group(rows, group_column, value_column="Sales"):
    # Словарь {группа: сумма значений}, например выручка по категориям.
    result = {}
    for row in rows:
        key = row[group_column]
        result[key] = result.get(key, 0.0) + row[value_column]
    return result


def top_group(rows, group_column, value_column="Sales"):
    # Группа с самым большим значением: (название, сумма).
    sums = sum_by_group(rows, group_column, value_column)
    name = max(sums, key=sums.get)
    return name, sums[name]


def sum_by_month(rows, value_column="Sales"):
    # Словарь {'2017-01': сумма}, отсортированный по времени.
    result = {}
    for row in rows:
        key = row["Order Date"].strftime("%Y-%m")
        result[key] = result.get(key, 0.0) + row[value_column]
    return dict(sorted(result.items()))


def sum_by_year(rows, value_column="Sales"):
    # Словарь {год: сумма}, отсортированный по годам.
    result = {}
    for row in rows:
        year = row["Order Date"].year
        result[year] = result.get(year, 0.0) + row[value_column]
    return dict(sorted(result.items()))


def best_month(rows, value_column="Sales"):
    # Месяц с максимальной суммой: ('2017-11', значение).
    months = sum_by_month(rows, value_column)
    name = max(months, key=months.get)
    return name, months[name]


def compare_groups(rows, group_column, first, second, value_column="Sales"):
    # Сравнивает две группы (например, два региона): возвращает две суммы.
    sums = sum_by_group(rows, group_column, value_column)
    return sums[first], sums[second]


def unit_prices(rows):
    # Своя формула: цена за штуку = Sales / Quantity для каждой строки.
    return [row["Sales"] / row["Quantity"] for row in rows]


def average(values):
    # Среднее значение списка чисел.
    return sum(values) / len(values)


def average_check(rows):
    # Средний чек = общая выручка / число уникальных заказов (Order ID).
    orders = {row["Order ID"] for row in rows}
    return total(rows, "Sales") / len(orders)
