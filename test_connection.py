import os
from dotenv import load_dotenv
import redis

load_dotenv()

r=redis.from_url(os.getenv("REDIS_URL"))
r.set("teste", "funcionou")
print(r.get("teste"))