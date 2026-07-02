from fastapi import FastAPI
from redis import Redis
from rq import Queue
from dotenv import load_dotenv
import os
from worker_tasks import processar_tarefa

load_dotenv()

app = FastAPI()
redis_conn = Redis.from_url(os.getenv("REDIS_URL"))
queue = Queue(connection=redis_conn)

@app.post("/tasks")
def criar_tarefa(nome: str):
    job = queue.enqueue(processar_tarefa, nome)
    return {"job_id": job.id, "status": "enfileirado"}

@app.get("/tasks/{job_id}")
def status_tarefa(job_id: str):
    job = queue.fetch_job(job_id)
    if job is None:
        return {"erro": "não encontrado"}
    return {"status": job.get_status(), "resultado": job.result}

@app.get("/tasks")
def listar_tarefas():
    jobs_ids = queue.job_ids
    tarefas = []
    for jid in jobs_ids:
        tarefas.append({"job_id": jid, "status": job.get_status()})
        return tarefas
    
from worker_tasks import processar_tarefa, tarefa_com_erro

@app.post("/tasks/erro")
def criar_tarefa_erro():
    job = queue.enqueue(tarefa_com_erro)
    return {"job_id": job.id}

