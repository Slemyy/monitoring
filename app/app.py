from flask import Flask
from prometheus_client import Counter, Gauge, generate_latest
import random

app = Flask(__name__)

REQUEST_COUNTER = Counter('app_requests_total', 'Total webapp requests')
ACTIVE_USERS = Gauge('app_active_users', 'Number of active users')

@app.route('/')
def hello():
    REQUEST_COUNTER.inc()
    ACTIVE_USERS.set(random.randint(10, 100))
    return "Hello, World! Мониторинг работает."

@app.route('/metrics')
def metrics():
    return generate_latest(), 200, {'Content-Type': 'text/plain; charset=utf-8'}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)