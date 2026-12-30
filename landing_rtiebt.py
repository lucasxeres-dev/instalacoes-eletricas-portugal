"""Página de venda do guia "Instalações Elétricas em Portugal" (para onde vão os anúncios pagos).

Criada a 25/12/2026, depois do estudo da concorrência (divulgacao/concorrencia/2026-12-25-*.md no projeto do e-book):
- o anúncio mais repetido do concorrente principal é "É a norma de cá ou a do Brasil?": é a história verdadeira do Lucas;
- todos os concorrentes levam o anúncio para uma página de venda em português com o pagamento na própria página.
Aqui o pagamento abre por cima da página (overlay da Gumroad), por isso a Gumroad continua a tratar do IVA e dos recibos.
Regras: preço verdadeiro com IVA, sem contadores nem avaliações inventadas, sem dizer que o Lucas é credenciado.
O Pixel da Meta só carrega depois de a pessoa aceitar (RGPD); sem aceitar, só conta o GoatCounter (sem cookies).
"""

SLUG = "guia-rtiebt"
PIXEL = "2159109292146064"
LOJA = "https://xereslucas.gumroad.com/l/instalacoes-eletricas-portugal"
# Stripe (MB WAY, 1 € mais barato que a Gumroad): link a 8,90 € até 31/12 e a 13,90 € depois. A entrega do PDF é feita pela Gumroad depois do pagamento.
# Desde 30/12/2026 são links SÓ MB WAY: abrem logo em euros. Os antigos (cartão + MB WAY) mostravam reais e escondiam o MB WAY a quem tem o telemóvel em português do Brasil.
MBWAY = ("https://buy.stripe.com/7sY4gBbaV2HU6Mp8cPgYU0a", "https://buy.stripe.com/3cI00l92N4Q29YBakXgYU0b")
MBWAY_PACOTE = "https://buy.stripe.com/6oU9AV4Mxdmy5IleBdgYU09"


def preco_mbway(links, lancamento, origem):
    """Link e preço do MB WAY em vigor; a origem fica escrita na venda da Stripe (client_reference_id)."""
    url, pm = (links[0], "8,90 €") if lancamento else (links[1], "13,90 €")
    return f"{url}?client_reference_id=site-{origem}", pm


def botao_mbway(links, lancamento, p, origem):
    url, pm = preco_mbway(links, lancamento, origem)
    return (f'<a class="mbway" href="{url}">Pagar com <b>MB WAY</b> · {pm} <s>{p}</s><span class="desc">−1 €</span>'
            f'<small>1 € mais barato · confirmas na app MB WAY e o PDF chega ao teu email</small></a>')
PACOTE = "https://xereslucas.gumroad.com/l/os-2-guias"

# Contagem até à subida REAL do preço (31/12/2026, 23:59 em Lisboa). Depois disso desaparece sozinha.
PRAZO = """<div id="prazo" hidden style="margin:14px 0;padding:13px 16px;border-radius:14px;background:#fff4d6;border:2px solid #f2a900;color:#0d3b66;font-size:16px;line-height:1.45">⏳ <b>O preço sobe daqui a <span id="prazo-t"></span>.</b><br>A partir de 1 de janeiro passa de 9,90 € para 14,90 €. Compras hoje e tens na mesma 30 dias para pedir o dinheiro de volta.</div>
<script>(function(){var f=Date.parse("2026-12-31T23:59:59Z"),e=document.getElementById("prazo"),t=document.getElementById("prazo-t");
function p(n,a,b){return n+" "+(n===1?a:b)}
function v(){var r=f-Date.now();if(r<=0){e.hidden=true;return}var d=Math.floor(r/864e5),h=Math.floor(r%864e5/36e5),m=Math.floor(r%36e5/6e4);
t.textContent=d?p(d,"dia","dias")+" e "+p(h,"hora","horas"):p(h,"hora","horas")+" e "+p(m,"minuto","minutos");e.hidden=false}
v();setInterval(v,3e4)})()</script>"""

