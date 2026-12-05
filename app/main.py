from fastapi import FastAPI
from fastapi.responses import HTMLResponse # Импортируем HTMLResponse
from fastapi.staticfiles import StaticFiles
from app.routers import categories, products, users, reviews, cart, orders


# Создаём приложение FastAPI
app = FastAPI(
    title="FastAPI Интернет-магазин",
    version="0.1.0",
)

# Подключаем маршруты категорий
app.include_router(categories.router)
app.include_router(products.router)
app.include_router(users.router)
app.include_router(reviews.router)
app.include_router(cart.router)
app.include_router(orders.router)

# Корневой эндпоинт, который ЮKassa увидит при модерации
@app.get("/", response_class=HTMLResponse)
async def root():
    """
    Корневой маршрут с информацией о самозанятом и каталогом для модерации ЮKassa.
    """
    return """
    <html>
        <head>
            <title>Интернет-магазин / Услуги самозанятого</title>
            <meta charset="utf-8">
        </head>
        <body style="font-family: Arial, sans-serif; max-width: 800px; margin: 40px auto; padding: 0 20px; color: #333;">
            <h1>Интернет-магазин</h1>
            <p><strong>Самозанятый:</strong> Соколов Кирилл Александрович</p>
            <p><strong>ИНН:</strong> [Впиши_сюда_свой_ИНН]</p>
            <hr>
            <h3>Каталог товаров и услуг:</h3>
            <ul>
                <li><strong>Товар / Услуга №1</strong> — 100 рублей<br>Описание услуги, условия выполнения и доставки.</li>
                <li><strong>Товар / Услуга №2</strong> — 500 рублей<br>Описание второй позиции, порядок оказания.</li>
            </ul>
            <h3>Контакты и условия</h3>
            <p>Email для связи: support@example.com</p>
            <p>Оплата заказов происходит через платежную систему ЮKassa в соответствии с законодательством РФ (54-ФЗ).</p>
        </body>
    </html>
    """

app.mount("/media", StaticFiles(directory="media"), name="media")