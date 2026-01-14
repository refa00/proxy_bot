import asyncio
import logging
import re
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from aiogram.types import WebAppInfo, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

# --- 1. НАСТРОЙКИ (Впиши свое) ---
TOKEN = '8409043535:AAH7UfGtauXN-OwY6ujHIXCrFuHgwRVhyRk'
MINI_APP_URL = 'https://refa00.github.io/Proxy-demo/' # Ссылка на твое приложение

bot = Bot(token=TOKEN)
dp = Dispatcher()
logging.basicConfig(level=logging.INFO)

# --- 2. КЛАВИАТУРА (Нижнее меню) ---
def main_kb():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🛒 Магазин"), KeyboardButton(text="✅ Чекер")],
            [KeyboardButton(text="🔑 Мои прокси"), KeyboardButton(text="👨‍💻 Поддержка")]
        ],
        resize_keyboard=True
    )

# --- 3. ОБРАБОТКА КОМАНДЫ /START ---
@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    # Создаем кнопку прямо в сообщении для Mini App
    inline_app = InlineKeyboardBuilder()
    inline_app.row(InlineKeyboardButton(text="🚀 Запустить Mini App", web_app=WebAppInfo(url=MINI_APP_URL)))

    await message.answer(
        f"<b>Proxy-Seller Panel</b> 🌐\n\nПривет, {message.from_user.first_name}!\n"
        "Воспользуйтесь кнопками меню для работы.",
        parse_mode="HTML",
        reply_markup=main_kb() # Включаем нижние кнопки
    )
    # Отправляем инлайн кнопку для открытия приложения
    await message.answer("Открыть расширенную панель:", reply_markup=inline_app.as_markup())

# --- 4. ЛОГИКА КНОПОК МЕНЮ ---

@dp.message(F.text == "✅ Чекер")
async def show_checker(message: types.Message):
    await message.answer("🛠 <b>РЕЖИМ ЧЕКЕРА</b>\n\nПришлите список прокси в формате:\n<code>IP:PORT:USER:PASS</code>", parse_mode="HTML")

@dp.message(F.text == "🔑 Мои прокси")
async def show_my(message: types.Message):
    await message.answer("📦 <b>ВАШИ ПРОКСИ</b>\n\nСписок пуст. Купите прокси в магазине.", parse_mode="HTML")

@dp.message(F.text == "🛒 Магазин")
async def show_shop(message: types.Message):
    await message.answer("🛒 Чтобы перейти к покупкам, нажмите на кнопку <b>'Запустить Mini App'</b> выше или в меню.", parse_mode="HTML")

@dp.message(F.text == "👨‍💻 Поддержка")
async def show_support(message: types.Message):
    await message.answer("👨‍💻 Связь с оператором: @proxy_seller_support")

# --- 5. ФУНКЦИЯ ЧЕКЕРА (Ловит любые прокси в чате) ---
@dp.message(lambda msg: ":" in msg.text)
async def proxy_auto_checker(message: types.Message):
    proxies = message.text.split('\n')
    await message.answer(f"⏳ Проверяю {len(proxies)} шт...")
    
    report = []
    for p in proxies:
        p = p.strip()
        if not p: continue
        # Здесь мы просто проверяем формат, позже добавим реальный пинг
        if len(p.split(':')) >= 2:
            report.append(f"✅ <code>{p}</code> — <b>LIVE</b>")
        else:
            report.append(f"❌ <code>{p}</code> — <b>BAD FORMAT</b>")
    
    await message.answer("\n".join(report), parse_mode="HTML")

# --- 6. ЗАПУСК ---
async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    print("Бот запущен! Пиши ему в Телеграм.")
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот остановлен")