AMOSTRA = "https://xereslucas.gumroad.com/l/amostra-gratis"
CHECKLIST = "https://xereslucas.gumroad.com/l/checklist-inspecao"
EXTRAS = [  # produtos pequenos que já existem na loja (preço com IVA)
    ("https://xereslucas.gumroad.com/l/calculadora-eletricista", "Calculadora do Eletricista (Excel)", "Secções, quedas de tensão e potências: mete os valores e lê o resultado.", "9,90 €"),
    ("https://xereslucas.gumroad.com/l/carregador-carro-eletrico", "Carregador de Carro Elétrico em Casa (PDF, 18 p.)", "Moradia e condomínio: o que pede a secção 722 e o DL 93/2025, passo a passo.", "6,90 €"),
    ("https://xereslucas.gumroad.com/l/kit-modelos-eletricista", "Kit de Modelos do Eletricista (Excel)", "Orçamento, ficha de ensaios e lista de material prontos a preencher.", "7,90 €"),
]
PAGINAS = [
    ("dentro-sumario.jpg", "19 capítulos, do DL 96/2017 aos exercícios"),
    ("dentro-esquema-tt.jpg", "O esquema TT desenhado: a terra é tua"),
    ("dentro-seccoes.jpg", "Secções mínimas e quedas de tensão (RTIEBT 524 e 525)"),
    ("dentro-casa-de-banho.jpg", "Casa de banho em corte: as cotas dos volumes (701.32)"),
    ("dentro-carregador.jpg", "Carregador de carro elétrico (secção 722 e DL 93/2025)"),
    ("dentro-tabelas.jpg", "Tabelas de consulta rápida para a obra"),
    ("dentro-glossario.jpg", "Glossário Portugal ↔ Brasil"),
    ("dentro-exercicios.jpg", "20 exercícios com gabarito e a referência"),
]
CAPITULOS = ["Como usar este guia", "O mapa do sistema normativo", "Quem é quem (DGEG, E-Redes, EIIEL…)",
             "Instalações particulares: o DL 96/2017", "Quem pode fazer o quê: a Lei 14/2015", "RTIEBT: os fundamentos",
             "Instalações em habitações", "Locais especiais (casa de banho, piscina, estaleiro…)", "Público, verificação e ensaios",
             "Carregamento de veículos elétricos", "Autoconsumo e armazenamento", "Incêndio e telecomunicações (SCIE e ITED)",
             "O direito europeu que Portugal aplica", "As normas técnicas de referência", "Segurança no trabalho elétrico",
             "Tabelas de consulta rápida", "Glossário PT-PT ↔ PT-BR", "Exercícios de revisão (20, com gabarito)",
             "Fontes oficiais e como manter-se atualizado"]

