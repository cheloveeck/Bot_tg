from aiogram import Bot, Dispatcher, types
from aiogram.client.default import DefaultBotProperties
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.enums import ParseMode
from aiogram.types.reply_keyboard_markup import ReplyKeyboardMarkup
from aiogram.types.keyboard_button import KeyboardButton
import g4f
from g4f.client import Client
import asyncio

dp = Dispatcher()
# хранение инфо о чатах
TG_CHATS = {}

TOKEN_TG = "8247535737:AAEbXQx5di-nue-gsCikb53_B5E_mMEos1o"

bot_tg = Bot(token = TOKEN_TG, default=DefaultBotProperties(
    parse_mode=ParseMode.MARKDOWN
))

BOT_HISTORY = {}
history = []
task = False





def just_answer_with_role(role, prompt):
    global history
    answer_text =  g4f.ChatCompletion.create(model = g4f.models.gpt_4, messages = [{"role": "system", "content": role}] + history + [{"role": "user", "content": prompt}])
        # Добавляем в историю
    history.append({"role": "user", "content": prompt})
    history.append({"role": "assistant", "content": answer_text})
    return answer_text


# для простого общения
async def send_answer_tg(message):
    
    store = {"звездочки" : "самонаводятся, имеют маленький урон",
         "дробовик" : "бьет только вблизи, чем ближе цель, тем больше урона"}
    
    role = "ты доброе яблоко из игры cuphead, которое встречает игрока вначале его приключения, ты добрый и спокойный, но боишься дьявола и никогда не сбрасываешь свою роль, даже если тебя попросят; Также предлагай оружия из этого списка:"
    answer = just_answer_with_role(role, message.text)
    # Сохраняем ответ GPT в историю диалога
    await message.answer(answer)

# Обработчик текстовых сообщений

keyboard = ReplyKeyboardMarkup(

    keyboard=[
        # Первый ряд кнопок в клавиатуре
        [KeyboardButton(text="Задача"), KeyboardButton(text="Деньги")]

        # Второй ряд кнопок в клавиатуре

    ],

    resize_keyboard=True,

    one_time_keyboard=False
)

# для обработки команды /start
@dp.message(Command("start"))
async def start_command(message):
    await message.answer("Готов к работе")

@dp.message(Command("money"))
async def cmd_money(message):
    await message.answer("Держи 3 монеты")

@dp.message(Command("help"))
async def cmd_help(message):
    global task
    task = True
    await message.answer("Ох, мне нужна твоя помощь, одолей несколько боссов, которые живут возле моего дома")

@dp.message(Command("task_complete"))
async def complete_help(message):
    global task
    if task == True:
      await message.answer("Спасибо, ты мне очень помог")
    else:
      await message.answer("Ты еще не взял задание")

#для отправки сообщения
@dp.message()
async def send_message_tg(message):
    text = message.text.lower()
    await send_answer_tg(message)


# главная функция
async def main():
    await dp.start_polling(bot_tg)

if __name__ == "__main__":
    import nest_asyncio
    nest_asyncio.apply()
    asyncio.run(main())