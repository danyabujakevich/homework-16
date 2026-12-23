# Universal Data Importer

Учебный проект на Python. Он читает товары из CSV, JSON, XML, а также (при установке зависимостей) YAML и Excel.

## Запуск

1. Установить Python 3.10 или новее.
2. Установить зависимости:

   ```bash
   pip install -r requirements.txt
   ```

3. Запустить программу из папки проекта:

   ```bash
   python main.py
   ```

4. Запустить тесты:

   ```bash
   pytest -v
   ```

## Покрытие тестами

```bash
pip install pytest-cov
pytest --cov=. --cov-report=term-missing
pytest --cov=. --cov-report=html
```

## Как устроен проект

- `models/product.py` — класс товара.
- `adapters/` — чтение разных форматов и приведение их к общей структуре.
- `services/importer.py` — создание объектов Product.
- `services/analyzer.py` — анализ товаров без знания формата файла.
- `services/exporter.py` — экспорт товаров и отчётов.
- `services/adapter_factory.py` — выбор адаптера по расширению файла.

## Исправление ошибок

Адаптеры проверяют обязательные поля, ID и цену. Ошибки чтения и неправильные данные приводят к понятному исключению. Неуспешный файл можно пропустить, не останавливая пакетную обработку.

## Добавление нового формата

Нужно создать класс-наследник `DataAdapter`, реализовать `read_raw()` и при необходимости `normalize()`, а затем зарегистрировать его расширение в `ADAPTERS` в `services/adapter_factory.py`. Анализатор менять не нужно.