CSS_EXTRA = """
.topo{background:#071f38;color:#d6e6f6;font-size:13.5px;text-align:center;padding:7px 12px}
.kicker{display:inline-block;background:#fff4d6;color:#7a5200;font-weight:800;font-size:13px;letter-spacing:.04em;text-transform:uppercase;padding:4px 10px;border-radius:999px;margin-top:6px}
.hero h1{font-size:34px;margin:.35em 0 .25em}
.hero .lead b{color:#0d3b66}
.hero-flex{display:flex;gap:22px;align-items:flex-start}
.hero-flex img{width:170px;border-radius:10px;box-shadow:0 8px 24px rgba(13,59,102,.25);flex:none}
.comprar{display:block;text-align:center;background:#f2a900;color:#071f38;font-weight:900;font-size:19px;padding:16px 18px;border-radius:14px;text-decoration:none;margin:14px 0 6px;box-shadow:0 4px 0 #b97f00}
.comprar small{display:block;font-weight:600;font-size:13.5px}
.gratis{display:block;text-align:center;color:#0d3b66;font-weight:800;padding:10px;border:2px solid #9fb8d3;border-radius:12px;text-decoration:none;background:#fff}
.mini{font-size:13.5px;color:#5a6676;text-align:center;margin:6px 0 0}
.dores{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.dores div{background:#fff;border-radius:12px;padding:14px 16px;box-shadow:0 1px 3px rgba(13,59,102,.12)}
.dores b{display:block;color:#0d3b66;margin-bottom:4px}
.galeria{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;padding:6px 2px 14px}
.galeria figure{margin:0;flex:0 0 62%;max-width:300px;scroll-snap-align:start;background:#fff;border-radius:10px;padding:8px;box-shadow:0 1px 4px rgba(13,59,102,.18)}
.galeria img{width:100%;border-radius:6px;display:block}
.galeria figcaption{font-size:13.5px;color:#3a4657;padding:6px 2px 0}
.caps{columns:2;gap:24px;padding-left:20px}
.caps li{break-inside:avoid;margin:2px 0}
.extras a{display:flex;justify-content:space-between;gap:12px;background:#fff;border-radius:12px;padding:12px 14px;margin:10px 0;text-decoration:none;color:#1b2330;box-shadow:0 1px 3px rgba(13,59,102,.12)}
.extras b{color:#0d3b66}
.extras span.p{font-weight:900;color:#0d3b66;white-space:nowrap}
.autor{background:#0d3b66;color:#e8f0f8;border-radius:14px;padding:18px 20px}
.autor h2{color:#fff;margin-top:0}
.garantia{display:flex;gap:14px;align-items:center;background:#eaf6ee;border:2px solid #2e8b57;border-radius:14px;padding:14px 16px}
.garantia .s{font-size:38px}
details{background:#fff;border-radius:10px;padding:12px 14px;margin:10px 0;box-shadow:0 1px 3px rgba(13,59,102,.12)}
summary{font-weight:800;color:#0d3b66;cursor:pointer}
.fixo{position:fixed;left:0;right:0;bottom:0;background:#0d3b66;padding:10px 14px;display:none;z-index:20;box-shadow:0 -4px 14px rgba(0,0,0,.2)}
.fixo a{flex:1;max-width:260px;text-align:center;background:#f2a900;color:#071f38;font-weight:900;padding:12px;border-radius:12px;text-decoration:none}
#consent{position:fixed;left:10px;right:10px;bottom:74px;max-width:560px;margin:0 auto;background:#fff;color:#1b2330;border-radius:12px;padding:10px 12px;box-shadow:0 6px 24px rgba(0,0,0,.25);z-index:30;font-size:13px;line-height:1.4;display:none}
#consent button{font:inherit;font-weight:800;border:0;border-radius:8px;padding:6px 12px;margin:6px 6px 0 0;cursor:pointer}
#consent .sim{background:#0d3b66;color:#fff}#consent .nao{background:#e6eef7;color:#0d3b66}

/* o gumroad.js injeta estilos em .gumroad-button: forçar os nossos */
a.gumroad-button{font-family:inherit!important;text-shadow:none!important;background-image:none!important;line-height:1.35!important;height:auto!important}
.gumroad-button-logo,.gumroad-button .logo-full,.gumroad-button [class*="logo"]{display:none!important}
a.comprar.gumroad-button{display:block!important;text-align:center!important;background:#f2a900!important;color:#071f38!important;font-weight:900!important;font-size:19px!important;padding:16px 18px!important;border-radius:14px!important;box-shadow:0 4px 0 #b97f00!important;border:0!important;width:auto!important;margin:14px 0 6px!important}
header a.btn.gumroad-button{background:#f2a900!important;color:#071f38!important;padding:8px 14px!important;border-radius:10px!important;font-size:14px!important;font-weight:800!important;box-shadow:none!important;border:0!important}
.extras a.gumroad-button{display:flex!important;background:#fff!important;color:#1b2330!important;font-weight:400!important;font-size:17px!important;padding:12px 14px!important;border-radius:12px!important;border:0!important;box-shadow:0 1px 3px rgba(13,59,102,.12)!important;text-align:left!important}
a.mbway{display:block;text-align:center;background:#fff;color:#1b2330;border:2px solid #d60510;border-radius:14px;padding:12px 16px;margin:4px 0 8px;font-size:17px;text-decoration:none}
a.mbway b{color:#d60510}a.mbway s{color:#8a929c;font-size:14px;margin-left:4px}a.mbway .desc{display:inline-block;background:#d60510;color:#fff;font-weight:800;font-size:13px;border-radius:6px;padding:1px 6px;margin-left:6px;vertical-align:2px}a.mbway small{display:block;font-size:13px;color:#5a6472;font-weight:400;margin-top:2px}a.mbway small b{color:inherit}
.fixo a.mb{background:#fff;color:#d60510;border:2px solid #d60510;padding:10px;font-size:17px}.fixo a.gumroad-button{display:block!important;margin:0!important;background:#f2a900!important;color:#071f38!important;font-weight:900!important;font-size:17px!important;padding:12px!important;border-radius:12px!important;border:0!important;box-shadow:none!important}
@media(max-width:560px){.hero h1{font-size:27px}.hero-flex{gap:14px}.hero-flex img{width:104px}.hero .lead{font-size:16.5px}.hero .oferta{font-size:14px}.dores{grid-template-columns:1fr}.caps{columns:1}.fixo{display:flex;gap:10px;justify-content:center}main{padding-bottom:90px}}
"""


