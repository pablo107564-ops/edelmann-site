# © 2026 Edelmann Tecnologia — edelmann.com.br
# Todos os direitos reservados. Proibido copiar, modificar, distribuir ou fazer engenharia reversa
# deste código sem autorização por escrito da Edelmann Tecnologia.
# Página /pdv-itaituba-santarem/ (Balcão PDV para lojas da região). Uma página só para as duas cidades: cópias por cidade são spam para o Google.
# Preço, prazos e limites têm de bater com /balcao/. Usa sobre/index.html como casca. Rodar depois do consultoria.py. Idempotente.
import os, re, html
from comum import SITE, URL, ARROW, wa_url, trilha, faq_ld, casca, sitemap_add
os.chdir(SITE)
CAMINHO = '/pdv-itaituba-santarem/'
TITULO = 'Sistema PDV para lojas em Itaituba e Santarém'
DESC = 'Balcão PDV: sistema de caixa para lojas de Itaituba e Santarém. Vende sem internet por até 30 dias, com atendimento presencial combinado. R$ 250 por mês.'
WA_PDV = wa_url('Olá! Tenho uma loja na região e quero conhecer o Balcão PDV. Minha cidade e o meu tipo de loja são: ')

FAQ = [
  ('Vocês vão até a loja?',
   'Sim, de Itaituba a Santarém, com visita combinada antes. Também atendemos por WhatsApp, e-mail ou videochamada.'),
  ('Quanto custa o PDV por mês?',
   'R$ 250 por mês, por loja, com até 3 computadores e até 1.000 cupons fiscais (NFC-e) por mês. Cada computador extra custa R$ 42,50 por mês, e a emissão acima de 1.000 cupons é cobrada à parte. Não há fidelidade.'),
  ('Se a internet cair, a loja continua vendendo?',
   'Sim. O Balcão guarda tudo no computador da loja e continua vendendo sem internet por até 30 dias. A nota fiscal fica pendente até a conexão voltar e tem prazo próprio, bem menor que 30 dias: confirme com o seu contador.'),
  ('Emite nota fiscal (NFC-e)?',
   'Sim, depois da ativação. A loja precisa de certificado digital, e a configuração fiscal é confirmada com o seu contador. A NF-e, usada na venda para outras empresas, ainda não foi liberada para as lojas.'),
  ('Preciso trocar o computador da loja?',
   'Nem sempre. O Balcão funciona no Windows 10 e 11, no Linux e no Mac. O teste de 15 dias serve para ver como ele roda no seu computador, com a sua impressora e o seu leitor.'),
]

veja = [('/balcao/', 'Balcão PDV: telas, funções e comparação com outros sistemas'),
        ('/artigos/pdv-sem-internet-ou-pdv-online/', 'PDV sem internet ou PDV online: qual escolher para a sua loja?'),
        ('/artigos/sistema-de-gestao-o-que-perguntar-antes-de-contratar/', 'Sistema de gestão: o que perguntar antes de contratar'),
        ('/setores/comercio/', 'Consultoria em TI para o comércio')]

s = casca(URL + CAMINHO, f'{TITULO} | Edelmann', TITULO, DESC, [
    {"@context": "https://schema.org", "@type": "Service", "name": TITULO, "serviceType": "Sistema de frente de caixa (PDV)",
     "description": DESC, "url": URL + CAMINHO,
     "areaServed": [{"@type": "City", "name": "Itaituba"}, {"@type": "City", "name": "Santarém"}],
     "provider": {"@type": "ProfessionalService", "@id": URL + "/#empresa", "name": "Edelmann Tecnologia", "url": URL + "/"}},
    trilha(('Início', '/'), ('Balcão PDV', '/balcao/'), ('Itaituba e Santarém', CAMINHO)), faq_ld(FAQ)])

