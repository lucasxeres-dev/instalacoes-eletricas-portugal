"""Página do link da bio (docs/guias.html): todos os guias, cada um com MB WAY e cartão.

Pedido do Lucas a 30/12/2026: um só link fixo na bio da Página, do grupo e do YouTube.
Os preços e os links do MB WAY de janeiro trocam sozinhos no telemóvel de quem abre (31/12/2026, 23:59:59 em Lisboa),
sem ser preciso voltar a gerar o site.
"""
import landing_gesso
import landing_rtiebt

SLUG = "guias"
GUM = "https://xereslucas.gumroad.com/l/"
OBRA_MB = "https://buy.stripe.com/7sYeVf0whgyKb2Fdx9gYU08"

# (código, capa, título, para quem, produto na Gumroad, links MB WAY, preços MB WAY, preços cartão): (até 31/12, depois)
GUIAS = [
    ("eletrica", "livro-eletrica.jpg", "Instalações Elétricas em Portugal", "Para eletricistas. As regras portuguesas (RTIEBT, DL 96/2017), secções, disjuntores, casas de banho e ensaios, com a secção oficial de cada regra. PDF, 60 páginas.",
     "instalacoes-eletricas-portugal", landing_rtiebt.MBWAY, ("8,90 €", "13,90 €"), ("9,90 €", "14,90 €")),
    ("pladur", "livro-pladur.jpg", "Paredes e Tetos em Gesso Cartonado", "Para montadores de pladur. Alturas máximas, tetos, juntas, cargas e preços por m², com a página do manual de cada valor. PDF, 47 páginas.",
     "gesso-cartonado", landing_gesso.MBWAY, ("8,90 €", "13,90 €"), ("9,90 €", "14,90 €")),
    ("obra", "livro-obra.jpg", "A Minha Obra Está Bem Feita?", "Para donos de obra. 50 verificações que qualquer pessoa faz antes de pagar. PDF, 18 páginas.",
     "obra-bem-feita", (OBRA_MB, OBRA_MB), ("4,90 €", "4,90 €"), ("4,90 €", "4,90 €")),
]


def botoes(cod, produto, mb, pmb, pc):
    ref = f"?client_reference_id=bio-{cod}"
    utm = "?utm_source=bio&amp;utm_medium=link&amp;utm_campaign=guias"
    return (f'<div class="pagar"><a class="mb" data-depois="{mb[1]}{ref}" href="{mb[0]}{ref}" data-goatcounter-click="mbway: guias -> {cod}">MB WAY<b data-depois="{pmb[1]}">{pmb[0]}</b></a>'
            f'<a class="ca" href="{GUM}{produto}{utm}" data-goatcounter-click="gumroad: guias -> {cod}">Cartão<b data-depois="{pc[1]}">{pc[0]}</b></a></div>')