def html(BASE, CSS, CONTADOR, GRUPO, preco, lancamento):
    url = f"{BASE}{SLUG}.html"
    p = preco()
    oferta = ("Preço de lançamento até 31/12: <b>9,90 € com IVA</b> (depois 14,90 €)." if lancamento()
              else "<b>14,90 € com IVA</b>, pagamento único.")
    galeria = "".join(f'<figure><img loading="lazy" src="img/{f}" alt="{c}"><figcaption>{c}</figcaption></figure>' for f, c in PAGINAS)
    caps = "".join(f"<li>{c}</li>" for c in CAPITULOS)
    extras = "".join(f'<a class="gumroad-button" data-gumroad-overlay-checkout="true" href="{u}"><span><b>{t}</b><br>{d}</span><span class="p">{pr}</span></a>' for u, t, d, pr in EXTRAS)
    botao = (f'<a class="comprar gumroad-button" data-gumroad-overlay-checkout="true" href="{LOJA}?wanted=true">'
             f'Quero o guia · {p}<small>PDF de 60 páginas · chega ao teu email logo a seguir</small></a>'
             + botao_mbway(MBWAY, lancamento(), p, SLUG))
    mb_url, mb_p = preco_mbway(MBWAY, lancamento(), SLUG + "-barra")
    titulo = "É a norma de cá ou a do Brasil? Guia das instalações elétricas em Portugal"
    desc = ("Guia de 60 páginas para eletricistas que vieram do Brasil: RTIEBT, DL 96/2017, Lei 14/2015, casa de banho, "
            "carregadores e autoconsumo, com a secção oficial de cada regra e glossário Portugal ↔ Brasil.")
    return f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titulo}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{url}"><meta property="og:type" content="product"><meta property="og:title" content="{titulo}">
<meta property="og:description" content="{desc}"><meta property="og:image" content="{BASE}img/capa.jpg"><meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Book","name":"Instalações Elétricas em Portugal","author":{{"@type":"Person","name":"Lucas Xeres"}},"inLanguage":"pt-BR","numberOfPages":60,"bookFormat":"https://schema.org/EBook","image":"{BASE}img/capa.jpg","offers":{{"@type":"Offer","price":"{p.split()[0].replace(',', '.')}","priceCurrency":"EUR","availability":"https://schema.org/InStock","url":"{url}"}}}}</script>
<style>{CSS}{CSS_EXTRA}</style>
<script src="https://gumroad.com/js/gumroad.js" async></script></head><body>
<div class="topo">📩 Entrega imediata por email · PDF de 60 páginas · Garantia de 30 dias</div>
<header><div class="in"><a href="./">⚡ Guias de Obra</a><a class="btn gumroad-button" data-gumroad-overlay-checkout="true" href="{LOJA}?wanted=true">Comprar · {p}</a></div></header>
<main>
<section class="hero">
<span class="kicker">Para quem veio do Brasil</span>
<h1>É a norma de cá ou a do Brasil? Em Portugal, são as RTIEBT.</h1>
<div class="hero-flex"><img src="img/dentro-capa.jpg" alt="Capa do guia Instalações Elétricas em Portugal, edição 2026/27">
<div><p class="lead">Sou eletricista, vim do Brasil e tive de aprender as regras portuguesas do zero. Juntei <b>tudo o que precisei num guia de 60 páginas</b>, escrito em português do Brasil, com <b>a secção oficial de cada regra</b> e um glossário Portugal ↔ Brasil.</p>
<p class="oferta">{oferta}</p></div></div>
{PRAZO if lancamento() else ""}
{botao}
<a class="gratis" href="{AMOSTRA}">Prefiro ler 3 capítulos grátis primeiro</a>
<p class="mini">Pagamento seguro com cartão de débito ou crédito, pela Gumroad. A página de pagamento está em inglês: só pede <b>email, nome e cartão</b>, e o PDF chega logo ao teu email.</p>
</section>

