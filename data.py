BASE_URL = "https://ez-route.stand.praktikum-services.ru/"

FROM_ADDRESS = "Хамовнический вал, 34"
TO_ADDRESS = "Зубовский бульвар, 37"
SAME_ADDRESS = "Хамовнический вал, 34"

ROUTE_TABS = {
    "optimal": "Оптимальный",
    "fast": "Быстрый",
    "custom": "Свой",
}

TRANSPORT_TYPES = {
    "car": 1,
    "walk": 2,
    "taxi": 3,
    "bike": 4,
    "scooter": 5,
    "drive": 6,
}

ACTION_BUTTONS = {
    "taxi": "Вызвать такси",
    "drive": "Забронировать",
}

TAXI_TARIFFS = {
    "Рабочий": "Для деловых особ, которых отвлекают",
    "Сонный": "Для тех, кто не выспался",
    "Отпускной": "Если пришла пора отдохнуть",
    "Разговорчивый": "Если мысли не выходят из головы",
    "Утешительный": "Если хочется свернуться калачиком",
    "Глянцевый": "Если нужно блистать",
}

WORK_TARIFF = "Рабочий"
LAPTOP_CHECKBOX = "Столик для ноутбука"

ORDER_FORM_FIELDS = [
    "Телефон",
    "Способ оплаты",
    "Комментарий водителю",
    "Требования к заказу",
]

SEARCHING_TITLE = "Поиск машины"
MORE_ABOUT_TRIP_TITLE = "Еще про поездку"

CUSTOM_TRANSPORT_KEYS = [
    'car',
    'walk',
    'taxi',
    'bike',
    'scooter',
    'drive',
]
