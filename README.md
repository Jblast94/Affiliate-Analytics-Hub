# AffiliateAnalyticsHub Telegram Bot

This project automates the collection and display of affiliate analytics from AWE Empire, Adult Shopping Network, and Adult Force, stored in a Supabase PostgreSQL database. It includes a Telegram bot for querying daily reports.

## Setup

1. **Supabase Setup**
   - Create a Supabase project and run the SQL schema in `schema.sql` to create the necessary tables.
   - Note the Supabase URL and anon key.

2. **Environment Variables**
   - Create a `.env` file in the project root with the following:
     ```
     SUPABASE_URL=your_supabase_url
     SUPABASE_KEY=your_supabase_key
     TELEGRAM_TOKEN=your_telegram_bot_token
     PRIVATE_CHANNEL_ID=your_private_channel_id
     AWE_API_KEY=your_awe_api_key
     ASN_API_KEY=your_asn_api_key
     AF_API_KEY=your_af_api_key
     ```

3. **Install Dependencies**
   - Run `pip install -r requirements.txt`

4. **Run the Backend**
   - Execute `python backend.py` to start data collection (scheduled daily).

5. **Run the Telegram Bot**
   - Execute `python bot.py` to start the bot.
   - Use `/report` command in Telegram to get daily reports sent to the private channel.

## Notes
- Affiliate API endpoints in `backend.py` are placeholders. Replace with actual APIs after signing up with the networks.
- For trending keywords, extend `backend.py` with a source like Google Trends.
- Optimize for niches (MILF, Trans, AICompanion) and white-label sites (25% commission) by filtering data accordingly.