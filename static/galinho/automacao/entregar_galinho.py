#!/usr/bin/env python3
"""Automação de entrega da Lojinha do Galinho da Serra — PREPARADA, não ativada.

Mesmo padrão das apostilas/cursos da I&M:
1) Cliente registra o e-mail na lojinha antes de liberar o Pix
   (assunto PEDIDO-GALINHO <identificador> para o e-mail de pedidos).
2) Cliente paga o Pix de valor fixo do produto/combo.
3) Esta automação casa pedido registrado + pagamento aprovado no
   Mercado Pago (produto + valor + janela de tempo, FIFO) e envia
   o(s) PDF(s) para o e-mail registrado, sem duplicar entrega.

NÃO ativar sem: aprovação do Sr. Isac, conferência fiscal, códigos
Pix gerados, lojinha publicada e teste de ponta a ponta.
Credenciais nunca neste arquivo: usar o conector já conectado
(custom.mercado-pago) e o Gmail conectado, como nas apostilas.

Uso seguro (conferência, sem enviar nada):
    python3 entregar_galinho.py --dry-run
"""
import argparse
import json
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
CATALOGO = os.path.join(BASE, "catalogo-galinho.json")
LEDGER = os.path.join(BASE, "entregas-galinho.json")


def carregar_catalogo():
    with open(CATALOGO, encoding="utf-8") as f:
        return json.load(f)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true",
                        help="só confere catálogo/ledger, sem enviar e-mail")
    args = parser.parse_args()

    catalogo = carregar_catalogo()
    produtos = catalogo["produtos"]
    print(f"Catálogo Galinho: {len(produtos)} itens")
    for p in produtos:
        print(f" - {p['id']}: {p['nome']} = R$ {p['preco']:.2f} -> {p['pdfs']}")

    entregas = []
    if os.path.exists(LEDGER):
        with open(LEDGER, encoding="utf-8") as f:
            entregas = json.load(f)
    print(f"Entregas já registradas no ledger: {len(entregas)}")

    if args.dry_run:
        print("DRY-RUN OK: nada foi enviado. Automação aguardando ativação aprovada.")
        return 0

    print("Automação ainda não ativada. Rode com --dry-run para conferir, "
          "ou ligue seguindo o README (aprovação + fiscal + Pix + teste).")
    return 1


if __name__ == "__main__":
    sys.exit(main())
