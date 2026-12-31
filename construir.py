"""Gera o site estático (pasta docs/, publicada pelo GitHub Pages).

Correr: python construir.py
Cada valor dos artigos vem do e-book "Instalações Elétricas em Portugal" (02-ebook-normas-eletricas),
que foi conferido no texto oficial (Diário da República e EUR-Lex) a 08/12/2026.
"""
from datetime import date
from pathlib import Path

import calc_obra
import landing_gesso
import landing_rtiebt
import pagina_guias
import teste_obra

BASE = "https://lucasxeres-dev.github.io/instalacoes-eletricas-portugal/"
LOJA = "https://xereslucas.gumroad.com/l/instalacoes-eletricas-portugal"
AMOSTRA = "https://xereslucas.gumroad.com/l/amostra-gratis"
LOJA2 = "https://xereslucas.gumroad.com/l/gesso-cartonado"
AMOSTRA2 = "https://xereslucas.gumroad.com/l/amostra-gesso"
GRUPO = "https://www.facebook.com/groups/1198606599395147"  # grupo Obras em Portugal (Facebook)
PACOTE = "https://xereslucas.gumroad.com/l/os-2-guias"
# Preço de lançamento até 31/12/2026: cada guia 9,90 € com IVA (Gumroad 9,34 € + 6 %), depois 14,90 €.
# Pacote dos 2: sempre 14,90 € com IVA (Gumroad 14,05 €). Voltar a correr o construir.py a 1/1/2027.
OFERTA_FIM = date(2026, 12, 31)
AUTOR = "Lucas Xeres"
HOJE = date.today().isoformat()
INDEXNOW = "0834a1f775c8f8b4b809ccb6bfc429e1"  # chave pública do IndexNow (não é segredo: fica no próprio site)
DOCS = Path(__file__).parent / "docs"
# Contador de visitas GoatCounter (sem cookies): https://guiasdeobra.goatcounter.com
# Também conta cada clique para a Gumroad como evento "gumroad: <página> -> <produto>".
CONTADOR = """<script data-goatcounter="https://guiasdeobra.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
<script>document.addEventListener("click",function(e){var a=e.target.closest("a");if(!a||a.href.indexOf("gumroad.com")<0||!window.goatcounter||!goatcounter.count)return;
goatcounter.count({path:"gumroad: "+location.pathname.split("/").pop()+" -> "+a.pathname,title:a.innerText.slice(0,60),event:true});});</script>"""

CSS = """
*{box-sizing:border-box}
body{margin:0;font-family:Inter,system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;color:#1b2330;background:#f6f8fb;line-height:1.6;font-size:17px}
a{color:#0d5aa7}
header{background:#0d3b66;color:#fff;border-bottom:5px solid #f2a900}
header .in{max-width:780px;margin:0 auto;padding:14px 20px;display:flex;justify-content:space-between;align-items:center;gap:12px}
header a{color:#fff;text-decoration:none;font-weight:800;letter-spacing:.02em}
header .btn{background:#f2a900;color:#071f38;padding:8px 14px;border-radius:10px;font-size:14px;white-space:nowrap}
main{max-width:780px;margin:0 auto;padding:22px 20px 40px}
h1{font-size:30px;line-height:1.2;color:#0d3b66;margin:.4em 0 .3em}
h2{font-size:22px;color:#0d3b66;margin-top:1.6em}
.lead{font-size:19px;color:#3a4657}
.ref{display:inline-block;background:#e6eef7;color:#0d3b66;font-size:13px;font-weight:700;padding:1px 8px;border-radius:6px;white-space:nowrap}
table{width:100%;border-collapse:collapse;background:#fff;margin:14px 0;font-size:15.5px;border-radius:10px;overflow:hidden;box-shadow:0 1px 3px rgba(13,59,102,.12)}
th{background:#0d3b66;color:#fff;text-align:left;padding:10px 12px}
td{padding:9px 12px;border-top:1px solid #e3e9f1;vertical-align:top}
.tab{overflow-x:auto}
.caixa{background:#fff;border-left:5px solid #0d5aa7;padding:12px 16px;border-radius:8px;margin:18px 0}
.caixa.erro{border-color:#c0392b}
.caixa b.t{display:block;margin-bottom:4px;color:#0d3b66}
.cta{background:#0d3b66;color:#fff;border-radius:14px;padding:20px;margin:30px 0;display:flex;gap:18px;align-items:center}
.cta img{width:110px;border-radius:8px;flex:none}
.cta h3{margin:0 0 6px;font-size:20px}
.cta p{margin:0 0 12px;color:#d6e6f6;font-size:15.5px}
.cta a{display:inline-block;margin:4px 8px 0 0;padding:10px 16px;border-radius:10px;font-weight:800;text-decoration:none}
.cta a.g{background:#f2a900;color:#071f38}
.cta a.s{background:transparent;color:#fff;border:2px solid #9fb8d3}
.cta a.m{background:#fff;color:#1b2330;border:2px solid #d60510}
.cta a.m b{color:#d60510}
.oferta{background:#fff4d6;border:2px solid #f2a900;border-radius:12px;padding:10px 14px;margin:0 0 12px;color:#071f38;font-size:15px}
.oferta a{color:#0d3b66;font-weight:800}
.cta p.oferta{color:#071f38;margin:0 0 12px}
.cta p a{display:inline;margin:0;padding:0;color:#ffd166;text-decoration:underline}
.cta p.oferta a{color:#0d3b66}
.lista a{display:block;background:#fff;padding:16px 18px;border-radius:12px;margin:12px 0;text-decoration:none;color:#1b2330;box-shadow:0 1px 3px rgba(13,59,102,.12)}
.lista a b{color:#0d3b66;font-size:18px;display:block}
.aviso{font-size:14px;color:#5a6676;border-top:1px solid #dfe6ee;padding-top:14px;margin-top:30px}
footer{text-align:center;font-size:14px;color:#5a6676;padding:20px}
@media(max-width:560px){h1{font-size:25px}.cta{flex-direction:column;align-items:flex-start}.cta img{width:90px}}
"""


def lancamento():
    return date.today() <= OFERTA_FIM


def preco():
    return "9,90 €" if lancamento() else "14,90 €"


def oferta(loja):
    if not lancamento():
        return ""
    return (f'<p class="oferta">🎉 <b>Preço de lançamento:</b> 9,90 € com IVA em vez de 14,90 €, só até 31/12. '
            f'E os 2 guias juntos por 14,90 €, o preço de um só. <a href="{loja}">Ver o guia</a></p>')


def botao_mbway(links, nome, origem):
    """MB WAY (Stripe) em todos os cartões de compra: os mesmos links e preços das páginas de venda (pedido do Lucas, 30/12/2026)."""
    url, pm = landing_rtiebt.preco_mbway(links, lancamento(), origem)
    return f'<a class="m" href="{url}" data-goatcounter-click="mbway: {origem} -> {nome}">Pagar com <b>MB WAY</b> · {pm}</a>'


def pacote(origem):
    """Os 2 guias, sempre com os dois modos de pagar."""
    return (f'<p style="margin:12px 0 0;font-size:15px">📚 Os 2 guias juntos, 14,90 €: '
            f'<a href="{landing_rtiebt.MBWAY_PACOTE}?client_reference_id=site-{origem}-pacote" data-goatcounter-click="mbway: {origem} -> pacote"><b>MB WAY</b></a> ou '
            f'<a href="{PACOTE}">cartão</a></p>')


def cta(gesso=False, origem="index"):
    if gesso:
        return f"""<div class="cta"><img src="img/livro-gesso.jpg" alt="Capa do guia Paredes e Tetos em Gesso Cartonado">
<div>{oferta(LOJA2)}<h3>O guia prático do pladur em Portugal (47 páginas)</h3>
<p>Alturas máximas, montagem de divisórias, forras e tetos, zonas húmidas, cargas, cabos segundo a RTIEBT e preços por m² com um orçamento resolvido. Cada valor com a página do manual técnico.</p>
<a class="g" href="{AMOSTRA2}">Baixar 3 capítulos grátis</a><a class="s" href="{LOJA2}">Ver o guia completo · {preco()}</a>{botao_mbway(landing_gesso.MBWAY, "gesso", origem)}{pacote(origem)}</div></div>"""
    return f"""<div class="cta"><img src="img/livro.jpg" alt="Capa do guia Instalações Elétricas em Portugal">
<div>{oferta(LOJA)}<h3>Todas as regras num só guia (60 páginas)</h3>
<p>RTIEBT, DL 96/2017, ensaios, casas de banho, carregadores de carros elétricos, autoconsumo e tabelas para a obra, em português do Brasil, com a referência exata de cada regra.</p>
<a class="g" href="{AMOSTRA}">Baixar 3 capítulos grátis</a><a class="s" href="{LOJA}">Ver o guia completo · {preco()}</a>{botao_mbway(landing_rtiebt.MBWAY, "eletrico", origem)}{pacote(origem)}
<p style="margin:10px 0 0;font-size:15px">🧾 Grátis: <a href="https://xereslucas.gumroad.com/l/checklist-inspecao">checklist da inspeção elétrica</a> (PDF de 2 páginas para levar para a obra).</p></div></div>"""


AVISO_ELETRICA = ("Os valores foram conferidos no texto oficial (Diário da República e EUR-Lex) em novembro de 2026. "
                  "Não substitui a leitura do texto oficial nem o projeto de um técnico habilitado.")
AVISO_GESSO = ("Os valores vêm do manual técnico do fabricante (Gyptec, 3.ª edição) e da RTIEBT, conferidos em dezembro de 2026. "
               "Siga sempre a ficha técnica do sistema que vai montar. Pladur® é uma marca registada do respetivo titular; "
               "aqui é usado apenas como o nome comum do gesso cartonado.")


def pagina(slug, titulo, descricao, corpo, artigo=True):
    url = BASE + ("" if slug == "index" else f"{slug}.html")
    ld = ""
    if artigo:
        ld = f"""<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Article","headline":"{titulo}","description":"{descricao}","author":{{"@type":"Person","name":"{AUTOR}"}},"dateModified":"{HOJE}","inLanguage":"pt-BR","image":"{BASE}img/capa.jpg","mainEntityOfPage":"{url}"}}</script>"""
    gesso = slug in {s for s, *_ in ARTIGOS_GESSO}
    outros = "".join(f'<a href="{s}.html"><b>{t}</b>{d}</a>' for s, t, d, _ in TODOS if s != slug)
    return f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titulo}</title><meta name="description" content="{descricao}">
<link rel="canonical" href="{url}"><meta name="author" content="{AUTOR}">
<meta property="og:type" content="{'article' if artigo else 'website'}"><meta property="og:title" content="{titulo}">
<meta property="og:description" content="{descricao}"><meta property="og:image" content="{BASE}img/capa.jpg"><meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<style>{CSS}</style>{ld}</head><body>
<header><div class="in"><a href="./">⚡ Instalações Elétricas em Portugal</a><a class="btn" href="{AMOSTRA2 if gesso else AMOSTRA}">Amostra grátis</a></div></header>
<main>{corpo}
{cta(gesso, slug) if artigo else ''}
{'<h2>Leia também</h2><div class="lista">' + outros + '</div>' if artigo else ''}
<p class="aviso">Material de estudo, escrito por {AUTOR}, eletricista. {AVISO_GESSO if gesso else AVISO_ELETRICA}</p>
</main><footer>© 2026 {AUTOR} · <a href="{LOJA}">Guia de instalações elétricas</a> · <a href="{LOJA2}">Guia do pladur</a> · <a href="{AMOSTRA}">Amostras grátis</a> · <a href="recomendar.html">Recomende os guias e ganhe 30 %</a><br><a href="{GRUPO}">Dúvidas de obra? Entre no grupo grátis do Facebook "Obras em Portugal"</a></footer>{CONTADOR}</body></html>"""


# (slug, título, descrição curta para a lista e para o Google, corpo HTML)
ARTIGOS = [
("resumo-rtiebt",
 "Resumo das RTIEBT: as regras que mais se usam na obra (com a secção de cada uma)",
 "O que são as RTIEBT (Portaria 949-A/2006), as 8 partes, e as regras do dia a dia numa tabela: secções dos cabos, diferenciais, terra TT, casa de banho, ensaios, carregadores. Com a secção oficial e o link para cada explicação.",
 """<h1>Resumo das RTIEBT: as regras que mais se usam na obra</h1>
