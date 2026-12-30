"""Página de venda do guia "Paredes e Tetos em Gesso Cartonado" (para anúncios e para os posts).

Criada a 25/12/2026, igual em estrutura à landing_rtiebt.py (o caminho que os concorrentes usam:
anúncio → página de venda em português → pagamento na própria página).
O concorrente direto (Manual do Gesso Cartonado, Lusora) vende a 9,90 € com temporizador falso; aqui não.
Regras: preço verdadeiro com IVA, sem contadores nem avaliações inventadas. O Lucas é eletricista:
o guia junta as regras dos manuais técnicos dos fabricantes com a página de cada valor, não diz que ele é montador.
O Pixel da Meta só carrega depois de a pessoa aceitar (RGPD).
"""
from landing_rtiebt import CSS_EXTRA, MBWAY_PACOTE, PIXEL, PRAZO, botao_mbway, preco_mbway

SLUG = "guia-pladur"
LOJA = "https://xereslucas.gumroad.com/l/gesso-cartonado"
MBWAY = ("https://buy.stripe.com/bJefZjfrbdmygmZct5gYU0c", "https://buy.stripe.com/dRmdRba6R5U62w9dx9gYU0d")
PACOTE = "https://xereslucas.gumroad.com/l/os-2-guias"
AMOSTRA = "https://xereslucas.gumroad.com/l/amostra-gesso"
EXTRAS = [  # produtos pequenos que já existem na loja (preço com IVA)
    ("https://xereslucas.gumroad.com/l/calculadora-pladur", "Calculadora de Material de Pladur (Excel)", "Metes as medidas e sai a lista de placas, perfis, parafusos, fita e massa.", "9,90 €"),
    ("https://xereslucas.gumroad.com/l/tetos-falsos-sancas-led", "Tetos Falsos e Sancas LED (PDF, 14 p.)", "Sancas, rebaixos e fita LED, com as medidas e a montagem.", "6,90 €"),
    ("https://xereslucas.gumroad.com/l/pladur-casas-de-banho-cozinhas", "Pladur em Casas de Banho e Cozinhas (PDF, 14 p.)", "Placa H1, modulação, impermeabilização dos cantos e peso do azulejo.", "6,90 €"),
]
PAGINAS = [
    ("gesso-sumario.jpg", "15 capítulos, da placa certa ao orçamento"),
    ("gesso-alturas.jpg", "A tabela das alturas máximas por montante (Gyptec, tabela 15)"),
    ("gesso-portas.jpg", "Portas e janelas: a placa em L à volta do vão"),
    ("gesso-teto.jpg", "No teto, 500 mm entre perfis, não 600"),
    ("gesso-casa-de-banho.jpg", "Cozinhas e casas de banho: que placa e que modulação usar"),
    ("gesso-eletricidade.jpg", "Cabos dentro do pladur e os códigos da inspeção"),
    ("gesso-precos.jpg", "Preços por m² em Portugal, de 10 fontes, e o IVA a 6 %"),
    ("gesso-erros.jpg", "15 erros comuns e a regra que cada um falha"),
]
CAPITULOS = ["Antes de começar", "As placas", "Perfis, parafusos e massas", "Escolher a parede certa",
             "Montar uma divisória passo a passo", "Forrar paredes existentes", "Tetos falsos contínuos",
             "Cozinhas e casas de banho", "Juntas, acabamento e pintura", "Pendurar coisas no pladur",
             "Eletricidade e canalização dentro do pladur", "Medir e orçamentar",
             "15 erros comuns e a lista de verificação", "Exercícios (20, com as respostas)", "Fontes"]


def html(BASE, CSS, CONTADOR, GRUPO, preco, lancamento):
    url = f"{BASE}{SLUG}.html"
    p = preco()
    oferta = ("Preço de lançamento até 31/12: <b>9,90 € com IVA</b> (depois 14,90 €)." if lancamento()
              else "<b>14,90 € com IVA</b>, pagamento único.")
    galeria = "".join(f'<figure><img loading="lazy" src="img/{f}" alt="{c}"><figcaption>{c}</figcaption></figure>' for f, c in PAGINAS)
    caps = "".join(f"<li>{c}</li>" for c in CAPITULOS)
    extras = "".join(f'<a class="gumroad-button" data-gumroad-overlay-checkout="true" href="{u}"><span><b>{t}</b><br>{d}</span><span class="p">{pr}</span></a>' for u, t, d, pr in EXTRAS)
    botao = (f'<a class="comprar gumroad-button" data-gumroad-overlay-checkout="true" href="{LOJA}?wanted=true">'
             f'Quero o guia · {p}<small>PDF de 47 páginas · chega ao teu email logo a seguir</small></a>'
             + botao_mbway(MBWAY, lancamento(), p, SLUG))
    mb_url, mb_p = preco_mbway(MBWAY, lancamento(), SLUG + "-barra")
    titulo = "Montante 48 ou 70? Guia prático do pladur em Portugal"
    desc = ("Guia de 47 páginas sobre paredes, forras e tetos em gesso cartonado: alturas máximas, montagem passo a passo, "
            "casas de banho, juntas Q1 a Q4, cargas, cabos segundo a RTIEBT e preços por m², com a página do manual de cada valor.")
    return f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titulo}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{url}"><meta property="og:type" content="product"><meta property="og:title" content="{titulo}">
