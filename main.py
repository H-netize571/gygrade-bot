import asyncio
import random
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from aiogram.utils.keyboard import InlineKeyboardBuilder

# 🔑 Токен твоего бота
BOT_TOKEN = "8399296577:AAExCGQCSR3Ol7qBIw-F5IfxzQDFaie2Avw"

# 📢 Твой Telegram-канал (Бот должен быть админом здесь!)
TG_CHANNEL = "@gygradeoffical"

# Ссылка на твой TikTok
TIKTOK_URL = "https://www.tiktok.com/@jumoshdee.1"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# Проверка подписки в Telegram
async def check_user_subscription(user_id: int) -> bool:
    try:
        member = await bot.get_chat_member(chat_id=TG_CHANNEL, user_id=user_id)
        if member.status in ["left", "kicked"]:
            return False
        return True
    except Exception as e:
        print(f"Ошибка проверки подписки: {e}. Проверь, добавлен ли бот в админы канала {TG_CHANNEL}!")
        return False


# Клавиатура подписок
def get_subscription_keyboard():
    builder = InlineKeyboardBuilder()
    builder.button(text="📢 Подписаться на Telegram", url=f"https://t.me/{TG_CHANNEL[1:]}")
    builder.button(text="🎵 Подписаться на TikTok", url=TIKTOK_URL)
    builder.button(text="✅ Проверить подписку", callback_data="check_sub")
    builder.adjust(1)
    return builder.as_markup()


# Старт
@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    user_id = message.from_user.id
    is_subscribed = await check_user_subscription(user_id)

    if is_subscribed:
        await message.answer(
            "👋 Рад видеть тебя снова в **GyGrade Looks**!\n\n"
            "📸 **Отлично, теперь скидывай ваше лицо** (фото прямо, без фильтров и при хорошем освещении), "
            "и я проведу точный анализ твоих параметров!"
        )
    else:
        await message.answer(
            "Здравствуйте, для использования бота нужно подписаться на наши соцсети.",
            reply_markup=get_subscription_keyboard()
        )


# Проверка клика на кнопку
@dp.callback_query(F.data == "check_sub")
async def callback_check_sub(callback: types.CallbackQuery):
    user_id = callback.from_user.id
    is_subscribed = await check_user_subscription(user_id)

    if is_subscribed:
        await callback.answer("Подписка подтверждена! 🎉")
        await callback.message.answer(
            "Отлично, теперь скидывайте ваше лицо или что там такое, и я начну анализ! 📸"
        )
        await callback.message.delete()
    else:
        await callback.answer("❌ Вы подписались не на все соцсети!", show_alert=True)


# Обработка фото лица
@dp.message(F.photo)
async def process_photo(message: types.Message):
    user_id = message.from_user.id
    is_subscribed = await check_user_subscription(user_id)

    if not is_subscribed:
        await message.reply(
            "⚠️ Вы не можете оценивать лицо без подписки на наши соцсети!\n"
            "Пожалуйста, подпишитесь на каналы ниже 👇",
            reply_markup=get_subscription_keyboard()
        )
        return

    waiting_msg = await message.answer("🔍 *Сканирую структуру лица... Анализирую углы и симметрию...*")
    
    # Имитация работы ИИ
    await asyncio.sleep(2.5)
    
    eye_score = round(random.uniform(4.0, 9.5), 1)
    jaw_score = round(random.uniform(4.0, 9.5), 1)
    sym_score = round(random.uniform(4.0, 9.5), 1)
    mid_score = round(random.uniform(4.0, 9.5), 1)
    hair_score = round(random.uniform(4.0, 9.5), 1)
    
    overall = round((eye_score + jaw_score + sym_score + mid_score + hair_score) / 5, 1)
    
    if overall >= 8.0:
        tier = "Gigachad 👑"
    elif overall >= 7.0:
        tier = "Pretty Boy 😎"
    elif overall >= 5.5:
        tier = "Average Joe 😐"
    else:
        tier = "Unlucky 💀"

    verdict = (
        f"📊 **LOOKSMAXXING VERDICT (GyGrade Looks):**\n\n"
        f"• **Глаза (Eye Area):** {eye_score}/10\n"
        f"• **Челюсть (Jawline):** {jaw_score}/10\n"
        f"• **Симметрия (Symmetry):** {sym_score}/10\n"
        f"• **Средняя треть (Midface):** {mid_score}/10\n"
        f"• **Линия волос (Hairline):** {hair_score}/10\n\n"
        f"🔥 **Общий балл (Overall): {overall}/10**\n"
        f"🏆 **Твой ранг:** {tier}"
    )
    
    await waiting_msg.delete()
    await message.reply(verdict)


# Запуск
async def main():
    print("Бот GyGrade Looks запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
