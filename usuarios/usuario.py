
# usuario.py - classe Usuario

import hashlib
import secrets

from usuarios.papeis import PERMISSOES


class Usuario:
    # Construtor
    def __init__(self, matricula, nome, senha, papeis, supervisor=None):
        self.matricula = matricula
        self.nome = nome
        self.papeis = papeis
        self.supervisor = supervisor
        self.situacao = "ativo"

        self._sal = secrets.token_hex(8)
        self._senha_hash = self._resumir(senha)

    # Transforma a senha em um resumo
    def _resumir(self, senha):
        texto = (self._sal + senha).encode("utf-8")
        return hashlib.sha256(texto).hexdigest()

    # Confere a senha digitada
    def conferir_senha(self, senha):
        return self._resumir(senha) == self._senha_hash

    # Verifica se possui determinado papel
    def tem_papel(self, papel):
        return papel in self.papeis

    # Verifica se possui determinada permissão
    def pode(self, permissao):
        if self.situacao != "ativo":
            return False

        for papel in self.papeis:
            if permissao in PERMISSOES.get(papel, []):
                return True

        return False

    # Junta todas as permissões sem repetir
    def permissoes(self):
        resultado = []

        for papel in self.papeis:
            for permissao in PERMISSOES.get(papel, []):
                if permissao not in resultado:
                    resultado.append(permissao)

        return resultado

    # Troca a senha se a senha atual estiver correta
    def trocar_senha(self, senha_atual, nova_senha):
        if not self.conferir_senha(senha_atual):
            return False

        self._sal = secrets.token_hex(8)
        self._senha_hash = self._resumir(nova_senha)

        return True

    # Retorna os dados do usuário sem mostrar a senha
    def para_dicionario(self):
        return {
            "matricula": self.matricula,
            "nome": self.nome,
            "papeis": self.papeis,
            "permissoes": self.permissoes(),
            "supervisor": self.supervisor,
            "situacao": self.situacao
        }