<meta property="og:description" content="{desc}"><meta property="og:image" content="{BASE}img/livro-gesso.jpg"><meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Book","name":"Paredes e Tetos em Gesso Cartonado","author":{{"@type":"Person","name":"Lucas Xeres"}},"inLanguage":"pt-BR","numberOfPages":47,"bookFormat":"https://schema.org/EBook","image":"{BASE}img/livro-gesso.jpg","offers":{{"@type":"Offer","price":"{p.split()[0].replace(',', '.')}","priceCurrency":"EUR","availability":"https://schema.org/InStock","url":"{url}"}}}}</script>
<style>{CSS}{CSS_EXTRA}</style>
<script src="https://gumroad.com/js/gumroad.js" async></script></head><body>
<div class="topo">📩 Entrega imediata por email · PDF de 47 páginas · Garantia de 30 dias</div>
<header><div class="in"><a href="./">⚡ Guias de Obra</a><a class="btn gumroad-button" data-gumroad-overlay-checkout="true" href="{LOJA}?wanted=true">Comprar · {p}</a></div></header>
<main>
<section class="hero">
<span class="kicker">Paredes, forras e tetos</span>
<h1>Montante 48 a 600 mm só chega a 2,60 m. E a tua parede tem quanto?</h1>
<div class="hero-flex"><img src="img/gesso-capa.jpg" alt="Capa do guia Paredes e Tetos em Gesso Cartonado, edição 2026/27">
<div><p class="lead">Um guia de 47 páginas com <b>as medidas que fazem a diferença</b> entre uma parede direita e uma que racha: que montante usar, a que distância, quantas placas, como montar e quanto cobrar. <b>Cada valor traz a página do manual técnico</b> de onde saiu.</p>
<p class="oferta">{oferta}</p></div></div>
{PRAZO if lancamento() else ""}
{botao}
<a class="gratis" href="{AMOSTRA}">Prefiro ler 3 capítulos grátis primeiro</a>
<p class="mini">Pagamento seguro com cartão de débito ou crédito, pela Gumroad. A página de pagamento está em inglês: só pede <b>email, nome e cartão</b>, e o PDF chega logo ao teu email.</p>
</section>

<h2>Os erros que mais se veem</h2>
<div class="dores">
<div><b>Montante curto para a altura</b>Com uma placa por face, o montante 48 a 600 mm só chega a 2,60 m. Num pé-direito de 2,70 m há três saídas, e o guia diz qual costuma sair mais barata.</div>
<div><b>Os 600 mm da parede no teto</b>No teto, com a placa normal de 12,5 mm, o máximo entre perfis é 500 mm. Quem copia a parede fica com o teto a ondular.</div>
<div><b>A placa errada na casa de banho</b>A placa verde não é toda igual: há H1, H2 e H3. As regras para cozinhas e casas de banho pedem H1 e, nos tetos, perfis a 400 mm.</div>
<div><b>Fio solto dentro da parede</b>A RTIEBT tem regras para os cabos nos ocos das paredes, e a inspeção tem códigos próprios para isso. Há um capítulo inteiro para eletricistas.</div>
</div>

<h2>Vê o guia por dentro</h2>
<p>São páginas verdadeiras do PDF. Desliza para o lado 👉</p>
<div class="galeria">{galeria}</div>
{botao}

<h2>Os 15 capítulos</h2>
<ol class="caps">{caps}</ol>
<div class="caixa"><b class="t">De onde vêm os valores</b>Do manual técnico Gyptec (3.ª edição) e dos guias de instalação dos fabricantes, com a página ao lado de cada valor. As regras elétricas vêm da RTIEBT (Portaria 949-A/2006). Os preços por m² são a mediana de 10 fontes portuguesas.</div>

