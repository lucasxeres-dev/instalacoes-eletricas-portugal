"""Gera o site estático (pasta docs/, publicada pelo GitHub Pages).

Correr: python construir.py
Cada valor dos artigos vem do e-book "Instalações Elétricas em Portugal" (02-ebook-normas-eletricas),
que foi conferido no texto oficial (Diário da República e EUR-Lex) a 08/12/2026.
"""
from datetime import date
from pathlib import Path

BASE = "https://lucasxeres-dev.github.io/instalacoes-eletricas-portugal/"
LOJA = "https://xereslucas.gumroad.com/l/instalacoes-eletricas-portugal"
AMOSTRA = "https://xereslucas.gumroad.com/l/amostra-gratis"
LOJA2 = "https://xereslucas.gumroad.com/l/gesso-cartonado"
AMOSTRA2 = "https://xereslucas.gumroad.com/l/amostra-gesso"
PACOTE = "https://xereslucas.gumroad.com/l/os-2-guias"
AUTOR = "Lucas Xeres"
HOJE = date.today().isoformat()
INDEXNOW = "0834a1f775c8f8b4b809ccb6bfc429e1"  # chave pública do IndexNow (não é segredo: fica no próprio site)
DOCS = Path(__file__).parent / "docs"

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
.lista a{display:block;background:#fff;padding:16px 18px;border-radius:12px;margin:12px 0;text-decoration:none;color:#1b2330;box-shadow:0 1px 3px rgba(13,59,102,.12)}
.lista a b{color:#0d3b66;font-size:18px;display:block}
.aviso{font-size:14px;color:#5a6676;border-top:1px solid #dfe6ee;padding-top:14px;margin-top:30px}
footer{text-align:center;font-size:14px;color:#5a6676;padding:20px}
@media(max-width:560px){h1{font-size:25px}.cta{flex-direction:column;align-items:flex-start}.cta img{width:90px}}
"""


def cta(gesso=False):
    if gesso:
        return f"""<div class="cta"><img src="img/livro-gesso.jpg" alt="Capa do guia Paredes e Tetos em Gesso Cartonado">
<div><h3>O guia prático do pladur em Portugal (47 páginas)</h3>
<p>Alturas máximas, montagem de divisórias, forras e tetos, zonas húmidas, cargas, cabos segundo a RTIEBT e preços por m² com um orçamento resolvido. Cada valor com a página do manual técnico.</p>
<a class="g" href="{AMOSTRA2}">Baixar 3 capítulos grátis</a><a class="s" href="{LOJA2}">Ver o guia completo · 14,90 €</a><a class="s" href="{PACOTE}">Os 2 guias · 22,35 €</a></div></div>"""
    return f"""<div class="cta"><img src="img/livro.jpg" alt="Capa do guia Instalações Elétricas em Portugal">
<div><h3>Todas as regras num só guia (60 páginas)</h3>
<p>RTIEBT, DL 96/2017, ensaios, casas de banho, carregadores de carros elétricos, autoconsumo e tabelas para a obra, em português do Brasil, com a referência exata de cada regra.</p>
<a class="g" href="{AMOSTRA}">Baixar 3 capítulos grátis</a><a class="s" href="{LOJA}">Ver o guia completo · 14,90 €</a><a class="s" href="{PACOTE}">Os 2 guias · 22,35 €</a>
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
{cta(gesso) if artigo else ''}
{'<h2>Leia também</h2><div class="lista">' + outros + '</div>' if artigo else ''}
<p class="aviso">Material de estudo, escrito por {AUTOR}, eletricista. {AVISO_GESSO if gesso else AVISO_ELETRICA}</p>
</main><footer>© 2026 {AUTOR} · <a href="{LOJA}">Guia de instalações elétricas</a> · <a href="{LOJA2}">Guia do pladur</a> · <a href="{AMOSTRA}">Amostras grátis</a> · <a href="https://xereslucas.gumroad.com/affiliates">Recomende os guias e ganhe 30 %</a></footer></body></html>"""


# (slug, título, descrição curta para a lista e para o Google, corpo HTML)
ARTIGOS = [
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
<div class="caixa erro"><b class="t">Erro comum</b>Usar 2,5 mm² no fogão "porque sempre funcionou". A RTIEBT exige no mínimo 4 mm² no circuito do fogão.</div>
<h2>E as proteções?</h2>
<p>Nas habitações a proteção contra sobrecargas e curtos-circuitos é feita por <b>disjuntores</b> <span class="ref">801.5.5.1</span>, e o corte automático contra contactos indiretos é feito sempre por <b>diferenciais</b>, qualquer que seja o esquema de terra <span class="ref">801.5.9</span>. Com disjuntor de entrada diferencial, a resistência global de terra tem de ser <b>inferior a 100 Ω</b> <span class="ref">801.5.6.1</span>.</p>"""),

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
]

TODOS = ARTIGOS + ARTIGOS_GESSO

INDEX = """<h1>Regras elétricas em Portugal, explicadas por um eletricista</h1>
<p class="lead">Artigos curtos e práticos sobre a RTIEBT, o DL 96/2017, casas de banho, carregadores de carros elétricos e autoconsumo, em português do Brasil e com a referência oficial de cada regra. Para quem trabalha (ou quer trabalhar) como eletricista em Portugal.</p>
<div class="lista">{lista}</div>
{cta}
<h2>Paredes e tetos em pladur (gesso cartonado)</h2>
<p>Alturas máximas, cabos dentro das paredes de placa e preços por m², com a página do manual técnico de cada valor.</p>
<div class="lista">{lista_gesso}</div>
{cta_gesso}"""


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
    urls = [BASE] + [f"{BASE}{s}.html" for s, *_ in TODOS]
    (DOCS / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"<url><loc>{u}</loc><lastmod>{HOJE}</lastmod></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
    (DOCS / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n", encoding="utf-8")
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")
    (DOCS / f"{INDEXNOW}.txt").write_text(INDEXNOW, encoding="utf-8")  # prova de dono do site para o IndexNow (Bing e outros)
    print(f"{len(TODOS) + 1} páginas em {DOCS}")


if __name__ == "__main__":
    main()
