from pagamento.pagamento import Pagamento


class PagamentoCartao(Pagamento):
    def processar(self, valor):
        print(f"Processamento do pagamento de R${valor:.2f} via cartão")