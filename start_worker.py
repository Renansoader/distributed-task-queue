import os
from dotenv import load_dotenv
from redis import Redis
from rq import Queue, SimpleWorker

load_dotenv()

conn = Redis.from_url(os.getenv("REDIS_URL"))
worker = SimpleWorker(["default"], connection=conn)
worker.work()