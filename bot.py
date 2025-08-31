import os
from datetime import datetime, timedelta
from supabase import create_client, Client
from telegram import Bot
from telegram.ext import Updater, CommandHandler
from dotenv import load_dotenv

load_dotenv()

# Supabase setup
SUPABASE_URL = os.getenv('SUPABASE_URL')
SUPABASE_KEY = os.getenv('SUPABASE_KEY')
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

# Telegram setup
TELEGRAM_TOKEN = os.getenv('TELEGRAM_TOKEN')
PRIVATE_CHANNEL_ID = os.getenv('PRIVATE_CHANNEL_ID')

bot = Bot(token=TELEGRAM_TOKEN)

def get_daily_report(date):
    response = supabase.table('affiliate_analytics').select('*').eq('date', date).execute()
    data = response.data
    if not data:
        return 'No data for this date.'
    report = f'Daily Report for {date}:\n'
    for item in data:
        report += (f'Network: {item["affiliate_network"]}\n'
                   f'Link ID: {item["link_id"]}\n'
                   f'Niche: {item.get("niche", "N/A")}\n'
                   f'White Label: {item.get("white_label_site", "N/A")}\n'
                   f'Clicks: {item["clicks"]}\n'
                   f'Conversions: {item["conversions"]}\n'
                   f'Revenue: ${item["revenue"]}\n\n')
    return report

def report(update, context):
    yesterday = (datetime.now() - timedelta(1)).strftime('%Y-%m-%d')
    report_text = get_daily_report(yesterday)
    bot.send_message(chat_id=PRIVATE_CHANNEL_ID, text=report_text)
    update.message.reply_text('Report sent to private channel.')

if __name__ == '__main__':
    updater = Updater(TELEGRAM_TOKEN, use_context=True)
    dp = updater.dispatcher
    dp.add_handler(CommandHandler('report', report))
    updater.start_polling()
    updater.idle()