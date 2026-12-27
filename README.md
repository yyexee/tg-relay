# tg-relay

A tiny WSGI relay for Telegram Bot API webhooks.

Point a webhook at this service and it forwards every `POST /bot<TOKEN>/<method>` call
straight to `https://api.telegram.org`, passing the query string through untouched.
Runs on any WSGI server (gunicorn is in requirements) — handy when the bot host cannot
expose a public HTTPS endpoint directly.

## How it works

- Accepts `POST` requests only (anything else returns 405)
- Expects the path to start with `/bot<BOT_TOKEN>` — requests without the right token get 404
- Streams the request body to Telegram and returns its response as-is

## Quick start

```bash
export BOT_TOKEN=<your-bot-token>
pip install -r requirements.txt
gunicorn app:app --bind 0.0.0.0:8080
```

Then set the webhook:

```bash
curl "https://api.telegram.org/bot$BOT_TOKEN/setWebhook?url=https://your-host/bot$BOT_TOKEN"
```

## License

MIT
