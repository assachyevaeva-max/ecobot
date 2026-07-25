bot = telebot.TeleBot('8552610151:AAEtgiF4f97whYqf5LG2DYT7UwIasnmqPcc')

@bot.message_hamdler(commands=["start"])
def send_welcome(message):
    bot.send_message(message.chat.id,"Hello! This is a stupid bot to give memes abaut eco&natue P.S. dont use /meme")

@bot.message_hamdler(commands=["meme"])
def send_help(message):
    bot.send_message(message.chat.id,""" Choose the theme:
   /animal 
   /67
   /grass
   /atmosphere_mass""")


@bot.message_hamdler(commands=["animal"])
def send_animal(message):
    animals = os.listdir('animal')
    animal = random.choice(animals)
    with open(f"/animal/{animal}", "rb", encoding="utf-8") as photo:
          bot.send_photo(message.chat.id, photo)

@bot.message_hamdler(commands=["animal"])
def send_rotting(message):
     bot.send_message(message.chat.id,"""
67676767676676767676767676767676767676776767766767
6767667667676767667676767676767766767766767676767767

           676767676676767                    676767676767676676767676
        6767            6767                  676767676767676767676767
      6767                                                    676767
      6767                                                  676767
      6767                                                 676767
      6767                                                676767
      67676767676767667                                  676767 
      6767        67676767                              676767
      6767           676767                            676767
      6767           676767                           676767
       676767676767676767                            676767




""")
     bot.send_message(message.chat.id,"""
ты тупой? ах да, умный бы это не читал
     """)
   