<p class="lead">As RTIEBT (Regras Técnicas das Instalações Elétricas de Baixa Tensão) são o equivalente português da NBR 5410. Foram aprovadas pela <b>Portaria n.º 949-A/2006</b>, de 11 de setembro, e a secção dos carregadores de carros elétricos (722) veio depois, pela <b>Portaria n.º 252/2015</b>. Aqui está o essencial numa página, com a secção de cada regra para a ires conferir.</p>
<div class="caixa"><b class="t">Para quem vem do Brasil</b>Muda quase tudo de nome: o DR é o <b>diferencial</b>, o aterramento é a <b>ligação à terra</b>, o medidor é o <b>contador</b> e o banheiro é a <b>casa de banho</b>. E nas casas a regra é o <b>esquema TT</b>: a terra é feita na tua instalação, com elétrodo próprio.</div>
<h2>As 8 partes das RTIEBT</h2>
<div class="tab"><table><tr><th>Parte</th><th>O que tem</th></tr>
<tr><td><b>1</b></td><td>Generalidades: a que instalações se aplicam e os princípios fundamentais</td></tr>
<tr><td><b>2</b></td><td>Definições</td></tr>
<tr><td><b>3</b></td><td>Características gerais das instalações (potências, esquemas de ligação à terra)</td></tr>
<tr><td><b>4</b></td><td>Proteção para garantir a segurança (choques elétricos, efeitos térmicos, sobreintensidades)</td></tr>
<tr><td><b>5</b></td><td>Seleção e instalação dos equipamentos (cabos, tubos, aparelhagem, terras)</td></tr>
<tr><td><b>6</b></td><td>Verificação e manutenção: os ensaios antes de ligar</td></tr>
<tr><td><b>7</b></td><td>Instalações e locais especiais: casas de banho (701), carregadores (722) e outros</td></tr>
<tr><td><b>8</b></td><td>Regras complementares: habitações (801.5), estabelecimentos que recebem público (801.2) e outros</td></tr></table></div>
<h2>As regras do dia a dia</h2>
<div class="tab"><table><tr><th>Tema</th><th>A regra</th><th>Onde está</th></tr>
<tr><td>Secções dos cabos</td><td>1,5 mm² na iluminação, 2,5 mm² nas tomadas e 4 mm² no fogão; no máximo 8 pontos por circuito. <a href="seccoes-minimas-cabos-habitacao.html">Ver a tabela</a></td><td><span class="ref">801.5.8</span></td></tr>
<tr><td>Diferenciais nas casas</td><td>Nas habitações o corte automático é sempre feito por diferenciais. <a href="protecao-diferencial-habitacao-disjuntor-entrada.html">As duas formas de o garantir</a></td><td><span class="ref">801.5.9</span></td></tr>
<tr><td>Terra no esquema TT</td><td>R<sub>A</sub> × I<sub>a</sub> ≤ 50 V, com o limite de 100 Ω nas habitações. <a href="cores-fios-terra-esquema-tt-portugal.html">A conta explicada</a></td><td><span class="ref">Parte 4</span></td></tr>
<tr><td>Cores dos fios</td><td>Fase castanha, preta ou cinzenta, neutro azul e terra verde-amarela. <a href="cores-fios-terra-esquema-tt-portugal.html">O código completo</a></td><td><span class="ref">Parte 5</span></td></tr>
<tr><td>Casa de banho</td><td>Volume 0 IPX7, volume 1 IPX5, volume 2 IPX4, volume 3 IPX1. <a href="casa-de-banho-volumes-ip.html">As medidas de cada volume</a></td><td><span class="ref">701</span></td></tr>
<tr><td>Ensaios antes de ligar</td><td>Inspeção visual primeiro, depois continuidade e isolamento: 0,5 MΩ a 500 V CC nos circuitos até 500 V. <a href="ensaios-isolamento-continuidade.html">A ordem dos 10 ensaios</a></td><td><span class="ref">61 e 612</span></td></tr>
<tr><td>Carregador de carro elétrico</td><td>Circuito dedicado e diferencial de 30 mA tipo A por ponto. <a href="carregador-carro-eletrico-casa-condominio.html">Casa e condomínio</a></td><td><span class="ref">722</span></td></tr>
<tr><td>Cabos dentro do pladur</td><td>Regras próprias para os cabos nos ocos da construção. <a href="cabos-eletricos-dentro-pladur-rtiebt.html">O que se exige</a></td><td><span class="ref">521.9.5</span></td></tr>
<tr><td>Lojas, restaurantes, escolas</td><td>A categoria sai da lotação, de N ≤ 50 (5.ª) a mais de 1000 pessoas (1.ª). <a href="estabelecimentos-recebendo-publico-categorias-erp.html">As 5 categorias</a></td><td><span class="ref">801.2</span></td></tr>
<tr><td>Disjuntores e diferenciais</td><td>A curva B, C ou D diz quando o disjuntor dispara; o tipo AC, A, F ou B diz que defeitos o diferencial vê. <a href="disjuntor-curva-b-c-d-diferencial-tipo-ac-a-f-b.html">Qual usar</a></td><td><span class="ref">Parte 5</span></td></tr></table></div>
<h2>O que não está nas RTIEBT</h2>
<p>As RTIEBT dizem <b>como</b> se faz a instalação. Quem pode fazer, quando há inspeção e que papéis são precisos está noutras leis:</p>
<ul><li><b>DL 96/2017</b>: até 6,90 kVA basta a declaração de quem executou; acima disso entra a inspeção por uma EIIEL; acima de 10,35 kVA no imóvel é preciso projeto. <a href="quando-e-preciso-inspecao-projeto.html">A tabela completa</a></li>
<li><b>Lei 14/2015</b>: quem pode projetar, executar e explorar, e o registo de técnico antes de começar. <a href="registo-tecnico-eletricista-portugal-lei-14-2015.html">Como funciona</a></li>
<li><b>DL 15/2022</b>: painéis solares e kits de varanda (até 800 W sem injeção está isento). <a href="paineis-solares-casa-comunicacao-previa-upac.html">Isenção, comunicação prévia ou registo</a></li>
<li><b>DL 93/2025</b>: o direito do condómino a instalar o carregador. <a href="carregador-carro-eletrico-casa-condominio.html">Ver o artigo</a></li></ul>
<div class="caixa"><b class="t">Tudo isto num guia só</b>O guia "Instalações Elétricas em Portugal" (60 páginas) junta as RTIEBT, o DL 96/2017 e a Lei 14/2015, com a secção de cada regra, o glossário Portugal ↔ Brasil, tabelas de consulta rápida e 20 exercícios. <a href="guia-rtiebt.html">Ver o guia por dentro</a></div>
<p>O texto oficial das RTIEBT está no <a href="https://diariodarepublica.pt/dr/legislacao-consolidada/portaria/2006-70055500">Diário da República</a>. Usa a ortografia antiga ("eléctrica", "protecção"), por isso pesquisa também assim.</p>"""),

("seccoes-minimas-cabos-habitacao",
 "Secções mínimas dos cabos numa habitação em Portugal (RTIEBT 801.5.8)",
 "1,5 mm² na iluminação, 2,5 mm² nas tomadas e 4 mm² no fogão: a tabela das RTIEBT, o limite de 8 pontos por circuito e a potência mínima por número de compartimentos.",
 """<h1>Secções mínimas dos cabos numa habitação em Portugal</h1>
<p class="lead">Quem chega do Brasil está habituado à NBR 5410. Em Portugal manda a RTIEBT (Regras Técnicas das Instalações Elétricas de Baixa Tensão), e a secção 801.5 é a que mais se usa no dia a dia: a das habitações.</p>
<h2>A tabela das secções mínimas</h2>
<div class="tab"><table><tr><th>Circuito</th><th>Secção mínima</th></tr>
<tr><td>Iluminação</td><td><b>1,5 mm²</b></td></tr>
<tr><td>Tomadas</td><td><b>2,5 mm²</b></td></tr>
<tr><td>Termoacumulador</td><td><b>2,5 mm²</b></td></tr>
<tr><td>Máquinas de lavar e secar roupa, máquina de lavar loiça</td><td><b>2,5 mm²</b></td></tr>
<tr><td>Climatização</td><td><b>2,5 mm²</b></td></tr>
<tr><td>Fogão</td><td><b>4 mm²</b></td></tr></table></div>
<p>Fonte: <span class="ref">RTIEBT 801.5.8</span>. São <b>mínimos</b>: a secção real sai do cálculo da potência prevista e da queda de tensão.</p>
<div class="caixa"><b class="t">Exceção que pouca gente conhece</b>Tomadas ligadas a um circuito de iluminação podem usar 1,5 mm² se forem comandadas por um interruptor e se o compartimento tiver uma instalação fixa e separada de climatização.</div>
<h2>Máximo de 8 pontos por circuito</h2>
<p>Cada circuito final de uma habitação não deve alimentar mais de <b>8 pontos de utilização</b>. Duas ou mais tomadas de 16 A no mesmo aparelho contam como <b>um</b> ponto. Os aparelhos fixos de climatização ficam num circuito próprio, com no máximo <b>5 aparelhos</b> por circuito <span class="ref">RTIEBT 801.5.3</span>.</p>
<h2>Potência mínima da habitação</h2>
<div class="tab"><table><tr><th>Habitação</th><th>Monofásico</th><th>Trifásico</th></tr>
<tr><td>1 compartimento</td><td>3,45 kVA (15 A)</td><td>—</td></tr>
<tr><td>2 a 6 compartimentos</td><td>6,90 kVA (30 A)</td><td>6,90 kVA (10 A)</td></tr>
<tr><td>Mais de 6 compartimentos</td><td>10,35 kVA (45 A)</td><td>10,35 kVA (15 A)</td></tr></table></div>
<p>Fonte: <span class="ref">RTIEBT 801.5.2.2</span>. Se houver recetores trifásicos, a alimentação tem de ser trifásica.</p>
<div class="caixa erro"><b class="t">Erro comum</b>Usar 2,5 mm² no fogão "porque sempre funcionou". A RTIEBT exige no mínimo 4 mm² no circuito do fogão. <a href="fogao-placa-cabo-disjuntor-tomada.html">Ver a tabela por potência da placa</a>.</div>
<h2>E as proteções?</h2>
<p>Nas habitações a proteção contra sobrecargas e curtos-circuitos é feita por <b>disjuntores</b> <span class="ref">801.5.5.1</span>, e o corte automático contra contactos indiretos é feito sempre por <b>diferenciais</b>, qualquer que seja o esquema de terra <span class="ref">801.5.9</span>. Com disjuntor de entrada diferencial, a resistência global de terra tem de ser <b>inferior a 100 Ω</b> <span class="ref">801.5.6.1</span>.</p>"""),

("fogao-placa-cabo-disjuntor-tomada",
 "Fogão e placa elétrica: que cabo, que disjuntor e que tomada (RTIEBT)",
 "4 mm² é o mínimo para o fogão, mas uma placa de 7,2 kW dentro de pladur com lã já pede 6 mm². Tabela por potência, disjuntor, tomada ou caixa de ligação e potência contratada, com a secção de cada regra.",
 """<h1>Fogão e placa elétrica: que cabo, que disjuntor e que tomada</h1>