<h2>Se quiseres, leva também</h2>
<div class="extras">
<a class="gumroad-button" data-gumroad-overlay-checkout="true" href="{PACOTE}"><span><b>Os 2 guias: pladur + elétrica</b><br>Leva também "Instalações Elétricas em Portugal" (60 p.). Os dois pelo preço de um.</span><span class="p">14,90 €</span></a>
<a href="{MBWAY_PACOTE}?client_reference_id=site-{SLUG}-pacote"><span><b>Os 2 guias, com MB WAY</b><br>O mesmo pacote, pago na app MB WAY.</span><span class="p">14,90 €</span></a>
{extras}</div>
<div class="autor"><h2>Quem escreveu</h2>
<p>Chamo-me Lucas. Sou eletricista, vim do Brasil e trabalho em obra em Portugal, onde o pladur está em todo o lado e onde as dúvidas são sempre as mesmas: que montante, que placa, a que distância e quanto cobrar. Juntei as respostas dos manuais técnicos num guia só, com a página de cada valor para poderes ir confirmar.</p>
<p style="margin:0">Não é uma publicação oficial de nenhum fabricante: é material de estudo, para perceberes as regras e saberes onde as ir confirmar.</p></div>
<h2>Garantia</h2>
<div class="garantia"><span class="s">🛡️</span><div><b>30 dias para pedires o dinheiro de volta.</b> Se o guia não te servir, respondes ao email da compra nos 30 dias seguintes e devolvemos-te o valor.</div></div>

<h2>Perguntas frequentes</h2>
<details><summary>Como recebo o guia?</summary>Depois de pagares, o PDF chega ao teu email logo a seguir e fica também na tua biblioteca da Gumroad para descarregares quando quiseres.</details>
<details><summary>Como pago?</summary>Com cartão de débito ou crédito, na página de pagamento da Gumroad, que abre por cima desta. Está em inglês: "Email" é o teu email, "Name on card" o nome no cartão e "Pay" paga. Pode aparecer também Apple Pay ou Google Pay. <b>Com MB WAY (1 € mais barato):</b> carrega em "Pagar com MB WAY", escolhe € se perguntar a moeda e confirma na app. Logo a seguir abre-se a página de entrega: escreves o teu email, carregas em "Get" (aparece 0 €, já está pago) e o PDF chega ao teu email.</details>
<details><summary>Serve para quem está a começar?</summary>Sim. Começa no que é uma placa e nos perfis e vai até à montagem, ao acabamento e ao orçamento. Quem já monta usa sobretudo as tabelas e a lista de verificação.</details>
<details><summary>Serve para outras marcas de placa?</summary>As regras de montagem são muito parecidas entre fabricantes, mas confirma sempre a ficha técnica do sistema que vais montar. O guia diz de que manual saiu cada valor.</details>
<details><summary>E se não gostar?</summary>Tens 30 dias para pedir o dinheiro de volta: respondes ao email da compra.</details>
<p class="aviso">Material de estudo independente, escrito por Lucas Xeres, eletricista. Os valores vêm do manual técnico do fabricante (Gyptec, 3.ª edição) e da RTIEBT, conferidos em dezembro de 2026. Siga sempre a ficha técnica do sistema que vai montar. Pladur® é uma marca registada do respetivo titular; aqui é usado apenas como o nome comum do gesso cartonado.</p>
</main>
<div class="fixo"><a class="mb" href="{mb_url}">MB WAY · {mb_p}</a><a class="gumroad-button" data-gumroad-overlay-checkout="true" href="{LOJA}?wanted=true">Cartão · {p}</a></div>
<div id="consent">🍪 Aceitas cookies da Meta só para medirmos os anúncios?<br>
<button class="sim" onclick="consentir(true)">Aceitar</button><button class="nao" onclick="consentir(false)">Recusar</button></div>
<footer>© 2026 Lucas Xeres · <a href="./">Artigos grátis</a> · <a href="{AMOSTRA}">Amostra grátis</a> · <a href="recomendar.html">Recomenda e ganha 30 %</a><br><a href="{GRUPO}">Dúvidas de obra? Grupo grátis "Obras em Portugal" no Facebook</a></footer>
<script>
function carregarPixel(){{!function(f,b,e,v,n,t,s){{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)}};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
fbq('init','{PIXEL}');fbq('track','PageView');fbq('track','ViewContent',{{content_name:'Paredes e Tetos em Gesso Cartonado',currency:'EUR',value:{p.split()[0].replace(',', '.')}}});}}
function consentir(sim){{try{{localStorage.setItem('consent-meta',sim?'1':'0')}}catch(e){{}}document.getElementById('consent').style.display='none';if(sim)carregarPixel();}}
(function(){{var c=null;try{{c=localStorage.getItem('consent-meta')}}catch(e){{}}if(c==='1')carregarPixel();else if(c===null)document.getElementById('consent').style.display='block';}})();
document.addEventListener('click',function(e){{var a=e.target.closest('a');if(!a||(a.href.indexOf('gumroad.com')<0&&a.href.indexOf('buy.stripe.com')<0))return;
if(window.fbq)fbq('track','InitiateCheckout',{{content_name:a.innerText.slice(0,60)}});
if(window.goatcounter&&goatcounter.count)goatcounter.count({{path:'compra: {SLUG} -> '+(a.host.indexOf('stripe')>=0?'mbway':a.pathname),title:a.innerText.slice(0,60),event:true}});}});
</script>
{CONTADOR}</body></html>"""
