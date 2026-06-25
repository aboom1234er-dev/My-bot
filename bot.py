import asyncio
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

BOT_TOKEN = "8752520612:AAHbX50t7_kl_v2RxlCJiWpEPIt9qIOjQZ0"
MY_CHANNELS = ["@mr_profit_online", "@mr_profit_inside_look"]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("تحقق من الاشتراك ✅", callback_data='check_sub')]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "أهلاً بك! للبدء في ربح النقاط، يجب أن تنضم لقنواتنا أولاً.\nبعد الانضمام، اضغط على الزر بالأسفل.",
        reply_markup=reply_markup
    )

async def check_subscription(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    user_id = query.from_user.id
    not_joined = []
    for channel in MY_CHANNELS:
        try:
            member = await context.bot.get_chat_member(chat_id=channel, user_id=user_id)
            if member.status in ['left', 'kicked']:
                not_joined.append(channel)
        except:
            not_joined.append(channel)
    if not_joined:
        buttons = []
        for ch in not_joined:
            link = f"https://t.me/{ch[1:]}"
            buttons.append([InlineKeyboardButton(f"انضم لـ {ch}", url=link)])
        buttons.append([InlineKeyboardButton("تحقق مجدداً 🔄", callback_data='check_sub')])
        reply_markup = InlineKeyboardMarkup(buttons)
        await query.edit_message_text("⚠️ لم تنضم لجميع القنوات بعد.\nانضم للقنوات التالية ثم اضغط 'تحقق مجدداً':", reply_markup=reply_markup)
    else:
        keyboard = [
            [InlineKeyboardButton("💰 رصيدي", callback_data='balance')],
            [InlineKeyboardButton("🔗 رابط الإحالة", callback_data='ref_link')],
            [InlineKeyboardButton("📋 مهمة يومية", callback_data='daily_task')],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text("✅ تم التحقق من اشتراكك بنجاح!\n\nالقائمة الرئيسية لربح النقاط:", reply_markup=reply_markup)

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == 'balance':
        await query.edit_message_text("💰 رصيدك الحالي هو: 0 نقطة.")
    elif query.data == 'ref_link':
        await query.edit_message_text("🔗 رابط الإحالة الخاص بك هو: (لم يتم تفعيله بعد)")
    elif query.data == 'daily_task':
        await query.edit_message_text("📋 مهمتك اليومية: تفاعل مع آخر منشور في قناتنا!")

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(check_subscription, pattern='check_sub'))
    app.add_handler(CallbackQueryHandler(button_handler, pattern='^(balance|ref_link|daily_task)$'))
    print("البوت يعمل الآن...")
    app.run_polling()

if __name__ == '__main__':
    main()