<p class="lead">Resposta curta: no mínimo <b>4 mm²</b>, em circuito só para isso, com o disjuntor escolhido pela potência da placa. Numa placa de 7,2 kW, os 4 mm² passam à justa em tubo embebido na alvenaria e já <b>não chegam</b> dentro de uma parede com isolamento térmico: aí são 6 mm².</p>
<h2>O mínimo não é a conta feita</h2>
<p>A tabela das habitações manda pôr pelo menos <b>4 mm²</b> no circuito do fogão. A mesma secção diz que os condutores se escolhem pela <b>potência prevista</b>, e os 4 mm² são só o valor abaixo do qual não se pode ir <span class="ref">RTIEBT 801.5.8</span>. As outras secções mínimas estão <a href="seccoes-minimas-cabos-habitacao.html">neste artigo</a>.</p>
<h2>Tabela: potência, disjuntor e cabo</h2>
<p>Monofásico a 230 V, cobre com isolamento em PVC, um só circuito no tubo e 30 °C de temperatura ambiente:</p>
<div class="tab"><table><tr><th>Placa</th><th>Disjuntor</th><th>Alvenaria (B)</th><th>Parede isolada (A)</th></tr>
<tr><td>4,6 kW (20 A)</td><td>20 A</td><td>4 mm²</td><td>4 mm²</td></tr>
<tr><td>5,7 kW (25 A)</td><td>25 A</td><td>4 mm²</td><td>4 mm²</td></tr>
<tr><td>7,2 kW (31 A)</td><td>32 A</td><td>4 mm², sem folga</td><td><b>6 mm²</b></td></tr></table></div>
<p><b>B</b> é tubo embebido na alvenaria: 4 mm² aguentam 32 A e 6 mm² aguentam 41 A. <b>A</b> é tubo dentro de parede com isolamento térmico, como um pladur com lã: 4 mm² aguentam 26 A e 6 mm² aguentam 34 A <span class="ref">RTIEBT, quadros 52H e 52-C1</span>. A regra por trás da tabela: a corrente do disjuntor não pode ser menor do que a da placa nem maior do que a que o cabo aguenta <span class="ref">433.2</span>.</p>
<div class="caixa"><b class="t">Dois circuitos no mesmo tubo</b>A corrente admissível desce para 80 % <span class="ref">quadro 52-E1</span>. Os 4 mm² na alvenaria passam de 32 A para 25,6 A e deixam de servir para um disjuntor de 32 A. Os 6 mm² ficam com 32,8 A e ainda servem.</div>
<h2>Exemplo resolvido: placa de 7,2 kW a 15 m do quadro</h2>
<ol><li>Corrente: 7200 ÷ 230 = <b>31,3 A</b>. Disjuntor de 32 A.</li>
<li>Cabo: a cozinha tem parede de pladur com lã, por isso método A. Os 4 mm² só aguentam 26 A. Vai <b>6 mm²</b>.</li>
<li>Queda de tensão: 2 × 0,0214 × 15 × 31,3 ÷ 6 = 3,3 V, ou seja, <b>1,5 %</b>. O limite é 5 % <span class="ref">525</span>, contado desde a origem da instalação.</li></ol>
<h2>Tomada ou caixa de ligação?</h2>
<ul><li>Uma tomada doméstica é de <b>16 A</b>, ou seja, 3,68 kW a 230 V. Uma placa de 7,2 kW não pode ficar numa tomada dessas.</li>
<li>As tomadas até 16 A têm de ter <b>obturadores</b>. Acima de 16 A, têm de ter <b>tampa</b> e ser só as necessárias <span class="ref">801.5.6.4</span>.</li>
<li>Sem tomada, a canalização embebida acaba numa <b>caixa de ligações</b>. O eixo da caixa fica pelo menos a 50 mm do pavimento acabado, ou a <b>120 mm</b> quando a corrente é de 32 A ou mais <span class="ref">559.1.1</span>.</li>
<li>O condutor de proteção vai sempre, ligado à massa do aparelho <span class="ref">801.5.6.2</span>, e o circuito fica protegido por diferencial <span class="ref">801.5.9</span>.</li></ul>
<h2>E o forno à parte?</h2>
<p>A tabela da RTIEBT fala em "fogões" e não separa a placa do forno. Na prática: um forno de encastrar que traga ficha de 16 A pode ir a uma tomada em 2,5 mm², de preferência num circuito só dele. A placa segue os 4 mm² ou mais. Se o fabricante pedir uma secção maior, vale a do fabricante.</p>
<div class="caixa erro"><b class="t">Erro comum</b>Trocar o fogão a gás por uma placa de indução e ligá-la ao circuito das tomadas da cozinha, em 2,5 mm². E, quando o disjuntor começa a disparar, pôr um maior. O disjuntor protege o cabo: com um maior, o cabo aquece dentro da parede sem ninguém dar por isso.</div>
<h2>A potência contratada chega?</h2>
<p>Uma placa que chegue aos 7,2 kW já passa, sozinha, dos <b>6,90 kVA</b>. Há placas que deixam limitar a potência máxima; está no manual do aparelho. Se for preciso aumentar a potência da casa acima de 6,90 kVA, entra a inspeção: ver <a href="quando-e-preciso-inspecao-projeto.html">quando é preciso inspeção ou projeto</a>.</p>
<h2>Para levar para a obra</h2>
<ul><li>Ver a potência máxima na chapa ou no manual da placa.</li>
<li>Ver por onde passa o tubo: alvenaria ou parede com isolamento, e quantos circuitos leva.</li>
<li>Escolher o disjuntor pela corrente da placa e o cabo pelo disjuntor.</li>
<li>Circuito só para a placa, com nome no quadro.</li></ul>
<div class="caixa"><b class="t">As outras contas da casa</b>O guia "Instalações Elétricas em Portugal" tem as tabelas de secções, disjuntores e queda de tensão, exercícios resolvidos e a secção da RTIEBT em cada regra. <a href="guia-rtiebt.html">Ver o guia por dentro</a></div>"""),

("quando-e-preciso-inspecao-projeto",
 "Quando é preciso inspeção, projeto ou só a declaração do eletricista (DL 96/2017)",
 "Até 6,90 kVA basta a declaração de quem executou; acima disso entra a inspeção por uma EIIEL; acima de 10,35 kVA no imóvel é preciso projeto. Explicado com a tabela do DL 96/2017.",
 """<h1>Inspeção, projeto ou só a declaração? O que diz o DL 96/2017</h1>
<p class="lead">É a pergunta que todo cliente faz: "preciso de inspeção para ligar a luz?". A resposta está no Decreto-Lei 96/2017, que regula as instalações elétricas de serviço particular desde 1 de janeiro de 2018.</p>
<h2>Os três tipos de instalação</h2>
<div class="tab"><table><tr><th>Tipo</th><th>O que é</th><th>Exemplo</th></tr>
<tr><td><b>A</b></td><td>Produção própria, temporária ou itinerante, de segurança ou de socorro</td><td>Gerador de um evento</td></tr>
<tr><td><b>B</b></td><td>Alimentada em média, alta ou muito alta tensão</td><td>Fábrica com PT próprio</td></tr>
<tr><td><b>C</b></td><td>Alimentada em baixa tensão</td><td>Casas, lojas, escritórios</td></tr></table></div>
<p>Fonte: <span class="ref">DL 96/2017, art. 3.º</span></p>
<h2>Que documento é preciso para ligar à rede</h2>
<div class="tab"><table><tr><th>Situação</th><th>Documento</th></tr>
<tr><td>Habitação até <b>6,90 kVA</b></td><td>Declaração de conformidade ou termo de responsabilidade de quem executou (EI ou técnico)</td></tr>
<tr><td>Tipo C residencial acima de 6,90 kVA, ou não residencial</td><td>Declaração de inspeção, passada por uma <b>EIIEL</b></td></tr>
<tr><td>Tipo B, ou tipo A acima de 100 kVA</td><td>Certificado de exploração da DGEG</td></tr></table></div>
<p>Fonte: <span class="ref">DL 96/2017, art. 4.º</span>. Depois dos ensaios, quem executou entrega logo ao cliente o código de acesso à declaração <span class="ref">art. 7.º</span>.</p>
<h2>Quando é obrigatório projeto</h2>
<ul><li>Tipo C num imóvel cujo <b>somatório das potências</b> seja superior a <b>10,35 kVA</b> (sem aplicar os fatores de simultaneidade);</li>
<li>Todas as instalações de tipo B;</li>
<li>Recintos de espetáculos com público, locais com risco de explosão, parques de campismo e marinas;</li>
<li>Tipo A de segurança ou socorro acima de 3,45 kVA.</li></ul>
<p>Fonte: <span class="ref">DL 96/2017, art. 5.º</span></p>
<h2>Se a inspeção encontrar problemas</h2>
<div class="tab"><table><tr><th>Classe</th><th>Consequência</th></tr>
<tr><td><b>G</b> (grave)</td><td>Impede a ligação ou obriga a cortar o fornecimento</td></tr>
<tr><td><b>NG-1</b></td><td>Reparar no prazo máximo de <b>60 dias</b></td></tr>
<tr><td><b>NG-2</b></td><td>Corrigir na próxima intervenção</td></tr></table></div>
<p>Fonte: <span class="ref">DL 96/2017, arts. 10.º e 11.º</span></p>
<div class="caixa"><b class="t">Repare nos números</b>6,90 kVA e 10,35 kVA são também as potências mínimas das habitações na RTIEBT (801.5.2.2). Uma casa com mais de 6 compartimentos já começa nos 10,35 kVA.</div>"""),

("casa-de-banho-volumes-ip",
 "Casa de banho: volumes 0, 1, 2 e 3 e o IP mínimo de cada um (RTIEBT 701)",
 "Volume 0 IPX7, volume 1 IPX5, volume 2 IPX4, volume 3 IPX1. As medidas de cada volume, onde pode haver tomadas e a ligação equipotencial suplementar.",
 """<h1>Casa de banho: volumes e IP mínimo</h1>
<p class="lead">A casa de banho é o local da casa onde o risco de choque é maior. A RTIEBT divide-a em volumes, do mais perigoso (0) ao menos perigoso (exterior), e cada um tem regras próprias <span class="ref">RTIEBT 701</span>.</p>
<h2>As medidas dos volumes</h2>
<div class="tab"><table><tr><th>Volume</th><th>Onde fica</th></tr>
<tr><td><b>0</b></td><td>Dentro da banheira ou da base de duche</td></tr>
<tr><td><b>1</b></td><td>Por cima do volume 0, até <b>2,25 m</b> do pavimento</td></tr>
<tr><td><b>2</b></td><td>Faixa de <b>0,60 m</b> à volta do volume 1, até 2,25 m</td></tr>
<tr><td><b>3</b></td><td>Faixa de <b>2,40 m</b> à volta do volume 2, até 2,25 m (e acima do volume 2 até 3,00 m)</td></tr>
<tr><td>Exterior</td><td>O resto da casa de banho</td></tr></table></div>
<p>Fonte: <span class="ref">RTIEBT 701.32</span>. Num duche sem base, os volumes 0 e 1 medem-se num raio de 0,60 m à volta da cabeça do chuveiro.</p>
<h2>IP mínimo e o que é permitido</h2>
<div class="tab"><table><tr><th>Volume</th><th>IP mínimo</th><th>Tomadas e interruptores</th></tr>
<tr><td><b>0</b></td><td>IPX7</td><td>Nenhuns (só TRS até 12 V CA / 30 V CC)</td></tr>
<tr><td><b>1</b></td><td>IPX5</td><td>Nenhuns, exceto interruptores de circuitos TRS até 12 V</td></tr>
<tr><td><b>2</b></td><td>IPX4</td><td>Só TRS ou tomada com transformador de separação (a da máquina de barbear)</td></tr>
<tr><td><b>3</b></td><td>IPX1</td><td>Permitidos com diferencial de <b>30 mA</b>, TRS ou transformador de separação</td></tr></table></div>
<p>Fonte: <span class="ref">RTIEBT 701.512.2, 701.53 e 701.55</span>. Em balneários públicos, os volumes 2 e 3 sobem para IPX5.</p>
<div class="caixa erro"><b class="t">Erro comum</b>Pôr uma tomada normal ao lado do lavatório sem ver se está no volume 2. A faixa de 0,60 m à volta da banheira ou do duche é volume 2, e aí uma tomada comum não é permitida.</div>
<h2>Outras regras que caem na inspeção</h2>
<ul><li><b>Ligação equipotencial suplementar</b> obrigatória, a ligar todos os elementos condutores dos volumes 0 a 3 aos condutores de proteção <span class="ref">701.413.1.6</span>;</li>
<li>Canalizações de <b>classe II</b> ou equivalente <span class="ref">701.52</span>;</li>
<li>Proibidos os candeeiros suspensos pelos próprios fios <span class="ref">701.55.06</span>;</li>
<li>O aquecedor de água no volume 1 só com diferencial de IΔn ≤ 30 mA.</li></ul>"""),

("kit-solar-varanda-800w",
 "Kit solar de varanda: o limite agora é 800 W (DL 15/2022 na redação do DL 130/2026)",
 "Desde 28/08/2026 os kits fotovoltaicos de tomada só ficam isentos até 800 W e sem injetar na rede. Acima disso, comunicação prévia e instalação por profissional.",
 """<h1>Kit solar de varanda: o limite agora é 800 W</h1>
