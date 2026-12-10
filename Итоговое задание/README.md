# Анализ продаж магазина за первое полугодие 2026 года

**Автор**: Миктадова Мария, ММ-7   
**Исследовательский вопрос**: Какие товарные категории, города и месяцы приносят наибольшую выручку и как распределяется средний чек?

## Описание данных
В работе используется файл `data/source.csv` (350 записей о заказах за январь–июнь 2026 года).  
Основные столбцы:
- `order_id` — уникальный идентификатор заказа;
- `date` — дата оформления заказа (`2026-01-01` — `2026-06-30`);
- `city` — город продажи (`Rostov-on-Don`, `Moscow`, `Saint Petersburg`, `Kazan`, `Yekaterinburg`);
- `category` — категория товара (`Electronics`, `Clothing`, `Home & Garden`, `Sports`, `Books`, `Food & Drinks`);
- `price` — цена за единицу товара (руб.);
- `quantity` — количество единиц в заказе (шт.);
- `payment_method` — способ оплаты (`Card`, `Online`, `Cash`).

## Структура репозитория
- `data/source.csv` — исходный набор данных;
- `src/load_data.py` — модуль чтения CSV-файла и приведения типов данных;
- `src/analysis.py` — расчёт показателей, блок анализа на NumPy и генерация графиков Matplotlib;
- `results/answers.txt` — текстовый файл с ответами на исследовательские вопросы;
- `charts/` — 4 визуализации (`by_month.png`, `by_category.png`, `revenue_hist.png`, `price_vs_quantity.png`);
- `dashboard/LINK.txt` и `dashboard/dashboard.png` — публичная ссылка и скриншот дашборда в Yandex DataLens;
- `report.md` — аналитические выводы и ограничения исследования.

## Как запустить проект
1. Установите зависимости (если не установлены):
   ```bash
   pip install numpy matplotlib
   ```
2. Из корневой папки проекта запустите скрипт анализа:
   ```bash
   python src/analysis.py
   ```
3. После выполнения результаты обновятся в `results/answers.txt`, а графики сохранятся в папку `charts/`.

## Дашборд Yandex DataLens
Интерактивный дашборд доступен по ссылке в файле `https://datalens.yandex/tbqkeoj7p4wsc?_share_link=public`.
