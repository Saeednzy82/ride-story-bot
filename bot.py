async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    access = ensure_token(uid)
    if not access:
        await update.message.reply_text("⛔ هنوز به Strava متصل نیستید.\nروی لینک زیر بزنید و اجازه بدهید:\n" + auth_link(uid))
        return
    act_id = extract_activity_id(update.message.text or "")
    if not act_id:
        await update.message.reply_text("لطفاً لینک فعالیت Strava را بفرستید.")
        return
    await update.message.reply_text("⏳ در حال دریافت اطلاعات از Strava ...")
    data = get_activity(act_id, access)
    if not data:
        await update.message.reply_text("❌ نتوانستم اطلاعات را بگیرم. احتمالاً فعالیت خصوصی است یا لینک اشتباه.")
        return
    await update.message.reply_text(summarize_activity(data), parse_mode="Markdown")

if name == "main":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
    print("✅ Bot is running… /start بزن سپس لینک فعالیت را ارسال کن.")
    app.run_polling()