faq_html = ''.join(f'<h3>{html.escape(q, quote=False)}</h3><p>{html.escape(a, quote=False)}</p>' for q, a in FAQ)
veja_html = ''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in veja)
BTN_WA = f'<a class="btn btn-primary" href="{WA_PDV}" target="_blank" rel="noopener">Falar sobre a minha loja<span class="sr"> (abre o WhatsApp em nova aba)</span>{ARROW}</a>'
BTN_BALCAO = '<a class="btn btn-ghost" href="/balcao/">Ver o Balcão por dentro</a>'
main = f'''<main id="conteudo" tabindex="-1">
  <section class="section topo motivo" aria-labelledby="titulo">
    <div class="wrap">
      <nav class="crumbs" aria-label="Trilha"><a href="/">Início</a> › <a href="/balcao/">Balcão PDV</a> › <span aria-current="page">Itaituba e Santarém</span></nav>
      <p class="eyebrow">Balcão PDV na região</p>
      <h1 id="titulo" style="font-size:var(--h2);line-height:1.08;max-width:52rem">{TITULO}</h1>
      <p class="sub" style="margin-top:1.25rem;max-width:44rem">O Balcão é o sistema de caixa da Edelmann Tecnologia, empresa de Itaituba. Ele vende, controla o estoque e continua funcionando sem internet por até 30 dias. Custa R$ 250 por mês, para até 3 computadores, e você testa 15 dias grátis.</p>
      <div class="ctas" style="margin-top:1.75rem">
        {BTN_WA}
        {BTN_BALCAO}
      </div>
    </div>
  </section>
  <section class="section">
    <div class="wrap">
      <div class="prose">
        <h2>Atendimento perto da loja</h2>
        <p>Você pode baixar e instalar o Balcão sem ajuda. Se preferir começar com a gente do lado, vamos até a loja, de Itaituba a Santarém. O dia e as condições da visita são combinados antes.</p>
        <p><img src="/balcao/img/venda-claro.webp" width="1600" height="1025" loading="lazy" style="width:100%;height:auto;border-radius:var(--r);border:1px solid var(--card-line)" alt="Tela de venda do Balcão: lista de produtos com preço e estoque, à esquerda, e o carrinho com o total, à direita"></p>
        <h2>O que muda no caixa</h2>
        <ul class="cartoes">
          <li><strong>A internet caiu, a venda continua.</strong> As vendas e o estoque ficam no computador da loja. A nota fiscal espera a conexão voltar e tem prazo próprio, que o contador confirma.</li>
          <li><strong>O fiado sai do caderno.</strong> Limite por cliente, crediário com carnê impresso e cobrança pelo WhatsApp.</li>
          <li><strong>O estoque acompanha a venda.</strong> Cada venda dá baixa. A mercadoria entra pelo XML da nota do fornecedor.</li>
          <li><strong>O caixa fecha com conferência.</strong> Você conta a gaveta e vê a diferença na hora, com o relatório do dia.</li>
        </ul>
        <h2>Para que tipo de loja</h2>
        <p>Mercado e mercearia, padaria, conveniência e adega, bar e restaurante, roupas e calçados, material de construção e oficina mecânica. Na instalação, você escolhe o ramo, e as funções dele já vêm ligadas.</p>
        <h2>Quanto custa</h2>
        <p>R$ 250 por mês, por loja, com todas as funções, até 3 computadores e até 1.000 cupons fiscais (NFC-e) por mês. Computador extra: R$ 42,50 por mês. Sem fidelidade.</p>
        <div class="note-box">Há sistemas mais baratos e até gratuitos. Se a sua loja vende pouco e a internet é estável, um deles pode bastar. O Balcão faz mais sentido para quem não pode parar o caixa quando a conexão cai e quer atendimento na região.</div>
        <h2>Antes de escolher, teste na sua loja</h2>
        <ol>
          <li>Cadastre alguns produtos seus e faça uma venda de cada tipo: dinheiro, Pix, cartão e fiado.</li>
          <li>Desligue a internet e venda de novo.</li>
          <li>Imprima um cupom na sua impressora.</li>
          <li>Feche o caixa e confira se o valor bate com a gaveta.</li>
          <li>Pergunte ao contador o que falta para emitir a NFC-e.</li>
        </ol>
        <p>Vale para o Balcão e para qualquer outro sistema que você esteja avaliando.</p>
        <h2>Perguntas frequentes</h2>
        {faq_html}
        <h2>Veja também</h2>
        <ul class="links">{veja_html}</ul>
      </div>
    </div>
  </section>
  <section class="section band cta-band" aria-labelledby="cta-titulo">
    <div class="wrap">
      <h2 id="cta-titulo">Quer ver o Balcão na sua loja?</h2>
      <p>Conte pelo WhatsApp a sua cidade, o tipo de loja e quantos caixas você tem.</p>
      <div class="ctas">
        {BTN_WA}
        {BTN_BALCAO}
      </div>
    </div>
  </section>
</main>'''
s = re.sub(r'<main id="conteudo" tabindex="-1">.*?</main>', lambda m: main, s, count=1, flags=re.S)
os.makedirs(CAMINHO.strip('/'), exist_ok=True)
open(CAMINHO.strip('/') + '/index.html', 'w', encoding='utf-8', newline='\n').write(s)
sitemap_add(URL + CAMINHO, '2026-12-23')
print('ok', CAMINHO)