<h2>Isto já te aconteceu?</h2>
<div class="dores">
<div><b>Os nomes são outros</b>Cá, o DR é "diferencial", o aterramento é "ligação à terra", o medidor é "contador" e o banheiro é "casa de banho". O guia traz o glossário completo.</div>
<div><b>O esquema de terra é outro</b>Em Portugal a regra nas casas é o esquema TT: a terra é feita na tua instalação, com elétrodo próprio. O guia desenha-o e explica porquê.</div>
<div><b>Quem pode assinar o quê</b>O termo de responsabilidade, o registo na DGEG pela Lei 14/2015 e quando entra a inspeção por uma EIIEL (acima de 6,90 kVA, entre outros casos).</div>
<div><b>O texto oficial não ensina</b>As RTIEBT são uma portaria com centenas de páginas que remetem umas para as outras. Aqui está tudo arrumado, com a referência ao lado para ires conferir.</div>
</div>

<h2>Vê o guia por dentro</h2>
<p>São páginas verdadeiras do PDF. Desliza para o lado 👉</p>
<div class="galeria">{galeria}</div>
{botao}

<h2>Os 19 capítulos</h2>
<ol class="caps">{caps}</ol>
<div class="caixa"><b class="t">Conferido no texto oficial</b>Cada valor foi conferido no Diário da República e no EUR-Lex em novembro de 2026, e cada regra traz a secção ou o artigo para poderes confirmar.</div>

<h2>De graça, para levares para a obra</h2>
<div class="extras"><a href="{CHECKLIST}"><span><b>Checklist da inspeção elétrica</b><br>2 páginas para levar para a obra e conferir antes de chamar o inspetor.</span><span class="p">Grátis</span></a></div>

<h2>Se quiseres, leva também</h2>
<div class="extras">
<a class="gumroad-button" data-gumroad-overlay-checkout="true" href="{PACOTE}"><span><b>Os 2 guias: elétrica + pladur</b><br>Leva também "Paredes e Tetos em Gesso Cartonado" (47 p.). Os dois pelo preço de um.</span><span class="p">14,90 €</span></a>
<a href="{MBWAY_PACOTE}?client_reference_id=site-{SLUG}-pacote"><span><b>Os 2 guias, com MB WAY</b><br>O mesmo pacote, pago na app MB WAY.</span><span class="p">14,90 €</span></a>
{extras}</div>

<div class="autor"><h2>Quem escreveu</h2>
<p>Chamo-me Lucas. Sou eletricista, aprendi o ofício na prática no Brasil e, quando cheguei a Portugal, percebi que quase nada se chamava da mesma maneira e que as regras eram outras. Estudei as RTIEBT, o DL 96/2017 e a Lei 14/2015 do zero e fui juntando as respostas que me faltavam. Este guia é esse caderno, arrumado e conferido.</p>
<p style="margin:0">Não é uma publicação oficial: é material de estudo, para perceberes as regras e saberes onde as ir confirmar.</p></div>

<h2>Garantia</h2>
<div class="garantia"><span class="s">🛡️</span><div><b>30 dias para pedires o dinheiro de volta.</b> Se o guia não te servir, respondes ao email da compra nos 30 dias seguintes e devolvemos-te o valor.</div></div>

