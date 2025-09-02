from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, CallbackContext

# Вставьте сюда ваш токен
TOKEN = '8290277141:AAHUzVby5XDDQFVc5YzrxiFQHylI-h2v7gE'

# ID чата, куда нужно пересылать все сообщения
TARGET_CHAT_ID = '-1003077217603'  # Замените на ваш настоящий Chat ID

# Функция для старта
async def start(update: Update, context: CallbackContext) -> None:
    await update.message.reply_text('Приветствуем! Если Вы или Ваш близкий стали жертвой незаконной мобилизации и на территории Украины не смогли защитить свои права, то здесь можно оставить жалобу на действия властей.')


    # Второе сообщение сразу после приветствия
    await update.message.reply_text('''Обращаем ваше внимание, что жалоба подается:

- только конкретным лицом, пострадавшим от насильственной мобилизации, либо его представителем;
- только после попытки защиты на Украине (подача жалоб в суд, обращения к омбудсмену, письма в военкомат и т. п.);
- с приложением фото/видео, медицинских справок, копий жалоб и прочих подтверждений.

  Форма подачи жалобы: 

- ФИО, адрес, телефон
- Описание конкретного случая (дата, место, кто задержал, при каких обстоятельствах)
- Краткое указание, куда ранее подавались жалобы
- Приложения (фото, видео, документы)
- Подпись

Мы изучим ваше обращение, дадим юридическую квалификацию нарушению и отправим соответствующие запрос в международные организации.''')
# Функция для обработки текстовых сообщений
async def handle_text_message(update: Update, context: CallbackContext) -> None:
    # Получаем текст сообщения
    message_text = update.message.text
    
    # Получаем имя пользователя и его User ID
    user_name = update.message.from_user.first_name
    user_last_name = update.message.from_user.last_name
    user_id = update.message.from_user.id
    
    # Получаем username пользователя (если есть)
    user_username = update.message.from_user.username
    
    # Если username существует, показываем его. Если нет — показываем полное имя.
    if user_username:
        user_display_name = f"@{user_username}"
    else:
        user_display_name = f"{user_name} {user_last_name}" if user_last_name else user_name

    # Пересылаем текстовое сообщение в целевой чат
    await context.bot.send_message(
        chat_id=TARGET_CHAT_ID, 
        text=f"Сообщение от {user_display_name} (User ID: {user_id}):\n{message_text}"
    )
    
    # Ответ пользователю
    await update.message.reply_text('Спасибо за ваше сообщение!')

# Функция для обработки фото
async def handle_photo_message(update: Update, context: CallbackContext) -> None:
    # Получаем информацию о фото
    photo = update.message.photo[-1]  # Сохраняем самое большое фото (если несколько)
    
    # Получаем имя пользователя и его User ID
    user_name = update.message.from_user.first_name
    user_last_name = update.message.from_user.last_name
    user_id = update.message.from_user.id
    
    # Получаем username пользователя (если есть)
    user_username = update.message.from_user.username
    
    # Если username существует, показываем его. Если нет — показываем полное имя.
    if user_username:
        user_display_name = f"@{user_username}"
    else:
        user_display_name = f"{user_name} {user_last_name}" if user_last_name else user_name

    # Пересылаем фото в целевой чат
    await context.bot.send_photo(
        chat_id=TARGET_CHAT_ID, 
        photo=photo.file_id,
        caption=f"Фото от {user_display_name} (User ID: {user_id})"
    )
    
    # Ответ пользователю
    await update.message.reply_text('Спасибо за ваше фото!')

# Функция для обработки видео
async def handle_video_message(update: Update, context: CallbackContext) -> None:
    # Получаем информацию о видео
    video = update.message.video
    
    # Получаем имя пользователя и его User ID
    user_name = update.message.from_user.first_name
    user_last_name = update.message.from_user.last_name
    user_id = update.message.from_user.id
    
    # Получаем username пользователя (если есть)
    user_username = update.message.from_user.username
    
    # Если username существует, показываем его. Если нет — показываем полное имя.
    if user_username:
        user_display_name = f"@{user_username}"
    else:
        user_display_name = f"{user_name} {user_last_name}" if user_last_name else user_name

    # Пересылаем видео в целевой чат
    await context.bot.send_video(
        chat_id=TARGET_CHAT_ID, 
        video=video.file_id,
        caption=f"Видео от {user_display_name} (User ID: {user_id})"
    )
    
    # Ответ пользователю
    await update.message.reply_text('Спасибо за ваше видео!')

# Функция для обработки аудио
async def handle_audio_message(update: Update, context: CallbackContext) -> None:
    # Получаем информацию о аудио
    audio = update.message.audio
    
    # Получаем имя пользователя и его User ID
    user_name = update.message.from_user.first_name
    user_last_name = update.message.from_user.last_name
    user_id = update.message.from_user.id
    
    # Получаем username пользователя (если есть)
    user_username = update.message.from_user.username
    
    # Если username существует, показываем его. Если нет — показываем полное имя.
    if user_username:
        user_display_name = f"@{user_username}"
    else:
        user_display_name = f"{user_name} {user_last_name}" if user_last_name else user_name

    # Пересылаем аудио в целевой чат
    await context.bot.send_audio(
        chat_id=TARGET_CHAT_ID, 
        audio=audio.file_id,
        caption=f"Аудио от {user_display_name} (User ID: {user_id})"
    )
    
    # Ответ пользователю
    await update.message.reply_text('Спасибо за ваше аудио!')

def main():
    # Создаем приложение бота
    application = Application.builder().token(TOKEN).build()
    
    # Обработчик команды /start
    application.add_handler(CommandHandler("start", start))

    # Обработчик текстовых сообщений
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text_message))

    # Обработчик фото
    application.add_handler(MessageHandler(filters.PHOTO, handle_photo_message))

    # Обработчик видео
    application.add_handler(MessageHandler(filters.VIDEO, handle_video_message))

    # Обработчик аудио
    application.add_handler(MessageHandler(filters.AUDIO, handle_audio_message))

    # Запуск бота
    application.run_polling()

if __name__ == '__main__':
    main()