<p class="lead">Muitas páginas ainda dizem 700 W. Desde <b>28 de agosto de 2026</b>, com o Decreto-Lei 130/2026, o limite de isenção do autoconsumo passou para <b>800 W</b>.</p>
<h2>Que procedimento se aplica</h2>
<div class="tab"><table><tr><th>Potência da UPAC</th><th>Procedimento</th></tr>
<tr><td>Até <b>800 W</b>, sem injetar excedentes na rede</td><td>Isento de controlo prévio</td></tr>
<tr><td>Até <b>30 kW</b></td><td>Comunicação prévia</td></tr>
<tr><td>De 30 kW a 1 MW</td><td>Registo prévio e certificado de exploração</td></tr>
<tr><td>Acima de 1 MW</td><td>Licença de produção e de exploração</td></tr></table></div>
<p>Fonte: <span class="ref">DL 15/2022, art. 11.º, na redação do DL 130/2026</span>. UPAC = Unidade de Produção para Autoconsumo.</p>
<div class="caixa erro"><b class="t">O pormenor que muda tudo</b>A isenção exige as <b>duas</b> condições: até 800 W <b>e</b> sem injeção de excedentes. Um kit de 600 W que injeta na rede já precisa de comunicação prévia.</div>
<h2>Quem pode instalar</h2>
<p>Acima de 800 W, a instalação tem de ser feita por uma <b>entidade instaladora</b> ou por um <b>técnico responsável pela execução</b> (Lei 14/2015 e DL 96/2017). Quem instala tem de garantir que a UPAC está isenta ou devidamente comunicada, registada ou licenciada.</p>
<h2>Painéis na cobertura do prédio</h2>
<p>Se a UPAC ficar numa parte comum (por exemplo, o telhado), o condomínio ou o proprietário podem opor-se no prazo de <b>20 dias</b> a contar da comunicação prévia, nos casos previstos no diploma.</p>
<h2>E as regras técnicas?</h2>
<p>As RTIEBT de 2006 não têm uma secção própria para fotovoltaico. Aplicam-se as regras gerais, completadas pela série HD 60364-7-712, pela série EN 62446 (documentação e ensaios) e pelas exigências do operador de rede.</p>"""),

("carregador-carro-eletrico-casa-condominio",
 "Instalar carregador de carro elétrico em casa ou no condomínio: regras em Portugal",
 "Circuito dedicado, diferencial de 30 mA tipo A por ponto (RTIEBT 722) e o direito do condómino a instalar o posto com aviso de 30 dias (DL 93/2025).",
 """<h1>Carregador de carro elétrico em casa ou no condomínio</h1>
<p class="lead">É dos trabalhos que mais crescem. Há duas camadas a conhecer: a técnica (RTIEBT secção 722) e a legal (Decreto-Lei 93/2025, que substituiu o DL 39/2010).</p>
<h2>As regras técnicas (RTIEBT 722)</h2>
<div class="tab"><table><tr><th>Tema</th><th>Regra</th></tr>
<tr><td>Circuito</td><td>Cada veículo tem um <b>circuito dedicado</b></td></tr>
<tr><td>Simultaneidade</td><td>Circuito de um ponto: fator <b>1,00</b>. Menos que isso só com controlador de carga</td></tr>
<tr><td>Diferencial</td><td>Um por ponto, <b>IΔn ≤ 30 mA</b>, a cortar todos os condutores ativos incluindo o neutro</td></tr>
<tr><td>Tipo</td><td>No mínimo <b>tipo A</b>. Em trifásico com carga desconhecida, proteção contra componente contínua (ex.: tipo B)</td></tr>
<tr><td>Exterior</td><td>Pelo menos IPX4 e IP4X</td></tr>
<tr><td>Tomadas</td><td>Fixas, em quadro ou invólucro. Tomadas móveis não</td></tr></table></div>
<p>Fonte: <span class="ref">RTIEBT 722, redação da Portaria 252/2015</span></p>
<div class="caixa erro"><b class="t">Erro comum</b>Pendurar o carregador no diferencial geral da casa. Cada ponto de carregamento precisa do <b>seu próprio</b> diferencial de 30 mA.</div>
<h2>Os modos de carga</h2>
<ul><li><b>Modo 1:</b> tomada normalizada até 16 A;</li>
<li><b>Modo 2:</b> tomada até 32 A com caixa de controlo no cabo;</li>
<li><b>Modo 3:</b> posto dedicado (wallbox, o "SAVE");</li>
<li><b>Modo 4:</b> carregador externo (carga rápida em corrente contínua).</li></ul>
<h2>No condomínio: o direito à tomada</h2>
<p>Num prédio existente, qualquer condómino pode instalar, à sua custa, um ponto de carregamento no seu lugar de estacionamento <span class="ref">DL 93/2025, art. 23.º</span>:</p>
<ol><li>Avisa por escrito a administração com <b>pelo menos 30 dias</b> de antecedência;</li>
<li>O condomínio só se pode opor em casos limitados (instalar ele próprio um ponto partilhado em 90 dias, risco comprovado por parecer técnico, dificultar a circulação, entre outros);</li>
<li>A oposição é decidida em 30 dias, por maioria do valor do prédio, e fica em ata.</li></ol>
<p>Em casa ou na garagem da empresa, o posto pode ser instalado pelo próprio detentor do local ou por quem ele autorizar <span class="ref">art. 21.º</span>, sempre cumprindo as regras técnicas.</p>"""),

("ensaios-isolamento-continuidade",
 "Ensaios antes de ligar: ordem oficial e valores de isolamento (RTIEBT 61 e 612)",
 "Inspeção visual primeiro, depois continuidade (4 a 24 V, 0,2 A) e isolamento: 0,5 MΩ a 500 V CC nos circuitos até 500 V. A ordem dos 10 ensaios da RTIEBT.",
 """<h1>Ensaios antes de ligar: a ordem oficial e os valores</h1>
<p class="lead">Antes de entregar a declaração ao cliente, quem executou faz os ensaios e verificações (DL 96/2017, art. 7.º). A RTIEBT diz quais e por que ordem.</p>
<h2>Primeiro: inspeção visual</h2>
<p>Faz-se em regra com toda a instalação <b>sem tensão</b> <span class="ref">RTIEBT 611.1</span>: proteção contra choques, barreiras corta-fogo, secções, regulação das proteções, seccionamento e influências externas <span class="ref">611.3</span>.</p>
<h2>Os ensaios, pela ordem recomendada</h2>
<ol><li>Continuidade dos condutores de proteção e das ligações equipotenciais <span class="ref">612.2</span></li>
<li>Resistência de isolamento <span class="ref">612.3</span></li>
<li>Proteção por separação dos circuitos <span class="ref">612.4</span></li>
<li>Resistência de isolamento de pavimentos e paredes <span class="ref">612.5</span></li>
<li>Corte automático da alimentação <span class="ref">612.6</span></li>
<li>Polaridade <span class="ref">612.7</span></li>
<li>Ensaio dielétrico <span class="ref">612.8</span></li>
<li>Ensaios funcionais <span class="ref">612.9</span></li>
<li>Proteção contra efeitos térmicos <span class="ref">612.10</span></li>
<li>Quedas de tensão <span class="ref">612.11</span></li></ol>
<p>Se um ensaio falhar, depois de corrigir repete-se esse ensaio e todos os anteriores que possam ter sido afetados.</p>
<h2>Continuidade</h2>
<p>Fonte com tensão em vazio <b>entre 4 V e 24 V</b>, capaz de fornecer <b>pelo menos 0,2 A</b> <span class="ref">612.2</span>.</p>
<h2>Resistência de isolamento</h2>
<div class="tab"><table><tr><th>Circuito</th><th>Tensão de ensaio</th><th>Mínimo</th></tr>
<tr><td>TRS e TRP</td><td>250 V CC</td><td><b>0,25 MΩ</b></td></tr>
<tr><td>Até 500 V</td><td>500 V CC</td><td><b>0,5 MΩ</b></td></tr>
<tr><td>Acima de 500 V</td><td>1000 V CC</td><td><b>1,0 MΩ</b></td></tr></table></div>
<p>Fonte: <span class="ref">RTIEBT 612.3, Quadro 61A</span></p>
<div class="caixa erro"><b class="t">Cuidado com a eletrónica</b>Se houver equipamentos eletrónicos ligados, mede-se só entre os condutores ativos <b>ligados entre si</b> e a terra. Aplicar 500 V entre fase e neutro pode estragar o que está ligado.</div>
<h2>Depois de entrar em serviço</h2>
<p>As verificações periódicas incluem o isolamento, a eficácia do corte automático, as proteções contra sobreintensidades e o aperto das ligações <span class="ref">621.1</span>. Algumas instalações sem técnico de exploração têm inspeção obrigatória <b>de 5 em 5 anos</b> (DL 96/2017, art. 19.º).</p>"""),

("registo-tecnico-eletricista-portugal-lei-14-2015",
 "Como trabalhar como eletricista em Portugal: o registo de técnico (Lei 14/2015)",
 "Quem pode projetar, executar e explorar instalações elétricas, o limite de 41,4 kVA a título individual, o registo obrigatório antes de começar e o que fazer com uma formação tirada no Brasil.",
 """<h1>Como trabalhar como eletricista em Portugal: o registo de técnico</h1>
<p class="lead">Em Portugal não basta saber fazer: para assinar uma instalação é preciso estar <b>registado</b>. Quem define quem pode fazer o quê é a Lei 14/2015, e o registo é feito antes de começar a atividade.</p>
<h2>Os quatro papéis</h2>
<div class="tab"><table><tr><th>Papel</th><th>Quem pode</th><th>Limites</th></tr>
<tr><td><b>Técnico responsável pelo projeto</b></td><td>Engenheiro eletrotécnico ou engenheiro técnico de energia e sistemas de potência <span class="ref">art. 19.º</span></td><td>Emite o termo de responsabilidade do projeto.</td></tr>
<tr><td><b>Técnico responsável pela execução</b></td><td>Engenheiro ou engenheiro técnico; dupla certificação do Sistema Nacional de Qualificações na área; ou quem concluiu as <b>UFCD</b> da área <span class="ref">art. 5.º</span></td><td>A título individual: só baixa tensão até <b>41,4 kVA</b>, com seguro <span class="ref">art. 4.º</span>. Dentro de uma entidade instaladora, sem ser engenheiro: até 30 kV e 250 kVA.</td></tr>
<tr><td><b>Técnico responsável pela exploração</b></td><td>Engenheiro, engenheiro técnico, dupla certificação de nível 4, ou 12.º ano + UFCD da área <span class="ref">art. 20.º</span></td><td>Sem ser engenheiro: até 30 kV e 250 kVA. Seguro obrigatório de 50 000 €.</td></tr>
<tr><td><b>Entidade instaladora (EI)</b></td><td>Empresa ou empresário em nome individual com título do IMPIC <span class="ref">art. 4.º</span></td><td>Tem de ter no quadro um técnico responsável pela execução.</td></tr></table></div>
<h2>Registo antes de começar</h2>
<p>Os técnicos responsáveis (projeto, execução e exploração) e as entidades instaladoras têm de se registar no <b>SRIESP</b> antes de iniciar a atividade <span class="ref">Lei 14/2015, art. 2.º, n.º 6</span>. Os engenheiros apresentam o documento da Ordem; os outros técnicos apresentam o <b>cartão emitido pela DGEG</b>; as EI apresentam a permissão do IMPIC e o seguro.</p>
<p>Segundo a DGEG, o pedido de reconhecimento como técnico responsável pode ser feito por email para a divisão da DGEG da sua área de residência, com os documentos das habilitações. A DGEG publica no seu site a lista dos técnicos registados.</p>
<div class="caixa"><b class="t">E se a formação foi no Brasil?</b>A lei trata do reconhecimento de qualificações de outros países da UE e do EEE <span class="ref">art. 3.º</span>. Para formação de fora da UE, como a brasileira, não há um procedimento próprio: confirme o seu caso diretamente com a DGEG. Para quem não é engenheiro, a via prevista na lei são as <b>UFCD da área das instalações elétricas</b>, dadas por entidades formadoras certificadas <span class="ref">arts. 5.º e 21.º</span>.</div>
<div class="caixa erro"><b class="t">Erro comum</b>Fazer a instalação e pedir a outra pessoa para "assinar". Quem assina a declaração responde pela obra: o registo existe exatamente para isso.</div>"""),

("disjuntor-curva-b-c-d-diferencial-tipo-ac-a-f-b",
 "Disjuntor curva B, C ou D e diferencial tipo AC, A, F ou B: qual usar",
 "A curva diz quando o disjuntor dispara no curto-circuito; o tipo diz que correntes de defeito o diferencial vê. As tabelas, as regras da RTIEBT para habitações e o tipo mínimo nos carregadores de carros elétricos.",
 """<h1>Disjuntor curva B, C ou D e diferencial tipo AC, A, F ou B</h1>
