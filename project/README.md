# Продажи магазина: категории, регионы и месяцы

**Автор:** Кияшко Александр Игоревич ФИ-1

## Данные

Файл `data/source.csv` — открытый учебный набор **Sample Superstore** (Kaggle): заказы
розничного магазина в США за 2014–2017 годы, 9 994 строки. Столбцы: дата заказа и
доставки, способ доставки, сегмент клиента, город, штат, регион, категория, подкатегория,
`Sales` (выручка), `Quantity`, `Discount`, `Profit`.

## Исследовательский вопрос

Какие категории и регионы дают больше выручки и как выручка меняется по месяцам?

## Как запустить

Нужен Python 3 и библиотеки `numpy` и `matplotlib`:

```
pip install numpy matplotlib
python src/main.py
```

Программа читает `data/source.csv`, печатает результаты, записывает их в
`results/answers.txt` (и вывод NumPy в `results/numpy_output.txt`) и сохраняет четыре
графика в `charts/`. Все числа считаются при запуске, вручную ничего не вписано.

## Структура

```
README.md
data/source.csv          исходный файл
src/load_data.py         чтение CSV, разбор дат и чисел
src/analysis.py          функции подсчёта (суммы, группы, месяцы, среднее)
src/numpy_block.py       блок NumPy (массив, маска, таблица)
src/charts.py            графики Matplotlib
src/main.py              точка входа
results/answers.txt      ответы программы
charts/                  by_month, by_category, hist_sales, scatter_sales_profit
dashboard/               ссылка на дашборд DataLens и скриншот
report.md                пять выводов
```

## Особенности данных

В столбцах с датами два формата: `4/15/2017` и `11-08-2016`. В обоих случаях порядок
«месяц, день, год»; для дат с дефисами это проверено по `Ship Date`: доставка не бывает
раньше заказа. Разбор — в функции `parse_date` в `src/load_data.py`.

## Дашборд

Публичная ссылка на дашборд Yandex DataLens: см. `dashboard/LINK.txt`.
Скриншот: `dashboard/dashboard.png`.
