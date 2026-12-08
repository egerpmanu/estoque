
from typing import Annotated

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from usuarios import servico as login
from usuarios.usuario import Usuario


_bearer = HTTPBearer()


def usuario_atual(
    credencial: Annotated[
        HTTPAuthorizationCredentials,
        Depends(_bearer)
    ]
) -> Usuario:
    return login.quem_esta_logado(credencial.credentials)


UsuarioAtual = Annotated[Usuario, Depends(usuario_atual)]

Token = Annotated[
    HTTPAuthorizationCredentials,
    Depends(_bearer)
]
