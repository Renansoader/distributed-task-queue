import time

def processar_tarefa(nome):
    print(f"Processando: {nome}")
    time.sleep(5)
    print(f"Finalizado: {nome}")
    return f"{nome} concluído"

def tarefa_com_erro():
    raise Exception("Falha proposital para teste")