<p class="lead">Dois aparelhos, duas perguntas diferentes. O <b>disjuntor</b> protege o cabo contra sobrecargas e curtos-circuitos; a curva diz a partir de quantas vezes a corrente nominal ele dispara na hora. O <b>diferencial</b> protege as pessoas; o tipo diz que formas de corrente de defeito ele consegue detetar.</p>
<h2>As curvas dos disjuntores</h2>
<div class="tab"><table><tr><th>Curva</th><th>Disparo magnético</th><th>Uso típico</th></tr>
<tr><td><b>B</b></td><td>3 a 5 × In</td><td>Iluminação e cargas sem picos de arranque</td></tr>
<tr><td><b>C</b></td><td>5 a 10 × In</td><td>Uso geral e pequenos motores</td></tr>
<tr><td><b>D</b></td><td>10 a 20 × In</td><td>Cargas com forte corrente de arranque (transformadores, motores)</td></tr></table></div>
<h2>Os tipos de diferencial</h2>
<p>Cada tipo deteta tudo o que o anterior deteta, e mais alguma coisa:</p>
<div class="tab"><table><tr><th>Tipo</th><th>Deteta</th><th>Onde se usa</th></tr>
<tr><td><b>AC</b></td><td>Correntes de defeito alternadas sinusoidais</td><td>Cargas convencionais, sem eletrónica</td></tr>
<tr><td><b>A</b></td><td>As do AC e ainda contínuas pulsantes</td><td>Cargas eletrónicas monofásicas; <b>mínimo</b> nos pontos de carregamento de carros elétricos <span class="ref">RTIEBT 722</span></td></tr>
<tr><td><b>F</b></td><td>As do A e ainda correntes residuais compostas</td><td>Equipamentos com variador de frequência monofásico</td></tr>
<tr><td><b>B</b></td><td>As do F e ainda contínuas lisas</td><td>Cargas trifásicas com possível componente contínua (ex.: carregador trifásico de VE)</td></tr></table></div>
<h2>O que a RTIEBT exige numa habitação</h2>
<ul><li>Sobrecargas e curtos-circuitos: <b>disjuntores</b>. Fusíveis só em casos específicos, como canalizações que alimentam outros quadros <span class="ref">801.5.5.1</span>.</li>
<li>Contactos indiretos: <b>sempre diferenciais</b>, qualquer que seja o esquema de terra <span class="ref">801.5.9</span>. Ou o disjuntor de entrada é diferencial, ou todos os circuitos ficam protegidos por diferenciais e o troço até eles é de classe II.</li>
<li>Proteção contra incêndio: pode ser feita pelos próprios diferenciais, desde que tenham IΔn ≤ <b>500 mA</b> <span class="ref">801.5.4.1</span>.</li>
<li>Com disjuntor de entrada diferencial, a resistência global de terra tem de ser <b>inferior a 100 Ω</b> <span class="ref">801.5.6.1</span>.</li></ul>
<div class="caixa erro"><b class="t">Erro comum</b>Pôr um diferencial tipo AC no circuito do carregador do carro elétrico. A RTIEBT 722 pede no mínimo o tipo A, e o tipo B nos casos trifásicos com carga desconhecida.</div>"""),

("cores-fios-terra-esquema-tt-portugal",
 "Cores dos fios em Portugal e a terra no esquema TT (RA × Ia ≤ 50 V)",
 "Fase castanha, preta ou cinzenta, neutro azul e terra verde-amarela: o código harmonizado que a RTIEBT segue. E a conta da terra no esquema TT, com o limite de 100 Ω nas habitações.",
 """<h1>Cores dos fios em Portugal e a terra no esquema TT</h1>
<p class="lead">Quem chega do Brasil encontra em Portugal um código de cores fixo e uma terra que é quase sempre do tipo TT. Duas regras simples que aparecem em todas as inspeções.</p>
<h2>As cores dos condutores</h2>
<div class="tab"><table><tr><th>Condutor</th><th>Cor (código harmonizado HD 308)</th></tr>
<tr><td>Fase</td><td><b>Castanho, preto ou cinzento</b></td></tr>
<tr><td>Neutro</td><td><b>Azul (claro)</b></td></tr>
<tr><td>Proteção (PE, "terra")</td><td><b>Verde-amarelo</b></td></tr></table></div>
<p>As RTIEBT remetem a identificação do neutro e do condutor de proteção para a norma IEC 60446, hoje integrada na IEC/EN 60445 <span class="ref">RTIEBT 514.3.1</span>. Os condutores PEN isolados são verde-amarelos em todo o comprimento, com marcas azul-claras nas pontas <span class="ref">514.3.2</span>.</p>
<div class="caixa erro"><b class="t">Proibido</b>Usar o verde-amarelo para outra coisa que não seja proteção. Nem numa terra só funcional ("terra sem ruído") ele pode ser usado.</div>
<h2>A terra no esquema TT</h2>
<p>No esquema TT a regra fundamental é <b>RA × Ia ≤ 50 V</b> <span class="ref">RTIEBT 413.1.4.2</span>:</p>
<ul><li><b>RA</b> é a soma da resistência do elétrodo de terra com a dos condutores de proteção das massas, em ohms;</li>
<li><b>Ia</b> é a corrente que garante o corte automático; num diferencial, é a corrente diferencial estipulada IΔn.</li></ul>
<p>No TT a proteção deve ser feita de preferência por diferenciais, e podem usar-se diferenciais do tipo S (seletivos) a montante dos de tipo geral <span class="ref">413.1.4.4</span>.</p>
<div class="caixa"><b class="t">Exemplo</b>Com um diferencial de 300 mA: RA ≤ 50 / 0,3 ≈ <b>167 Ω</b>. Com 30 mA a fórmula deixaria ir até 1667 Ω. Mas numa habitação com disjuntor de entrada diferencial, a resistência global de terra tem de ser <b>inferior a 100 Ω</b> <span class="ref">801.5.6.1</span>: é este o valor que conta na prática.</div>"""),

("protecao-diferencial-habitacao-disjuntor-entrada",
 "Diferencial na habitação: disjuntor de entrada diferencial ou um diferencial por circuito? (RTIEBT 801.5.9)",
 "Nas habitações o corte automático é sempre feito por diferenciais. As duas formas de o garantir, o troço em classe II, o TN-S, os 500 mA contra incêndio e quando pôr descarregador de sobretensões.",
 """<h1>Diferencial na habitação: no disjuntor de entrada ou em cada circuito?</h1>
<p class="lead">No Brasil o DR ainda aparece "só nas áreas molhadas" em muitas obras. Em Portugal a regra das habitações é clara: qualquer que seja o esquema de terra, o corte automático contra contactos indiretos é feito por <b>dispositivos diferenciais</b> <span class="ref">RTIEBT 801.5.9</span>.</p>
<h2>As duas formas de cumprir</h2>
<div class="tab"><table><tr><th>Solução</th><th>O que exige</th></tr>
<tr><td><b>Disjuntor de entrada com função diferencial</b></td><td>Pode garantir sozinho a proteção contra contactos indiretos de toda a casa.</td></tr>
<tr><td><b>Disjuntor de entrada sem diferencial</b></td><td>Todos os circuitos (um a um ou em grupos) ficam protegidos por diferenciais, e o troço entre o disjuntor de entrada e os diferenciais tem de ser de <b>classe II</b> de isolamento.</td></tr></table></div>
<p>Fonte: <span class="ref">RTIEBT 801.5.9</span>. A proteção contra sobrecargas e curtos-circuitos é feita por <b>disjuntores</b>; fusíveis só em canalizações que alimentem outros quadros, um único aparelho de potência elevada ou equipamentos de sinalização e medição <span class="ref">801.5.5.1</span>.</p>
<div class="caixa erro"><b class="t">Erro comum</b>Montar o diferencial geral no quadro, mas deixar o cabo entre o disjuntor de entrada e esse diferencial com bainha simples, dentro de uma caixa metálica ligada à terra. Se o disjuntor de entrada não for diferencial, esse troço tem de ser de classe II.</div>
<h2>E a terra?</h2>
<p>Com disjuntor de entrada diferencial e alimentação pela rede de baixa tensão, a resistência global de terra das massas tem de ser <b>inferior a 100 Ω</b>. Se não for possível, usam-se diferenciais com corrente estipulada adequada ao valor real da terra, contando com as variações ao longo do ano <span class="ref">801.5.6.1</span>.</p>
<p>Se a habitação estiver em esquema TN, tem de ser <b>TN-S</b>, com proteção por diferenciais, e o neutro liga-se à ligação equipotencial principal a montante dos diferenciais <span class="ref">801.5.2.1</span>.</p>
<h2>Incêndio: 500 mA chegam</h2>
<p>A proteção contra os riscos de incêndio pode ser feita pelos mesmos diferenciais da proteção contra contactos indiretos, desde que tenham <b>IΔn ≤ 500 mA</b> <span class="ref">801.5.4.1</span>.</p>
<h2>Sobretensões: quando a rede é aérea</h2>
<p>Se a casa é alimentada por uma rede aérea de baixa tensão (condutores nus ou "torçadas"), recomenda-se proteção contra sobretensões de origem atmosférica na origem da instalação <span class="ref">801.5.10</span>.</p>
<div class="caixa"><b class="t">Para a obra</b>O quadro fica num local de fácil acesso, com os aparelhos acessíveis a partir do chão <span class="ref">801.5.11</span>, e o dispositivo geral de comando e proteção pode servir de corte de emergência se estiver dentro da habitação <span class="ref">801.5.7</span>. Para escolher o tipo de diferencial (AC, A, F ou B) há um <a href="disjuntor-curva-b-c-d-diferencial-tipo-ac-a-f-b.html">artigo próprio</a>.</div>"""),

("paineis-solares-casa-comunicacao-previa-upac",
 "Painéis solares em casa: isenção, comunicação prévia ou registo? (DL 15/2022, 2026)",
 "Desde 28/08/2026: até 800 W sem injeção está isento, até 30 kW basta a comunicação prévia, acima disso registo e certificado. Quem pode instalar e o que muda num prédio.",
 """<h1>Painéis solares em casa: que procedimento se aplica em 2026</h1>
<p class="lead">As instalações de painéis para consumo próprio chamam-se <b>UPAC</b> (Unidade de Produção para Autoconsumo) e são reguladas pelo Decreto-Lei 15/2022. O diploma foi alterado pelo <b>DL 130/2026</b>, em vigor desde <b>28 de agosto de 2026</b>, e os escalões mudaram.</p>
<h2>A tabela que interessa</h2>
<div class="tab"><table><tr><th>Potência instalada da UPAC</th><th>Procedimento</th></tr>
<tr><td>Até <b>800 W</b>, sem injeção de excedentes na rede</td><td>Isento de controlo prévio</td></tr>
<tr><td>Até <b>30 kW</b></td><td><b>Comunicação prévia</b></td></tr>
<tr><td>Mais de 30 kW e até 1 MW</td><td>Registo prévio e certificado de exploração</td></tr>
<tr><td>Mais de 1 MW</td><td>Licença de produção e licença de exploração</td></tr></table></div>
<p>Fonte: <span class="ref">DL 15/2022, art. 11.º (redação do DL 130/2026)</span>. As baterias seguem regras próprias: registo e certificado até 1 MW, licença acima disso.</p>
<div class="caixa erro"><b class="t">Cuidado com a informação antiga</b>Na versão de 2022 o limite da isenção era <b>700 W</b> e a comunicação prévia ia de 700 W a 30 kW. Muitas páginas e cursos ainda mostram estes valores.</div>
<h2>Quem pode instalar</h2>
<p>Acima de <b>800 W</b>, a UPAC tem de ser executada por uma <b>entidade instaladora</b> ou por um <b>técnico responsável pela execução</b> (Lei 14/2015 e DL 96/2017). Quem instala também tem de garantir que a UPAC ficou isenta, comunicada, registada ou licenciada, conforme o caso.</p>
<h2>Num prédio</h2>
<p>Se os painéis vão para uma parte comum (por exemplo, a cobertura), a administração do condomínio ou o proprietário podem opor-se nos <b>20 dias</b> seguintes à receção da comunicação prévia, nos casos previstos no diploma.</p>
<h2>E as regras técnicas?</h2>
<p>As RTIEBT de 2006 não têm uma secção própria para fotovoltaico. Na prática aplicam-se as regras gerais das RTIEBT, a norma de instalações fotovoltaicas <b>HD 60364-7-712</b> e as exigências do operador de rede. Documentação, ensaios e inspeção de sistemas ligados à rede: série <b>EN 62446</b>.</p>
<p>Os kits de varanda que ligam a uma tomada têm um <a href="kit-solar-varanda-800w.html">artigo próprio</a>.</p>"""),

("estabelecimentos-recebendo-publico-categorias-erp",
 "Estabelecimentos que recebem público: as 5 categorias da RTIEBT pela lotação (801.2)",
 "Loja, restaurante, escola ou ginásio: a categoria do ERP sai da lotação, de N ≤ 50 (5.ª) a mais de 1000 pessoas (1.ª). A regra dos circuitos separados e o que a categoria decide no DL 96/2017.",
 """<h1>Estabelecimentos que recebem público: as categorias da RTIEBT</h1>
