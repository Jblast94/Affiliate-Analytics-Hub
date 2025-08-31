import os
import requests
from datetime import datetime, timedelta
from supabase import create_client, Client
from dotenv import load_dotenv
from apscheduler.schedulers.background import BackgroundScheduler

load_dotenv()

# Supabase setup
SUPABASE_URL = os.getenv('SUPABASE_URL')
SUPABASE_KEY = os.getenv('SUPABASE_KEY')
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

# Affiliate API placeholders - replace with actual endpoints and keys
AWE_EMPIRE_API = 'https://api.awempire.com/analytics'  # Hypothetical
ADULT_SHOPPING_API = 'https://api.adultshoppingnetwork.com/stats'  # Hypothetical
ADULT_FORCE_API = 'https://api.adultforce.com/reports'  # Hypothetical

AWE_API_KEY = os.getenv('AWE_API_KEY')
ASN_API_KEY = os.getenv('ASN_API_KEY')
AF_API_KEY = os.getenv('AF_API_KEY')


def fetch_awe_analytics(date):
    # Placeholder for AWE Empire API call
    response = requests.get(f'{AWE_EMPIRE_API}?date={date}&key={AWE_API_KEY}')
    if response.status_code == 200:
        return response.json()  # Assume returns list of dicts with clicks, conversions, revenue, etc.
    return []

def fetch_asn_analytics(date):
    # Placeholder for Adult Shopping Network API call
    response = requests.get(f'{ADULT_SHOPPING_API}?date={date}&key={ASN_API_KEY}')
    if response.status_code == 200:
        return response.json()
    return []

def fetch_af_analytics(date):
    # Placeholder for Adult Force API call
    response = requests.get(f'{ADULT_FORCE_API}?date={date}&key={AF_API_KEY}')
    if response.status_code == 200:
        return response.json()
    return []

def insert_analytics(data, network):
    for item in data:
        supabase.table('affiliate_analytics').insert({
            'date': item['date'],
            'affiliate_network': network,
            'link_id': item['link_id'],
            'niche': item.get('niche'),
            'white_label_site': item.get('white_label_site'),
            'clicks': item['clicks'],
            'conversions': item['conversions'],
            'revenue': item['revenue']
        }).execute()

def collect_data():
    yesterday = (datetime.now() - timedelta(1)).strftime('%Y-%m-%d')
    awe_data = fetch_awe_analytics(yesterday)
    asn_data = fetch_asn_analytics(yesterday)
    af_data = fetch_af_analytics(yesterday)
    insert_analytics(awe_data, 'AWE Empire')
    insert_analytics(asn_data, 'Adult Shopping Network')
    insert_analytics(af_data, 'Adult Force')

# Scheduler
scheduler = BackgroundScheduler()
scheduler.add_job(collect_data, 'cron', hour=2)  # Run daily at 2 AM
scheduler.start()

if __name__ == '__main__':
    collect_data()  # Initial run