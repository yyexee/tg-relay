import os
import urllib.request
import urllib.error

TOKEN = os.environ.get("BOT_TOKEN", "")
BASE = "https://api.telegram.org"


def app(environ, start_response):
    if environ.get("REQUEST_METHOD") != "POST":
        start_response("405 Method Not Allowed", [("Content-Type", "text/plain")])
        return [b"method not allowed"]
    path = environ.get("PATH_INFO", "")
    if not TOKEN or not path.startswith("/bot" + TOKEN):
        start_response("404 Not Found", [("Content-Type", "text/plain")])
        return [b"not found"]
    try:
        n = int(environ.get("CONTENT_LENGTH") or 0)
        body = environ["wsgi.input"].read(n)
        url = BASE + path
        qs = environ.get("QUERY_STRING") or ""
        if qs:
            url += "?" + qs
        req = urllib.request.Request(
            url, data=body, method="POST",
            headers={"Content-Type": environ.get("CONTENT_TYPE", "application/octet-stream")})
        with urllib.request.urlopen(req, timeout=600) as r:
            data = r.read()
            status = r.status
        start_response("%d OK" % status,
                       [("Content-Type", "application/json"), ("Content-Length", str(len(data)))])
        return [data]
    except urllib.error.HTTPError as e:
        data = e.read()
        start_response("%d ERR" % e.code, [("Content-Length", str(len(data)))])
        return [data]
    except Exception as e:
        msg = ("relay error: %s" % e).encode()
        start_response("502 Bad Gateway", [("Content-Length", str(len(msg)))])
        return [msg]
