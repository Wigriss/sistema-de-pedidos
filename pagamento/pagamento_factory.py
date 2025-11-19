from pagamento.pagamento_cartao import PagamentoCartao
from pagamento.pagamento_pix import PagamentoPIX

class PagamentoFactory:
    @staticmethod
    def criar_pagamento(tipo):
        if tipo == "PIX":
            return PagamentoPIX()
        elif tipo == "Cartão":
            return PagamentoCartao()
        else:
            raise ValueError(f"Forma de pagamento '{tipo}' inválida")