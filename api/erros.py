
from fastapi import HTTPException


def proibido(mensagem="Você não tem permissão para esta operação."):
    return HTTPException(status_code=403, detail=mensagem)


def nao_encontrado(mensagem):
    return HTTPException(status_code=404, detail=mensagem)


def recusado(mensagem):
    return HTTPException(status_code=422, detail=mensagem)