def html(BASE, CONTADOR, GRUPO):
    pac = landing_rtiebt.MBWAY_PACOTE
    cartoes = "".join(f'<article><img src="img/{img}" alt="Capa do guia {t}" width="92"><div><h2>{t}</h2><p>{d}</p></div>{botoes(c, g, mb, pmb, pc)}</article>'
                      for c, img, t, d, g, mb, pmb, pc in GUIAS)
    titulo = "Guias de Obra: e-books com MB WAY ou cartão"
    desc = "Os e-books dos Guias de Obra em Portugal: eletricidade, pladur e verificação de obra. Pague com MB WAY ou cartão e receba o PDF por email."
    return f"""<!doctype html><html lang="pt-PT"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{titulo}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{BASE}{SLUG}.html"><meta property="og:type" content="website"><meta property="og:title" content="{titulo}"><meta property="og:description" content="{desc}">
<meta property="og:image" content="{BASE}img/capa.jpg"><meta property="og:url" content="{BASE}{SLUG}.html"><meta name="twitter:card" content="summary_large_image">
<style>
*{{box-sizing:border-box}}body{{margin:0;font-family:Inter,system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;background:#f6f8fb;color:#1b2330;line-height:1.5;font-size:17px}}
main{{max-width:560px;margin:0 auto;padding:26px 16px 44px}}
h1{{font-size:27px;line-height:1.15;margin:0 0 6px;color:#0d3b66;letter-spacing:-.5px}}h2{{font-size:19px;line-height:1.2;margin:0 0 4px;color:#0d3b66}}p{{margin:0}}
.intro{{color:#4a5563;margin-bottom:20px}}
article{{display:grid;grid-template-columns:92px 1fr;gap:14px;background:#fff;border-radius:18px;padding:16px;margin:0 0 14px;box-shadow:0 2px 12px rgba(13,59,102,.09)}}
article img{{width:92px;border-radius:7px;box-shadow:0 5px 14px rgba(0,0,0,.24)}}article p{{font-size:15px;color:#4a5563}}
.pagar{{grid-column:1/-1;display:grid;grid-template-columns:1fr 1fr;gap:10px}}
.pagar a{{display:flex;justify-content:center;align-items:center;gap:9px;min-height:54px;border-radius:13px;text-decoration:none;font-weight:800;font-size:16.5px}}
.pagar b{{font-weight:900}}a.mb{{background:#fff;color:#c4050e;border:2.5px solid #d60510}}a.ca{{background:#f2a900;color:#071f38;border:2.5px solid #f2a900}}
.dois{{background:#0d3b66;color:#fff}}.dois h2{{color:#fff;font-size:22px}}.dois p{{color:#d6e6f6}}.dois{{display:block}}.dois .pagar{{margin-top:14px}}
.capas{{display:flex;gap:10px;float:right;margin:0 0 6px 12px}}.capas img{{width:62px}}
.nota{{font-size:15px;color:#4a5563;margin:4px 2px 24px}}.gratis{{display:grid;gap:9px;margin-top:8px}}.gratis a{{display:block;background:#fff;border-radius:13px;padding:13px 16px;color:#0d3b66;font-weight:700;text-decoration:none;box-shadow:0 1px 6px rgba(13,59,102,.08)}}
.aviso{{font-size:13.5px;color:#6b7480;margin-top:26px}}
</style></head><body><main>
<h1>Os guias, com MB WAY ou cartão</h1>
<p class="intro">Escolha o guia e o modo de pagar. O PDF chega ao seu email logo a seguir. Preços com IVA e 30 dias para pedir o dinheiro de volta.</p>
<article class="dois"><div class="capas"><img src="img/livro-eletrica.jpg" alt=""><img src="img/livro-pladur.jpg" alt=""></div><h2>Os 2 guias juntos</h2><p>Eletricidade e pladur, 107 páginas.</p>{botoes("pacote", "os-2-guias", (pac, pac), ("14,90 €", "14,90 €"), ("14,90 €", "14,90 €"))}</article>
{cartoes}
<p class="nota" id="prazo" hidden>Eletricidade e pladur estão ao preço de lançamento até 31 de dezembro. A partir de 1 de janeiro passam a 14,90 € com cartão e 13,90 € com MB WAY.</p>
<h2>Grátis, para ver antes de comprar</h2>
<div class="gratis"><a href="{GUM}amostra-gratis">Eletricidade: 3 capítulos em PDF</a><a href="{GUM}amostra-gesso">Pladur: 3 capítulos em PDF</a><a href="teste-obra-bem-feita.html">Teste: a minha obra está bem feita?</a><a href="{GRUPO}">Tirar dúvidas no grupo Obras em Portugal</a></div>
<p class="aviso">Material de estudo independente, escrito por Lucas Xeres, eletricista. Não substitui os textos oficiais nem um técnico habilitado. Cartão: pagamento pela Gumroad. MB WAY: pagamento pela Stripe.</p>
</main>
<script>if(Date.now()>=Date.parse("2027-01-01T00:00:00Z")){{document.querySelectorAll("[data-depois]").forEach(function(e){{if(e.tagName==="A")e.href=e.dataset.depois;else e.textContent=e.dataset.depois}})}}else document.getElementById("prazo").hidden=false</script>
{CONTADOR}</body></html>"""