<p class="lead">Quem faz a instalação de uma loja, de um café ou de uma escola entra na secção <b>801.2</b> das RTIEBT: os estabelecimentos recebendo público (ERP). O primeiro passo é saber a categoria, e a categoria sai da <b>lotação</b>.</p>
<h2>As 5 categorias</h2>
<div class="tab"><table><tr><th>Categoria</th><th>Lotação (N pessoas)</th></tr>
<tr><td><b>1.ª</b></td><td>N &gt; 1000</td></tr>
<tr><td><b>2.ª</b></td><td>500 &lt; N ≤ 1000</td></tr>
<tr><td><b>3.ª</b></td><td>200 &lt; N ≤ 500</td></tr>
<tr><td><b>4.ª</b></td><td>50 &lt; N ≤ 200</td></tr>
<tr><td><b>5.ª</b></td><td>N ≤ 50</td></tr></table></div>
<p>Fonte: <span class="ref">RTIEBT 801.2.0</span>. A lotação inclui o público e <b>todas as outras pessoas</b> que possam estar nos locais, acessíveis ou não ao público (funcionários incluídos).</p>
<div class="caixa"><b class="t">Vários edifícios ou vários usos</b>Se um ERP tiver vários edifícios, ou se o mesmo edifício tiver vários tipos de ERP, a lotação conta-se como se fosse um único estabelecimento.</div>
<h2>A regra comum a todos os ERP</h2>
<p>Os circuitos dos locais <b>não acessíveis ao público</b> (armazém, escritório, cozinha) são comandados e protegidos por dispositivos <b>independentes</b> dos que protegem os locais acessíveis ao público <span class="ref">801.2.1.1.1</span>. Há exceções para aquecimento, ventilação e ar condicionado e para a iluminação normal dos ERP de 4.ª e 5.ª categoria.</p>
<h2>Que tipos de ERP têm regras próprias</h2>
<p>A secção 801.2 tem regras para edifícios administrativos, escolares, hospitalares, empreendimentos turísticos, comércio, recintos de espetáculos, parques de estacionamento cobertos e locais de culto.</p>
<h2>O que a categoria decide no DL 96/2017</h2>
<p>A categoria do ERP também decide se a instalação precisa de <b>técnico responsável pela exploração</b> ou de <b>inspeção periódica</b>. O enquadramento geral (declaração, inspeção ou projeto) está no artigo sobre o <a href="quando-e-preciso-inspecao-projeto.html">DL 96/2017</a>.</p>"""),
]

# Artigos de pladur: valores do e-book "Paredes e Tetos em Gesso Cartonado" (09-ebook-pladur),
# conferidos no manual técnico Gyptec (3.ª ed.) e na RTIEBT a 09/12/2026.
ARTIGOS_GESSO = [
("altura-maxima-parede-pladur",
 "Altura máxima de uma parede de pladur: montante 48, 70 ou 90?",
 "Com uma placa por face, o montante 48 a 600 mm só chega a 2,60 m. A tabela das alturas máximas por montante, afastamento e número de placas, com o exemplo de um pé-direito de 2,70 m.",
 """<h1>Altura máxima de uma parede de pladur: montante 48, 70 ou 90?</h1>
<p class="lead">Uma divisória em gesso cartonado não pode ser mais alta do que a estrutura aguenta sem fletir. A altura máxima depende de três escolhas: a largura do montante, a distância entre montantes e o número de placas em cada face.</p>
<h2>400 ou 600 mm entre montantes?</h2>
<p>Os montantes ficam a <b>400 mm</b> ou a <b>600 mm</b> entre eixos. Os 600 mm só valem em ambiente seco. Em cozinhas e casas de banho (humidade média ou elevada) o máximo é 400 mm <span class="ref">Gyptec p. 28</span>, e para levar azulejo também se aconselham 400 mm <span class="ref">Gyptec p. 122</span>.</p>
<h2>A tabela das alturas máximas</h2>
<div class="tab"><table><tr><th>Montante</th><th>Afastamento</th><th>1 placa por face</th><th>2 placas por face</th></tr>
<tr><td>48</td><td>600 mm</td><td><b>2,60 m</b></td><td>3,00 m</td></tr>
<tr><td>48</td><td>400 mm</td><td><b>2,80 m</b></td><td>3,30 m</td></tr>
<tr><td>70</td><td>600 mm</td><td><b>3,20 m</b></td><td>3,85 m</td></tr>
<tr><td>70</td><td>400 mm</td><td><b>3,55 m</b></td><td>4,25 m</td></tr>
<tr><td>90</td><td>600 mm</td><td><b>3,75 m</b></td><td>4,45 m</td></tr>
<tr><td>90</td><td>400 mm</td><td><b>4,10 m</b></td><td>4,95 m</td></tr></table></div>
<p>Divisórias de estrutura simples. "1 placa por face" = 12,5 a menos de 18 mm; "2 placas por face" = 25 a menos de 30,5 mm. Fonte: <span class="ref">Gyptec, tabela 15, p. 32</span>. Com montantes em H os valores sobem (por exemplo, 48 a 600 mm com uma placa passa a 2,95 m).</p>
<div class="caixa"><b class="t">Exemplo: pé-direito de 2,70 m</b>Uma parede de 2,70 m com uma BA13 de cada lado <b>não cabe</b> no montante 48 a 600 mm (máximo 2,60 m). Há três saídas: 48 a 400 mm (2,80 m), duas placas por face com 48 a 600 mm (3,00 m) ou montante 70 a 600 mm (3,20 m). A mais barata costuma ser o montante 70: gasta o mesmo número de montantes e placas, só o perfil é um pouco mais caro.</div>
<h2>E o comprimento?</h2>
<p>Uma parede comprida também verga. Entre dois pontos firmes, com uma placa de 12,5 mm por face, o comprimento livre não deve passar dos <b>5 m</b>; com duas placas, <b>8 m</b> <span class="ref">Gyptec, tabela 19, p. 35</span>. Numa divisória faz-se uma junta de dilatação a cada <b>15 m</b> <span class="ref">Gyptec p. 36</span>.</p>
<div class="caixa erro"><b class="t">Cuidado</b>As tabelas só valem se a parede estiver bem presa em cima e em baixo e se os perfis tiverem a inércia mínima do manual. Perfis mais finos do que o indicado baixam a altura máxima.</div>"""),

("cabos-eletricos-dentro-pladur-rtiebt",
 "Cabos elétricos dentro do pladur: o que exige a RTIEBT (521.9.5)",
 "Fio solto sem tubo dentro de uma parede de placa é uma das falhas mais fáceis de apanhar na inspeção. As regras da RTIEBT para os ocos da construção, os códigos de deficiência da DGEG e a ordem de trabalho com o montador.",
 """<h1>Cabos elétricos dentro do pladur: o que exige a RTIEBT</h1>
<p class="lead">Uma parede de placa é um <b>oco da construção</b>. É ótima para passar cabos e tubos, mas tem regras: as da RTIEBT para a instalação elétrica e as do fabricante para não estragar a parede.</p>
<h2>As regras da RTIEBT para os ocos</h2>
<ul><li>As canalizações são feitas com <b>cabos</b> (mono ou multicondutores) ou com <b>condutores isolados dentro de tubo</b>.</li>
<li>Têm de poder ser enfiadas e retiradas <b>sem abrir a parede</b>.</li>
<li>Cabos, condutores e tubos postos diretamente no oco têm de ser <b>não propagadores da chama</b>.</li>
<li>O oco tem de deixar os tubos entrar livremente.</li>
<li>Os cabos podem ir <b>sem tubo</b> se a menor dimensão do oco tiver pelo menos <b>20 mm</b> em todo o comprimento e se os cabos não ocuparem mais de <b>1/4</b> da secção do oco.</li></ul>
<p>Fonte: <span class="ref">RTIEBT 521.9.5</span>. Para as secções, os ocos da construção são os modos de instalação 21 a 23 do <span class="ref">quadro 52H</span> (métodos de referência B2 ou B).</p>
<div class="caixa erro"><b class="t">Na inspeção</b>A lista de deficiências das inspeções às instalações de tipo C (Despacho DGEG n.º 4/2018) tem códigos próprios: canalizações mal constituídas nos ocos (521.9.5.1), condutores, cabos ou tubos propagadores da chama (521.9.5.2) e ocos que não deixam os tubos entrar livremente (521.9.5.3). Fio H07V-U solto, sem tubo, dentro da parede é das falhas mais fáceis de apanhar.</div>
<h2>O que diz o fabricante da placa</h2>
<ul><li>Marcar as caixas na implantação, para não ter de cortar perfis. Se for mesmo preciso, pôr perfis de reforço <span class="ref">Gyptec p. 58</span>.</li>
<li>Montar os montantes com os furos de passagem à mesma altura: é por eles que os tubos passam na horizontal <span class="ref">Gyptec p. 68</span>.</li>
<li>Caixas nas duas faces <b>desfasadas</b>, nunca costas com costas (mau para o som e para o fogo) <span class="ref">Gyptec pp. 58–59</span>.</li>
<li>Nos tetos, luminárias até 3 kg vão à placa, de 3 a 10 kg aos perfis e acima de 10 kg à laje <span class="ref">Gyptec p. 127</span>.</li></ul>
<h2>A ordem de trabalho certa</h2>
<ol><li><b>Montador:</b> raias, montantes (furos alinhados) e as placas de uma face.</li>
<li><b>Eletricista:</b> tubos, caixas de derivação e ramais em espera. Fotografe a parede aberta com uma fita métrica à vista.</li>
<li><b>Montador:</b> isolamento e fecho da segunda face <span class="ref">Gyptec p. 72</span>.</li>
<li><b>Eletricista:</b> furos das caixas com serra de copo e caixas próprias para paredes ocas, com garras.</li></ol>
<p>As regras da parte elétrica (secções, proteções, casas de banho, ensaios) estão no outro guia do mesmo autor, <a href="index.html">Instalações Elétricas em Portugal</a>.</p>"""),

("preco-parede-pladur-m2-portugal",
 "Quanto custa uma parede de pladur por m² em Portugal (2026)",
 "Mediana de 29,40 €/m² para uma divisória pronta a pintar e 28,75 €/m² para teto falso, segundo 10 fontes portuguesas. Com o exemplo de uma parede de 4 × 2,50 m e a regra do IVA a 6 %.",
 """<h1>Quanto custa uma parede de pladur por m² em Portugal</h1>
