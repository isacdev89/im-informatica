# Lojinha do Galinho da Serra — pronta para subir ao Git (NÃO publicada)

Versão completa criada em 18/12/2026 a pedido do Sr. Isac: “lojinha com tudo que tem direito, ícones coloridos em 3D, pronta e funcionando para subir para o git”.
**Nada foi publicado e a venda continua desativada** até nova aprovação dele.

## O que tem

- `index.html` — loja completa em um arquivo (sem dependências externas):
  - Topo fixo com logo, menu e carrinho com contador
  - Hero com logo opção 1 e ícones 3D flutuantes (lápis, livro-cachoeira, estrela)
  - Benefícios com ícones 3D: PDF no e-mail, Pix, idade certa, compra acompanhada
  - Catálogo dos 5 PDFs com capa real, preço, páginas e ícone 3D próprio de cada produto
  - Busca, filtros por categoria (professoras / família / histórias e HQ) e ordenação por preço/nome
  - Favoritos (coração) salvos no aparelho
  - Detalhes de cada produto em janela (o que vem dentro)
  - 3 combos: Professora R$ 29,90 • Família R$ 24,90 • Completo R$ 49,90
  - Carrinho lateral com quantidade, remover e total (salvo no aparelho)
  - Checkout no padrão do site I&M: **registra o e-mail antes de liberar o Pix** (QR + copia e cola + botão copiar)
  - Como funciona, sobre o Galinho, dúvidas frequentes e botão de WhatsApp (92) 99423-5355
  - IHC: botões grandes, foco visível, texto legível, cor sempre com texto/ícone, funciona no celular e no PC
- `assets/` — capas reais, logo, favicon, imagem de prévia do link (`og-lojinha.jpg`) e `assets/icones/` com 12 ícones 3D próprios (mochila, lápis, livro-cachoeira, quadrinhos, carrinho, Pix, download, coração, estrela, presente, busca, seguro). Folha original dos ícones em `fonte/`.
- `assets/pix/` — pasta reservada para os QR Codes Pix (ainda não gerados).
- `previa-pc.png` / `previa-celular.png` — prévias conferidas visualmente.
- `lojinha-galinho-pronta-git.zip` — pacote pronto para subir.

## Preços (sugeridos, aguardando aprovação final)

Kit R$ 14,90 • Plano R$ 19,90 • Caderno R$ 9,90 • Livro R$ 12,90 • HQ R$ 7,90 • Combos R$ 29,90 / R$ 24,90 / R$ 49,90.

## Como subir para o Git (quando o Sr. Isac aprovar)

Opção A — junto do site atual (GitHub Pages `isacdev89/im-informatica`):
1. Copiar esta pasta para o repositório como `galinho/` (ficaria `.../im-informatica/galinho/`).
2. Commit + push. Conferir o link público no celular antes de divulgar.

Opção B — repositório novo (ex.: `lojinha-galinho`):
1. Criar o repositório no GitHub, subir `index.html` + `assets/` na raiz.
2. Settings → Pages → Deploy from branch `main` / root.
3. Conferir o link público e a prévia do link (logo inteira) em conversa nova.

## Como ativar a venda (só após aprovação + conferência fiscal)

1. Conferir regras fiscais/lei vigentes (instrução permanente do Sr. Isac).
2. Gerar os 8 códigos Pix estáticos (valor fixo + identificador, mesmo padrão das apostilas) e os QR Codes em `assets/pix/`.
3. No `index.html`, no bloco `CONFIG` no início do script: colar os códigos em `pixCodigos` e mudar `vendaAtiva` para `true`.
4. Ligar a automação de entrega (casar pedido registrado por e-mail + pagamento aprovado no Mercado Pago → enviar PDF), igual à das apostilas/cursos.
5. Testar de ponta a ponta no link público antes de divulgar. Pedidos com vários itens diferentes: o checkout orienta fechar pelo WhatsApp até existir Pix de valor total.

## Testes feitos (18/12/2026)

- Celular (390px) e PC (1280px): telas conferidas visualmente, sem texto cortado.
- Automático no navegador: adicionar Kit + Combo Família → contador 2, total R$ 39,80; busca “férias” → 1 material; filtro Histórias → 2 materiais; detalhes do Livro abrem; e-mail inválido é barrado; com venda desativada o Pix não aparece e surge o aviso de loja em preparação.

## Sistema de gestão (criado em 18/12/2026 — “crie o sistema”)

- `sistema/admin.html` — painel do administrador (login com senha; a senha fica só na cópia privada `privado/`, fora do Git/zip, e no código só o hash SHA-256):
  - **Painel**: vendas do mês, pedidos, aguardando Pix, pagos para entregar, clientes, ticket médio, gráfico de 7 dias e ações rápidas.
  - **Produtos e preços**: editar/ativar/ocultar/excluir os 5 PDFs + 3 combos, novo produto, exportar catálogo JSON e copiar tabela de preços.
  - **Pedidos**: busca, filtro por situação, novo pedido manual, confirmar Pix, detalhes, cancelar e exportar CSV.
  - **Clientes**: cadastro, busca, histórico/total por cliente, WhatsApp e exportar CSV.
  - **Vendas e relatórios**: período (mês/30 dias/tudo), total, ticket médio, produtos que mais vendem, CSV e impressão — serve ao acompanhamento fiscal mensal.
  - **Entrega dos PDFs**: fila de pagos, e-mail de entrega pronto (anexar o PDF), copiar mensagem e marcar entregue.
  - **Pix e automação**: checklist de ativação, campos dos 8 códigos Pix, gerar o bloco `CONFIG` da lojinha e explicação da automação.
  - **Configurações e backup**: dados da loja, backup/restauração JSON, apagar exemplos e restaurar padrão.
  - Logo própria do Galinho em destaque, I&M só no rodapé/suporte, ícones 3D coloridos, IHC (botões grandes, foco visível, cor sempre com texto), celular e PC.
  - Dados salvos no aparelho (localStorage), com pedidos/clientes de **exemplo** marcados para conhecer o sistema — apagar em Configurações antes de vender de verdade.
  - Link “Área de gestão” no rodapé da lojinha leva ao sistema.
- `automacao/entregar_galinho.py` + `automacao/catalogo-galinho.json` — automação de entrega **preparada** no padrão das apostilas (pedido `PEDIDO-GALINHO` por e-mail + pagamento aprovado no Mercado Pago → PDF, sem duplicar). Roda em `--dry-run` para conferir; **não ativada**.
- Prévias: `sistema/previa-login-celular.png`, `sistema/previa-painel-pc.png`, `sistema/previa-pedidos-celular.png`.
- **Nada publicado e venda continua desativada.** Para trocar a senha: gere o SHA-256 da nova senha e substitua `SENHA_HASH` em `sistema/admin.html`; nunca suba `privado/` ao Git.

### Testes do sistema (18/12/2026)
- Login: hash da senha conferido; sessão restaurada sem erro de console nas 8 telas.
- Fluxo automático: 8 produtos carregados; pedido exemplo aguardando → pago → entregue; relatório somou R$ 52,70; gerador de CONFIG manteve `vendaAtiva:false`; preços exibidos.
- Celular (390px) e PC (1280px) conferidos visualmente, sem texto cortado.
- Automação: `python3 automacao/entregar_galinho.py --dry-run` OK (8 itens, nada enviado).
