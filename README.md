# tg-relay

A tiny WSGI relay for Telegram Bot API webhooks.

Point a webhook at this service and it forwards every `POST /bot<TOKEN>/<method>` call
straight to `https://api.telegram.org`, passing the query string through untouched.
Runs on any WSGI server (gunicorn is in requirements) — handy when the bot host cannot
expose a public HTTPS endpoint directly.

## How it works


Bridging automated alerts and chat streams across Telegram channels becomes straightforward with tg-relay, a lightweight forwarding daemon built for rapid shell-based deployment. Operators bind bot tokens and destination identifiers through simple environment variables, route incoming webhook payloads or cross-group messages according to flexible mapping rules, and maintain steady background delivery through built-in retry handling across unstable network links.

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