<p class="lead">Recolhi os preços por m² publicados em 10 fontes públicas portuguesas (plataformas de orçamentos, geradores de preços, guias e empresas) a 6 de dezembro de 2026. Quando a fonte dá um intervalo, conta o ponto médio.</p>
<div class="tab"><table><tr><th>Trabalho</th><th>Valores encontrados</th><th>Mediana</th></tr>
<tr><td>Divisória simples, material + mão de obra, pronta a pintar</td><td>17 a 34,40 €/m² (7 fontes)</td><td><b>29,40 €/m²</b></td></tr>
<tr><td>Teto falso contínuo, material + mão de obra</td><td>18,13 a 45 €/m² (6 fontes)</td><td><b>28,75 €/m²</b></td></tr>
<tr><td>Só mão de obra, parede</td><td>11 a 16,24 €/m² (5 fontes)</td><td><b>14 €/m²</b></td></tr>
<tr><td>Só mão de obra, teto</td><td>8,46 a 11 €/m² (2 fontes)</td><td><b>9,73 €/m²</b></td></tr>
<tr><td>Pintura (primário + 2 demãos)</td><td>7,50 a 15 €/m² (2 fontes)</td><td><b>11,25 €/m²</b></td></tr></table></div>
<p>A maioria das fontes não diz se o valor inclui IVA. Use estes números como referência e ajuste à zona, ao acesso e à quantidade de obra.</p>
<h2>Exemplo: divisória de 4,00 × 2,50 m</h2>
<p>Montante 48 a 600 mm, uma BA13 por face e lã mineral. A altura máxima desta solução é 2,60 m, por isso cumpre. São <b>10 m²</b> de parede (mede-se uma vez, mesmo tendo duas faces).</p>
<ul><li>Parede: 10 m² × 29,40 € = <b>294 €</b></li>
<li>Lã mineral: 10 m² × cerca de 4 € = <b>40 €</b></li>
<li>Pintura das duas faces, se o cliente quiser: 20 m² × 11,25 € = <b>225 €</b></li></ul>
<p>Total de referência: <b>cerca de 560 €</b>.</p>
<h2>IVA a 6 % ou 23 %?</h2>
<p>Em empreitadas de remodelação, reparação ou conservação de casas de habitação, a taxa pode ser de <b>6 %</b> <span class="ref">CIVA, Lista I, verba 2.27</span>. Os materiais só beneficiam dos 6 % se não passarem de <b>20 %</b> do valor global do trabalho; acima disso, os materiais pagam 23 %. Obra nova, comércio e serviços pagam 23 %. Confirme sempre com o seu contabilista.</p>
<div class="caixa"><b class="t">O que escrever no orçamento</b>O sistema (ex.: "divisória 48/600, 1 × BA13 por face, lã mineral 40 mm"), o acabamento (Q2 ou Q4), o que inclui e o que não inclui (pintura, rodapés, eletricidade), a regra dos vãos, o prazo e a taxa de IVA. Um orçamento claro vende mais do que um preço baixo.</div>"""),

("placa-hidrofuga-h1-h2-h3-tipos-de-placa",
 "Placa hidrófuga H1, H2 ou H3? Os tipos de placa de pladur (EN 520)",
 "A placa verde não é toda igual: H1 absorve no máximo 5 % de água, H3 até 25 %. Os tipos A, H, F, D, I e R da EN 520 e qual usar em casas de banho e cozinhas.",
 """<h1>Placa hidrófuga H1, H2 ou H3? Os tipos de placa de pladur</h1>
<p class="lead">Na loja todas parecem iguais, mas cada placa de gesso cartonado tem letras impressas que dizem para que serve. As letras vêm da norma europeia <b>EN 520</b>, e a escolha errada numa casa de banho sai cara.</p>
<h2>As letras da EN 520</h2>
<div class="tab"><table><tr><th>Letra</th><th>Nome comum</th><th>Onde se usa</th></tr>
<tr><td><b>A</b></td><td>Standard (a "branca")</td><td>Divisórias, forras, tetos falsos e sancas em zonas secas</td></tr>
<tr><td><b>H</b> (H1, H2, H3)</td><td>Hidrófuga (normalmente verde)</td><td>Cozinhas e casas de banho; pode levar azulejo</td></tr>
<tr><td><b>F</b></td><td>Resistente ao fogo (normalmente rosa ou vermelha)</td><td>Onde é preciso resistência ao fogo; tem fibra de vidro</td></tr>
<tr><td><b>D</b></td><td>Alta dureza / densidade controlada</td><td>Zonas com pancadas: escolas, hospitais, corredores</td></tr>
<tr><td><b>I</b> e <b>R</b></td><td>Dureza superficial e resistência mecânica melhoradas</td><td>Nas placas "multifunções" (ex.: D, F, H1, I, R)</td></tr></table></div>
<p>Fonte: <span class="ref">Gyptec pp. 10–12</span>. As cores são só uma ajuda e mudam de marca para marca: confirme sempre a letra impressa na placa.</p>
<h2>H1, H2 e H3: a hidrófuga não é toda igual</h2>
<div class="tab"><table><tr><th>Classe</th><th>Absorção total de água</th><th>Absorção superficial</th></tr>
<tr><td><b>H1</b></td><td>≤ 5 %</td><td>≤ 180 g/m²</td></tr>
<tr><td><b>H2</b></td><td>≤ 10 %</td><td>≤ 220 g/m²</td></tr>
<tr><td><b>H3</b></td><td>≤ 25 %</td><td>≤ 300 g/m²</td></tr></table></div>
<p>Fonte: <span class="ref">Gyptec p. 11</span>, ensaio da EN 520. Para cozinhas e casas de banho, peça <b>H1</b>, a melhor das três.</p>
<div class="caixa"><b class="t">Não esquecer</b>Em zonas húmidas os montantes ficam a no máximo <b>400 mm</b> entre eixos <span class="ref">Gyptec p. 28</span>, e a placa hidrófuga não dispensa a impermeabilização nas zonas de duche. As regras da parte elétrica da casa de banho (volumes e IP) estão num <a href="casa-de-banho-volumes-ip.html">artigo próprio</a>.</div>"""),

("como-montar-parede-pladur-passo-a-passo",
 "Como montar uma parede de pladur passo a passo (com as medidas do manual)",
 "Raias, montantes, placas e portas pela ordem certa: fixações a 600 mm, montante 10 mm mais curto, placa 10 mm acima do chão, parafusos a 250 mm e a placa em L nas portas.",
 """<h1>Como montar uma parede de pladur passo a passo</h1>
<p class="lead">A ordem é sempre a mesma: <b>implantar → raias → montantes → placas</b> <span class="ref">Gyptec p. 61</span>. Na implantação marca-se no chão e no teto o eixo da parede, as portas e as caixas das instalações, com uma tolerância de ±20 mm <span class="ref">p. 118</span>.</p>
<h2>1. Raias (os perfis do chão e do teto)</h2>
<ul><li>Banda acústica colada em todas as raias, na face que toca o suporte <span class="ref">p. 62</span>.</li>
<li>Fixações a <b>600 mm</b> no máximo (400 mm em suporte fraco), as das pontas a <b>50 mm</b> no máximo da extremidade. Peça com 500 mm ou mais: pelo menos 3 fixações <span class="ref">pp. 62–63</span>.</li>
<li>Raia de baixo sobre laje de betão: película de polietileno por baixo; em cozinhas e casas de banho a película sobe 20 mm acima do revestimento final <span class="ref">p. 61</span>.</li>
<li>Raias seguidas encostam topo a topo, <b>nunca sobrepostas</b> <span class="ref">p. 64</span>.</li>
<li>Na porta, a raia de baixo pára e dobra a 90° com uma aba de <b>150 mm</b> ou mais <span class="ref">p. 64</span>.</li></ul>
<h2>2. Montantes</h2>
<ul><li>Comprimento = altura livre entre chão e teto <b>− 10 mm</b> <span class="ref">p. 65</span>.</li>
<li>Os montantes intermédios entram de lado e rodam para a posição. <b>Não se aparafusam às raias</b>: ficam soltos para a parede poder trabalhar. Só se fixam nas portas, nos cruzamentos e nas zonas de cargas <span class="ref">p. 66</span>.</li>
<li>Afastamento de 400 ou 600 mm, todos virados para o mesmo lado, com os furos de passagem à mesma altura <span class="ref">pp. 67–68</span>.</li>
<li>Emendas com sobreposição mínima de 240 mm (montante 48), 350 mm (70) ou 450 mm (90), desfasadas entre montantes vizinhos <span class="ref">p. 65</span>.</li></ul>
<h2>3. Portas e janelas</h2>
<p>Por cima da porta, um pedaço de raia com as pontas dobradas a 90° (abas de ≥150 mm), aparafusado aos montantes da porta. Acrescentam-se pedaços de montante por cima do vão, na posição da modulação, para as juntas das placas terem onde apoiar <span class="ref">pp. 70–71</span>.</p>
<h2>4. Placas</h2>
<ul><li>Fecha-se <b>uma face</b>, passam-se as instalações, os reforços e o isolamento, e só depois se fecha a outra <span class="ref">p. 72</span>.</li>
<li>Placas na vertical, encostadas ao teto e <b>10 mm acima do chão</b>; cada junta vertical cai em cima de um montante <span class="ref">p. 72</span>.</li>
<li>Juntas desfasadas entre as duas faces; juntas de topo desfasadas pelo menos 400 mm e nenhum pedaço com menos de 350 mm <span class="ref">pp. 57, 73</span>.</li>
<li>Parafusos PM a <b>250 mm</b> no máximo, a 10 mm do bordo comprido e 15 mm do bordo cortado, com a cabeça só embebida <span class="ref">pp. 55–56, 73–74</span>.</li>
<li>Nas portas, as placas contornam o vão em <b>L</b> ("bandeira"), com a junta a 200 mm ou mais do canto <span class="ref">p. 75</span>.</li></ul>
<div class="caixa erro"><b class="t">As 3 falhas que dão fissuras</b>Montantes intermédios aparafusados às raias, juntas alinhadas com o canto da porta e placa a tocar no chão. Todas evitáveis com as regras acima.</div>
<p>Antes de escolher o montante, confirme a <a href="altura-maxima-parede-pladur.html">altura máxima</a> da parede.</p>"""),

("teto-falso-pladur-distancia-perfis-suspensoes",
 "Teto falso em pladur: distância entre perfis, suspensões e parafusos (Gyptec)",
 "No teto, a BA13 vai a 500 mm entre perfis, não a 600. A tabela por ambiente e espessura, as suspensões a 1000 ou 750 mm, os parafusos a 200 mm e a montagem passo a passo.",
 """<h1>Teto falso em pladur: distância entre perfis e suspensões</h1>
<p class="lead">Um teto mal modulado não cai no primeiro dia: começa a fletir entre perfis e as juntas abrem meses depois. As distâncias certas estão no manual técnico do fabricante.</p>
<h2>Direto ou suspenso?</h2>
<p><b>Direto</b>: os perfis fixam-se à laje, e só serve se a laje tiver irregularidades inferiores a 10 mm. <b>Suspenso</b>: os perfis ficam pendurados por pendurais e suspensões, numa fiada (estrutura simples) ou em duas fiadas cruzadas (estrutura composta) <span class="ref">Gyptec pp. 44–45, 98</span>.</p>
<h2>Distância máxima entre perfis</h2>
<div class="tab"><table><tr><th>Ambiente</th><th>Placas</th><th>Distância máxima</th></tr>
<tr><td>Seco</td><td>12,5 mm</td><td><b>500 mm</b></td></tr>
<tr><td>Seco</td><td>15 mm ou mais</td><td><b>550 mm</b></td></tr>
<tr><td>Húmido (cozinha, casa de banho)</td><td>1 × H1 de 15 mm ou mais</td><td><b>400 mm</b></td></tr>
<tr><td>Húmido</td><td>2 × H1 de 12,5 mm</td><td><b>400 mm</b></td></tr>
<tr><td>Húmido</td><td>2 × H1 de 15 mm</td><td><b>550 mm</b></td></tr></table></div>
<p>Com as placas atravessadas aos perfis. Fonte: <span class="ref">Gyptec, tabela 27, p. 45</span>. Placas no mesmo sentido dos perfis só em ambiente seco e com perfis a 300 mm <span class="ref">p. 46</span>.</p>
<div class="caixa erro"><b class="t">Os 600 mm das paredes não servem no teto</b>É comum ver tetos de BA13 montados a 600 mm. Fica fora do manual: com o tempo a placa flete e as juntas abrem.</div>
<h2>Suspensões</h2>
<div class="tab"><table><tr><th>Peso do teto</th><th>Estrutura simples</th><th>Estrutura composta</th></tr>
<tr><td>15 a 30 kg/m² (1 placa ou 2 × 12,5)</td><td><b>1000 mm</b></td><td>750 mm</td></tr>
<tr><td>30 a 50 kg/m² (2 × 15 mm ou mais)</td><td><b>750 mm</b></td><td>600 mm</td></tr></table></div>
<p>Cada suspensão conta no máximo 25 kg. No peso entra o teto mais cerca de 10 kg/m² para luminárias e pequenas cargas. A caixa de ar não deve passar de <b>2,0 m</b> <span class="ref">Gyptec pp. 47–48</span>.</p>
<h2>Montagem passo a passo</h2>
<ol><li>Marcar a linha do teto em todas as paredes e a posição dos perfis na laje.</li>
<li>Pendurais com a primeira fiada a 100 mm no máximo da parede paralela aos perfis <span class="ref">pp. 102–103</span>.</li>
<li>Perfil perimetral com banda acústica, fixações a 600 mm <span class="ref">pp. 103–104</span>.</li>
<li>Perfis portantes nivelados, apoiados no perimetral mas <b>não aparafusados</b> a ele, com a ponta a 8–10 mm da parede; emendas desfasadas pelo menos 500 mm <span class="ref">pp. 104–105</span>.</li>
<li>Placas atravessadas, aparafusadas do centro para as pontas, com parafusos PM a <b>200 mm</b> no máximo <span class="ref">p. 106</span>.</li></ol>
<p>Teto acabado: desvio máximo de 3 por mil e 2 cm em relação ao plano de referência <span class="ref">p. 119</span>. Luminárias: até 3 kg na placa, de 3 a 10 kg nos perfis, acima de 10 kg na laje (ver o artigo dos <a href="cabos-eletricos-dentro-pladur-rtiebt.html">cabos dentro do pladur</a>).</p>"""),

("juntas-pladur-niveis-acabamento-q1-q2-q3-q4",
 "Juntas do pladur e níveis de acabamento Q1, Q2, Q3 e Q4: qual pedir?",
 "Q2 é o standard e o nível por defeito; Q4 é o barramento de toda a superfície. O que se faz em cada nível, a ordem do tratamento de juntas e as tolerâncias que se podem medir.",
 """<h1>Juntas do pladur: níveis de acabamento Q1 a Q4</h1>
