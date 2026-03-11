# Sprint_n — Яндекс.Маршруты

Проект с UI-автотестами на Selenium + Pytest + Allure для учебного сервиса Яндекс.Маршруты.

## Стек
- Python
- Pytest
- Selenium WebDriver
- Allure

## Установка
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Запуск тестов
```bash
pytest tests --alluredir=allure-results
```

## Генерация отчёта Allure
```bash
allure generate allure-results -o allure-report --clean
```

## Что важно проверить локально
Сервис учебный и в нём бывают изменения/баги. Перед отправкой проекта:
1. Один раз прогони весь набор.
2. Если какой-то сценарий стабильно падает из-за бага продукта, пометь его `@pytest.mark.xfail(reason="...")`.
3. Сгенерируй `allure-report` и добавь в репозиторий только папку отчёта.

## Структура
- `data.py` — тестовые данные
- `pages/` — Page Object классы
- `locators/` — локаторы
- `tests/` — тесты по функциональным блокам