<h2>Perguntas frequentes</h2>
<details><summary>Como recebo o guia?</summary>Logo depois do pagamento chega um email com o link para descarregar o PDF. Podes lê-lo no telemóvel, no computador ou imprimi-lo. Não é enviado livro em papel.</details>
<details><summary>Como posso pagar?</summary>Com cartão de débito ou crédito (no iPhone e no Android também pode aparecer Apple Pay ou Google Pay). O pagamento é feito pela Gumroad, a loja onde o guia está à venda, que já inclui o IVA e manda o recibo para o teu email. A página de pagamento está em inglês: <b>Email address</b> é o teu email, <b>Full name</b> o teu nome e depois os dados do cartão. <b>Com MB WAY (1 € mais barato):</b> carrega em "Pagar com MB WAY", escolhe € se perguntar a moeda e confirma na app. Logo a seguir abre-se a página de entrega: escreves o teu email, carregas em "Get" (aparece 0 €, já está pago) e o PDF chega ao teu email.</details>
<details><summary>Está em português de Portugal ou do Brasil?</summary>Está escrito em português do Brasil, mas com os termos técnicos tal como aparecem nos documentos oficiais portugueses, e com o glossário PT-PT ↔ PT-BR para não te perderes em obra.</details>
<details><summary>Serve para quem está a estudar para o curso ou a UFCD?</summary>Serve como apoio: arruma as regras por tema, explica o porquê e traz 20 exercícios com gabarito. Não substitui a formação certificada.</details>
<details><summary>Serve para fazer o registo na DGEG ou assinar termos?</summary>O guia explica o que diz a Lei 14/2015 sobre quem pode fazer o quê e como funciona o registo. Não dá nenhuma habilitação: isso depende da tua formação e do processo na DGEG.</details>
<details><summary>Posso ver antes de comprar?</summary>Sim. Os <a href="{AMOSTRA}">3 primeiros capítulos são grátis</a>: só precisas do email.</details>
{botao}

<p class="aviso">Material de estudo independente, escrito por Lucas Xeres, eletricista. Não é uma publicação oficial nem substitui as RTIEBT publicadas no Diário da República, a legislação em vigor, a formação certificada, o projeto de um técnico habilitado nem as indicações da DGEG e das entidades inspetoras. Os valores foram conferidos no texto oficial em novembro de 2026.</p>
</main>
<div class="fixo"><a class="mb" href="{mb_url}">MB WAY · {mb_p}</a><a class="gumroad-button" data-gumroad-overlay-checkout="true" href="{LOJA}?wanted=true">Cartão · {p}</a></div>
<div id="consent">🍪 Aceitas cookies da Meta só para medirmos os anúncios?<br>
<button class="sim" onclick="consentir(true)">Aceitar</button><button class="nao" onclick="consentir(false)">Recusar</button></div>
<footer>© 2026 Lucas Xeres · <a href="./">Artigos grátis</a> · <a href="{AMOSTRA}">Amostra grátis</a> · <a href="recomendar.html">Recomenda e ganha 30 %</a><br><a href="{GRUPO}">Dúvidas de obra? Grupo grátis "Obras em Portugal" no Facebook</a></footer>
<script>
function carregarPixel(){{!function(f,b,e,v,n,t,s){{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)}};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
fbq('init','{PIXEL}');fbq('track','PageView');fbq('track','ViewContent',{{content_name:'Instalações Elétricas em Portugal',currency:'EUR',value:{p.split()[0].replace(',', '.')}}});}}
function consentir(sim){{try{{localStorage.setItem('consent-meta',sim?'1':'0')}}catch(e){{}}document.getElementById('consent').style.display='none';if(sim)carregarPixel();}}
(function(){{var c=null;try{{c=localStorage.getItem('consent-meta')}}catch(e){{}}if(c==='1')carregarPixel();else if(c===null)document.getElementById('consent').style.display='block';}})();
document.addEventListener('click',function(e){{var a=e.target.closest('a');if(!a||(a.href.indexOf('gumroad.com')<0&&a.href.indexOf('buy.stripe.com')<0))return;
if(window.fbq)fbq('track','InitiateCheckout',{{content_name:a.innerText.slice(0,60)}});
if(window.goatcounter&&goatcounter.count)goatcounter.count({{path:'compra: {SLUG} -> '+(a.host.indexOf('stripe')>=0?'mbway':a.pathname),title:a.innerText.slice(0,60),event:true}});}});
</script>
{CONTADOR}</body></html>"""
