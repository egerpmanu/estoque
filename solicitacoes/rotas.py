
from fastapi import APIRouter
from pydantic import BaseModel

from api.deps import UsuarioAtual
from solicitacoes import servico


router = APIRouter(
    prefix="/pedidos",
    tags=["Solicitações de compra"]
)


class ItemEntrada(BaseModel):
    codigo: str
    quantidade: int


class PedidoEntrada(BaseModel):
    itens: list[ItemEntrada]


class MotivoEntrada(BaseModel):
    motivo: str


@router.get("")
def listar(quem: UsuarioAtual):
    return servico.listar(quem)


@router.get("/{numero}")
def buscar(numero: str, quem: UsuarioAtual):
    return servico.buscar(numero)


@router.post("", status_code=201)
def criar(dados: PedidoEntrada, quem: UsuarioAtual):
    itens = [item.model_dump() for item in dados.itens]
    return servico.criar(quem, itens)


@router.patch("/{numero}/aprovar")
def aprovar(numero: str, quem: UsuarioAtual):
    return servico.aprovar(quem, numero)


@router.patch("/{numero}/reprovar")
def reprovar(numero: str, dados: MotivoEntrada, quem: UsuarioAtual):
    return servico.reprovar(quem, numero, dados.motivo)


@router.patch("/{numero}/avancar")
def avancar(numero: str, quem: UsuarioAtual):
    return servico.avancar(quem, numero)


@router.patch("/{numero}/cancelar")
def cancelar(numero: str, dados: MotivoEntrada, quem: UsuarioAtual):
    return servico.cancelar(quem, numero, dados.motivo)
