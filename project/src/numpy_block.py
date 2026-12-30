import numpy as np


def run_numpy_block(rows):
    out = []

    # 1. Числа из одного столбца (Sales)
    values = np.array([row["Sales"] for row in rows])
    out.append(f"values.shape = {values.shape}")  # сколько значений в массиве
    out.append(f"mean = {values.mean():.2f}, max = {values.max():.2f}")

    # 2. Булева маска: сколько продаж выше среднего
    above_average = values[values > values.mean()]
    out.append(f"Значений выше среднего: {len(above_average)}")

    # 3. Таблица из двух числовых столбцов: Sales и Quantity
    table = np.array([[row["Sales"], row["Quantity"]] for row in rows])
    out.append(f"table.shape = {table.shape}")
    out.append(f"table[:3, :2] =\n{table[:3, :2]}")

    for line in out:
        print(line)
    return out
