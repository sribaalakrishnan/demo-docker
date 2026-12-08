import os
import socket
from flask import Flask

app = Flask(__name__)
memory_counter = 0


def count_visit():
    """Use Redis if REDIS_HOST is set, otherwise count in memory."""
    global memory_counter
    host = os.environ.get("REDIS_HOST")
    if host:
        try:
            import redis
            r = redis.Redis(host=host, port=6379, socket_connect_timeout=2)
            return r.incr("visits"), "Redis (host name: " + host + ")"
        except Exception:
            pass
    memory_counter += 1
    return memory_counter, "memory (resets when the container restarts)"


@app.route("/")
def home():
    n, store = count_visit()
    return (
        "<h1>Hello from Docker!</h1>"
        "<p>Container ID: " + socket.gethostname() + "</p>"
        "<p>Visits: " + str(n) + "</p>"
        "<p>Counter stored in: " + store + "</p>"
    )


@app.route("/health")
def health():
    return "ok"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
