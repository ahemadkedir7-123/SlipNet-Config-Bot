# SlipNet Config Bot

A public Telegram bot that checks membership in `@freeinternat10`, collects config details and returns a standalone HTML file.

## Render environment variables
- `BOT_TOKEN`: Telegram bot token. Never commit this value to GitHub.
- `WEBHOOK_URL`: Render service URL, e.g. `https://your-service.onrender.com`
- `WEBHOOK_SECRET`: a long random secret string
- `CHANNEL_USERNAME`: `@freeinternat10`
- `CHANNEL_URL`: `https://t.me/freeinternat10/2764`

## Deploy
Build command: `pip install -r requirements.txt`
Start command: `gunicorn main:app --bind 0.0.0.0:$PORT`

Add the bot as an administrator of `@freeinternat10` so Telegram allows membership checks. This version stores unfinished conversations in memory, so an instance restart or sleep can reset an unfinished form. It does not save configs permanently.