<p class="lead">Metade das discussões no fim de uma obra de pladur é sobre o acabamento. A forma de as evitar é combinar o <b>nível de acabamento</b> antes do orçamento. Se ninguém disser nada, o nível por defeito é o <b>Q2</b> <span class="ref">Gyptec p. 120</span>.</p>
<h2>Os 4 níveis</h2>
<div class="tab"><table><tr><th>Nível</th><th>O que se faz</th><th>Para que acabamento</th></tr>
<tr><td><b>Q1</b></td><td>Uma demão nas juntas com a fita e tapar os parafusos. Admite marcas.</td><td>Sem exigência decorativa (ex.: para levar azulejo)</td></tr>
<tr><td><b>Q2</b></td><td>Q1 + segunda demão mais larga, sem marcas de ferramenta.</td><td>Tinta mate, papel com relevo. <b>O standard.</b></td></tr>
<tr><td><b>Q3</b></td><td>Q2 + terceira demão ainda mais larga, alisada com material fino.</td><td>Pinturas finas e mate de textura fina</td></tr>
<tr><td><b>Q4</b></td><td>Q2 + barramento de toda a superfície (camada &gt; 1 mm).</td><td>Tinta acetinada, verniz, papel vinílico, luz rasante</td></tr></table></div>
<p>Fonte: <span class="ref">Gyptec, tabela 36, p. 121</span>. Nenhum nível elimina por completo as marcas com luz rasante; diminuem quanto mais alto o nível.</p>
<div class="caixa"><b class="t">"Barrar o pladur" = Q4</b>Escreva o nível no orçamento: "acabamento Q2, pronto a pintar com tinta mate" ou "Q4, barramento integral". Evita discussões quando a luz da janela bater de lado.</div>
<h2>A ordem do tratamento de juntas</h2>
<ol><li>Juntas dos cantos (tetos e paredes).</li><li>Juntas planas dos tetos.</li><li>Juntas planas das paredes.</li><li>Cantoneiras de esquina.</li><li>Demãos de acabamento, pela mesma ordem <span class="ref">p. 112</span>.</li></ol>
<p>Antes de começar: temperatura de pelo menos <b>5 °C</b> e humidade relativa até <b>80 %</b>, parafusos e placas corrigidos e superfícies limpas <span class="ref">p. 112</span>. A fita de papel assenta logo sobre a primeira camada de massa; as fitas encostam umas às outras (folga até 5 mm) e <b>nunca se sobrepõem</b> <span class="ref">pp. 113–114</span>.</p>
<h2>Tolerâncias que se podem medir</h2>
<div class="tab"><table><tr><th>O quê</th><th>Como se mede</th><th>Limite</th></tr>
<tr><td>Planeza localizada</td><td>Régua de 200 mm, sobretudo nas juntas</td><td>≤ 1 mm</td></tr>
<tr><td>Planeza geral</td><td>Régua de 2 m em qualquer direção</td><td>≤ 5 mm</td></tr>
<tr><td>Implantação</td><td>Posição em relação ao projeto</td><td>± 20 mm</td></tr>
<tr><td>Horizontalidade dos tetos</td><td>Plano de referência</td><td>≤ 3 ‰ e ≤ 2 cm</td></tr></table></div>
<p>Fonte: <span class="ref">Gyptec pp. 118–119</span>. Na pintura, use tinta própria para placa de gesso; em geral nada de cal, silicatos ou tintas com pH acima de 11,5 <span class="ref">p. 122</span>.</p>"""),
]

TODOS = ARTIGOS + ARTIGOS_GESSO

INDEX = """<h1>Regras elétricas em Portugal, explicadas por um eletricista</h1>
<div class="caixa" style="border-color:#2f8a83"><b class="t">🏠 Vai remodelar a casa?</b>Faça o <a href="teste-obra-bem-feita.html"><b>teste grátis "A sua obra está bem feita?"</b></a>: 20 verificações simples no telemóvel e a lista de problemas pronta a enviar ao empreiteiro pelo WhatsApp.</div>
<div class="caixa" style="border-color:#f2a900"><b class="t">💶 Quanto custa a sua obra?</b>Use a <a href="quanto-custa-obra.html"><b>calculadora grátis de preços de remodelação</b></a>: casa de banho, cozinha, pintura, chão ou a casa toda, com material, mão de obra e IVA. Compare com o orçamento que recebeu.</div>
<p class="lead">Artigos curtos e práticos sobre a RTIEBT, o DL 96/2017, casas de banho, carregadores de carros elétricos e autoconsumo, em português do Brasil e com a referência oficial de cada regra. Para quem trabalha (ou quer trabalhar) como eletricista em Portugal.</p>
<div class="lista">{lista}</div>
{cta}
<h2>Paredes e tetos em pladur (gesso cartonado)</h2>
<p>Montagem passo a passo, alturas máximas, tetos falsos, acabamentos, cabos dentro das paredes de placa e preços por m², com a página do manual técnico de cada valor.</p>
<div class="lista">{lista_gesso}</div>
{cta_gesso}"""


AFILIADOS = "https://xereslucas.gumroad.com/affiliates"
RECOMENDAR = f"""<h1>Recomende os guias e ganhe 30 % de cada venda</h1>
<p class="lead">Tem uma página, um grupo, um canal ou um curso de eletricidade, obra ou remodelação? Partilhe os guias com o seu link pessoal e receba <b>30 % de cada venda</b> que vier dele. Não precisa de aparecer nem de vender nada pessoalmente.</p>
<h2>Quanto ganha</h2>
<div class="tab"><table><tr><th>Produto</th><th>Preço (com IVA)</th><th>A sua parte, até</th></tr>
<tr><td>Instalações Elétricas em Portugal</td><td>{"9,90 € até 31/12" if lancamento() else "14,90 €"}</td><td>{"2,80 €" if lancamento() else "4,20 €"}</td></tr>
<tr><td>Paredes e Tetos em Gesso Cartonado</td><td>{"9,90 € até 31/12" if lancamento() else "14,90 €"}</td><td>{"2,80 €" if lancamento() else "4,20 €"}</td></tr>
<tr><td>Os 2 guias</td><td>14,90 €</td><td>4,20 €</td></tr></table></div>
<p>A comissão é calculada e paga diretamente pela Gumroad (a loja onde os guias estão à venda), sobre o preço sem IVA; depois das taxas da loja o valor pode ficar um pouco abaixo.</p>
<h2>Como entrar, em 3 passos</h2>
<ol><li>Abra o <a href="{AFILIADOS}">formulário de afiliado</a>. Está em inglês: no campo <b>Promotion</b> escreva, em português, onde vai partilhar (ex.: "grupo de eletricistas no Facebook com 3000 membros").</li>
<li>Se ainda não tiver conta na Gumroad, ela pede para criar uma (é grátis).</li>
<li>Depois de aprovado, recebe por email o seu link pessoal. Cada compra feita por esse link conta para si.</li></ol>
<h2>Para quem faz sentido</h2>
<ul><li>Centros de formação e formadores de eletricidade ou de construção a seco.</li>
<li>Páginas e grupos de obra, remodelação e bricolage em Portugal.</li>
<li>Comunidades de brasileiros em Portugal.</li>
<li>Lojas de material elétrico ou de pladur que queiram dar uma ajuda aos clientes.</li></ul>
<p>Pode ver o conteúdo antes de recomendar: as <a href="{AMOSTRA}">amostras grátis</a> têm os 3 primeiros capítulos de cada guia.</p>
<p><a class="g" style="display:inline-block;background:#f2a900;color:#071f38;padding:12px 18px;border-radius:10px;font-weight:800;text-decoration:none" href="{AFILIADOS}">Quero ser afiliado</a></p>"""


def main():
    DOCS.mkdir(exist_ok=True)
    for slug, titulo, desc, corpo in TODOS:
        (DOCS / f"{slug}.html").write_text(pagina(slug, titulo, desc, corpo), encoding="utf-8")
    lista = "".join(f'<a href="{s}.html"><b>{t}</b>{d}</a>' for s, t, d, _ in ARTIGOS)
    lista_gesso = "".join(f'<a href="{s}.html"><b>{t}</b>{d}</a>' for s, t, d, _ in ARTIGOS_GESSO)
    (DOCS / "index.html").write_text(pagina(
        "index", "Instalações Elétricas em Portugal: regras explicadas para eletricistas",
        "RTIEBT, DL 96/2017, casas de banho, carregadores de carros elétricos, autoconsumo e paredes de pladur explicados em português do Brasil, com a referência oficial de cada regra.",
        INDEX.format(lista=lista, cta=cta(), lista_gesso=lista_gesso, cta_gesso=cta(True)), artigo=False), encoding="utf-8")
    (DOCS / "recomendar.html").write_text(pagina(
        "recomendar", "Recomende os guias e ganhe 30 % de cada venda",
        "Programa de afiliados dos guias Instalações Elétricas em Portugal e Paredes e Tetos em Gesso Cartonado: partilhe o seu link e receba 30 % de cada venda.",
        RECOMENDAR, artigo=False), encoding="utf-8")
    (DOCS / f"{teste_obra.SLUG}.html").write_text(teste_obra.html(BASE, CSS, CONTADOR, GRUPO), encoding="utf-8")
    (DOCS / f"{calc_obra.SLUG}.html").write_text(calc_obra.html(BASE, CSS, CONTADOR, GRUPO), encoding="utf-8")
    # Página de venda para os anúncios pagos (25/12/2026): pagamento da Gumroad por cima da página.
    (DOCS / f"{landing_rtiebt.SLUG}.html").write_text(landing_rtiebt.html(BASE, CSS, CONTADOR, GRUPO, preco, lancamento), encoding="utf-8")
    (DOCS / f"{landing_gesso.SLUG}.html").write_text(landing_gesso.html(BASE, CSS, CONTADOR, GRUPO, preco, lancamento), encoding="utf-8")
    (DOCS / f"{pagina_guias.SLUG}.html").write_text(pagina_guias.html(BASE, CONTADOR, GRUPO), encoding="utf-8")  # link da bio
    urls = [BASE] + [f"{BASE}{s}.html" for s, *_ in TODOS] + [f"{BASE}recomendar.html", f"{BASE}{teste_obra.SLUG}.html", f"{BASE}{calc_obra.SLUG}.html", f"{BASE}{landing_rtiebt.SLUG}.html", f"{BASE}{landing_gesso.SLUG}.html", f"{BASE}{pagina_guias.SLUG}.html"]
    (DOCS / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"<url><loc>{u}</loc><lastmod>{HOJE}</lastmod></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
    (DOCS / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n", encoding="utf-8")
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")
    (DOCS / f"{INDEXNOW}.txt").write_text(INDEXNOW, encoding="utf-8")  # prova de dono do site para o IndexNow (Bing e outros)
    print(f"{len(TODOS) + 6} páginas em {DOCS}")


if __name__ == "__main__":
    main()
