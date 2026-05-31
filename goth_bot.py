import telebot
from telebot import types
import random
import sqlite3

# ==========================DATA BASE==============================

conn = sqlite3.connect("database.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (id INTGER, name TEXT, xp INTEGER)
""")

conn.commit()

# =================================BOT===============================

TOKEN = "YOUR BOT TOKEN"

bot = telebot.TeleBot(TOKEN)

# ============================ QUOTE LIST========================

quotes = [
        " 🌙Страдание - это мудрость, которую нам предлагает любовь.",
        " ✨Притворись, что это не больно, это больно вдвойне.",
        " 🤍Все это бездна, поступки, желания, мечты и слова.",
        " 🖤Смерть не мучение, но конец всех из них."
        ]

#================================MUSIC LIST============================

music = [
       f"\nBela Lugosi's Dead — Bauhaus"
       f"\nA Forest — The Cure"
       f"\nLucretia My Reflection — The Sisters of Mercy"
       f"\nCrystal Castles - Kerosene"
       f"\nMoonchild — Fields of the Nephilim"
       f"\nLorelei — Cocteau Twins"
       f"\nIncubus Succubus II — Xmal Deutschland"
       f"\nRomeo's Distress — Christian Death"
       f"\nCrystal Castles - Good Times"
       f"\nMolchat Doma - Судно"
       f"\nWasteland — The Mission"
       f"\nSpellbound — Siouxsie and the Banshees"
       f"\nJoji - Slow Dancing in the Dark"
       f"\nShadowplay — Joy Division"
       ]

#===================================MOOD LIST============================

moods = [
    "🌙Лунная меланхолия",
    "🕯️Тихая пустота",
    "🦇Ночной странник",
    "🍂Осенняя апатия",
    "❄️Зимняя тоска",
    ]

#================================LONELY LIST===============================

lonely = [
    "🍷Иногда тишина лечит лучше людей.",
    "☾Ночь понимает лучше многих.",
    "𓆩♡𓆪Некоторые чувства нельзя объяснить словами.",
    "🌧️Дождь - лучший собеседник."
    ]

#==========================================XP===============================

def add_xp(user_id):

    cursor.execute(
        "SELECT * FROM users WHERE id = ?", (user_id,))

    user = cursor.fetchone()

    if user is None:
        return

    new_xp = user[2] + 1

    cursor.execute(
        "UPDATE users SET xp = ? WHERE id = ?", (new_xp, user_id))

    conn.commit()

#=======================================START=============================

@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(message.chat.id, "♱Ку, я готический бот!♱\n Напиши /help, чтобы узнать больше!)")
    user_name = message.from_user.first_name
    user_id = message.from_user.id

    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()

    if user is None:

       cursor.execute(
        "INSERT INTO users (id, name, xp) VALUES (?, ?, ?)", (user_id, user_name, 0))

       conn.commit()

      
#=================================ABOUT======================================
   
@bot.message_handler(commands=["about"])
def about(message):

    bot.send_message(message.chat.id,
                   "🌙Goth Bot v1.0\n\n"
                   "📜Атмосферные цитаты\n"
                   "🎧Музыкальные рекомендации\n"
                   "🖤Настроения\n"
                   "⛓️Мысли об одиночестве\n"
                   "⭐Систима уровней и рангов")
    
#================================HELP=====================================

@bot.message_handler(commands=["help"])
def hellp(message):
    bot.send_message(message.chat.id, "✞===Список команд===✞:\n\n /menu\n /profile\n /about")

    print("help works")


    #=============================PROFILE====================================

@bot.message_handler(commands=["profile"])
def profile(message):

    user_name = message.from_user.first_name
    user_id = message.from_user.id
    username = message.from_user.username
    
    cursor.execute(
        "SELECT * FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()

    level = get_lvl(user[2])

    rank = get_rank(level)

    xp_left = (level + 1) * 10 - user[2]

    bot.send_message(
        message.chat.id,
        f"🖤=== ПРОФИЛЬ ===🖤 \n\n"
        f"🌙 Имя: {user_name}\n"
        f"🕯️ XP: {user[2]}\n"
        f"🗡️ Уровень: {level}\n"
        f"🩸 Ранг: {rank}\n"
        f"📜 До следующего уровня: {xp_left} XP\n\n"
        f"🖤===============🖤")

    print("profile works")

    #=================================QUOTES=====================================

@bot.message_handler(func=lambda message: message.text == "🖤Цитата")
def quote(message):

    add_xp(message.from_user.id)

    random_quote = random.choice(quotes)

    bot.send_message(message.chat.id, random_quote)

    print("quotes works")

    #==================================MUSIC======================================

@bot.message_handler(func=lambda message: message.text == "🥀Музыка")
def music_command(message):

    add_xp(message.from_user.id)

    random_music = random.choice(music)

    bot.send_message(message.chat.id, f"Мои рекомендации специально для тебя✨:\n {random_music}")

    print("music works")

    #===============================MOODS======================================

@bot.message_handler(func=lambda message: message.text == "🌑Вайбик")
def mood_command(message):

    add_xp(message.from_user.id)

    random_mood = random.choice(moods)

    bot.send_message(message.chat.id, f"Твой вайбик✨: \n{random_mood}")

    print("moods works")

   #===================================LONELY==========================================

@bot.message_handler(func=lambda message: message.text == "👁️Одиночество")
def lonely_command(message):

    add_xp(message.from_user.id)

    random_lonely = random.choice(lonely)

    bot.send_message(message.chat.id, random_lonely)

    print("lonely works")

   #===================================MENU=========================================

@bot.message_handler(commands=["menu"])
def menu(message):

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)

    btn1 = types.KeyboardButton("🖤Цитата")
    btn2 = types.KeyboardButton("🥀Музыка")
    btn3 = types.KeyboardButton("🌑Вайбик")
    btn4 = types.KeyboardButton("👁️Одиночество")

    markup.add(btn1, btn2, btn3, btn4)

    bot.send_message(message.chat.id, "Выбирай🙃", reply_markup=markup)

    print("menu works")

       #=============================================== RANK ===========================================

def get_rank(level):

        if level < 5:
            return "🌑 Новичок"

        elif level < 10:
            return "🌙 Странник"

        elif level < 15:
            return "🦉 Скиталец"

        elif level < 20:
            return "🕯️ Ночной поэт"

        elif level < 30:
            return "🌧️ Хранитель тишины"

        elif level < 40:
            return "🖤 Повелитель ночей"

        else:
            return "🔮 Владыка ночи"  
   
    
       


                          #=================================LEVEL======================================

def get_lvl(xp):

    level = xp // 10

    return level

@bot.message_handler(func=lambda message:True)
def message(message):
    print(f"XP handler works")


    user_id = message.from_user.id

    cursor.execute(
        "SELECT * FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()

    xp = user[2]

    new_xp = xp + 1

    cursor.execute(
        "UPDATE users SET xp = ? WHERE id = ?", (new_xp, user_id))
    conn.commit()

    print(f"XP обновлен: {new_xp}")

 
   
#==========================================TURN ON BOT====================================


bot.polling(True)