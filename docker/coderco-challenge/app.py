from flask import Flask
import redis
import os
#initialise flask
app = Flask(__name__)

# connect to redis
redis_host = os.getenv('REDIS_HOST', 'redis')
redis_port = int(os.getenv('REDIS_PORT', 6379))
r = redis.Redis(host = redis_host, port= redis_port)


#route simple
@app.route('/')
def welcome():
    return "Welcome to this FlaskRedis app"

@app.route('/count')
def count():
    count = r.incr('count')
    return f"This is the number of visits: {count}"

# start the app
if __name__ == '__main__':
    app.run(host='0.0.0.0', port='5001')





        



