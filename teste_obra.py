"""Página interativa "A sua obra está bem feita?" (teste grátis de 20 verificações).

Gerada pelo construir.py em docs/teste-obra-bem-feita.html. Leva ao guia pago G3 (50 verificações).
Ideia de divulgação: o dono de obra marca os problemas e envia a lista ao empreiteiro pelo WhatsApp;
a mensagem leva o link do teste, por isso cada uso mostra o teste a mais uma pessoa.
Os valores vêm do guia G3 (02-PROJETOS/10-produtos-obra/guias/g3), com as fontes lá indicadas.
"""
import json

SLUG = "teste-obra-bem-feita"
TITULO = "A sua obra está bem feita? Teste grátis em 5 minutos"
DESCRICAO = ("20 verificações simples para saber se a sua remodelação está a ser bem feita, sem ser da área. "
             "Marque no telemóvel e envie a lista de problemas ao empreiteiro pelo WhatsApp.")
G3 = "https://xereslucas.gumroad.com/l/obra-bem-feita"
G3_MBWAY = "https://buy.stripe.com/7sYeVf0whgyKb2Fdx9gYU08?client_reference_id=site-teste-obra"  # só MB WAY, 4,90 €
KIT = "https://xereslucas.gumroad.com/l/kit-completo-obra"

AREAS = [
    ("Organização da obra", [
        "Chão, móveis e partes comuns do prédio protegidos antes das demolições.",
        "O material que chega é o do orçamento (veja a marca e a gama nas caixas).",
        "Cada pagamento corresponde a uma fase acabada que consegue ver.",
        "As mudanças ficam por escrito, com preço, antes de serem feitas.",
    ]),
    ("Paredes abertas (antes de fechar)", [
        "Foi avisado antes de fecharem as paredes e os tetos.",
        "Os fios elétricos vão dentro de tubo; nenhum fio solto metido no reboco ou no pladur.",
        "Fez-se o ensaio de pressão da água com os tubos à vista: mínimo 9 bar e 15 minutos sem descer.",
        "Os tubos de esgoto descem 1 a 4 cm por metro, sem barrigas (veja com um nível).",
        "Fotografou todas as paredes abertas com uma fita métrica à vista.",
    ]),
    ("Eletricidade", [
        "No quadro, todos os disjuntores têm etiqueta legível.",
        "Carregando no botão de teste (T) do diferencial, a corrente desliga.",
        "Um testador de tomadas (8 a 12 €) dá \"correto\" em todas as tomadas.",
        "Na casa de banho não há tomadas nem interruptores normais a menos de 60 cm do duche ou da banheira.",
    ]),
    ("Água e casa de banho", [
        "Com tudo fechado, o contador da água fica parado durante 1 hora.",
        "Um balde de água despejado no duche vai todo para o ralo, sem poças.",
        "Papel de cozinha debaixo dos sifões continua seco depois de 10 minutos de água a correr.",
    ]),
    ("Acabamentos", [
        "Uma régua de 2 m encostada às paredes de pladur deixa, no máximo, 5 mm de folga.",
        "Batendo com o cabo de uma chave de fendas, nenhum azulejo ou mosaico soa a oco.",
        "Com uma lanterna encostada à parede, a pintura não mostra marcas, manchas nem remendos.",
    ]),
    ("Antes do último pagamento", [
        "Tem a lista de defeitos por escrito e só paga a última fase quando estiver resolvida.",
    ]),
]

CSS_EXTRA = """
.it{background:#fff;border-radius:12px;padding:12px 14px;margin:10px 0;box-shadow:0 1px 3px rgba(13,59,102,.12)}
.it p{margin:0 0 8px;font-size:16px}
.it .n{color:#0d3b66;font-weight:800;margin-right:4px}
.bt{display:flex;gap:8px;flex-wrap:wrap}
.bt button{flex:1;min-width:90px;white-space:nowrap;border:2px solid #d5deea;background:#fff;border-radius:10px;padding:9px 4px;font-size:14px;font-weight:700;cursor:pointer;color:#1b2330}
.bt button.on.ok{background:#e3f5e9;border-color:#2f8f4e;color:#1f6b3a}
.bt button.on.mal{background:#fde8e6;border-color:#c0392b;color:#a12d21}
.bt button.on.ns{background:#fff4d6;border-color:#f2a900;color:#7a5600}
.area h2 .s{font-size:15px;font-weight:700;margin-left:8px;padding:2px 10px;border-radius:99px;vertical-align:middle}
.s.v{background:#e3f5e9;color:#1f6b3a}.s.a{background:#fff4d6;color:#7a5600}.s.r{background:#fde8e6;color:#a12d21}.s.c{background:#e6eef7;color:#5a6676}
#res{position:sticky;bottom:0;background:#0d3b66;color:#fff;border-radius:14px 14px 0 0;padding:12px 16px;margin-top:20px;box-shadow:0 -4px 14px rgba(0,0,0,.15)}
#res b{font-size:18px}#res small{display:block;color:#cfe0f2}
.acoes a,.acoes button{display:inline-block;margin:6px 8px 0 0;padding:11px 16px;border-radius:10px;font-weight:800;text-decoration:none;border:0;font-size:15px;cursor:pointer}
.wa{background:#25d366;color:#06301a}.fb{background:#1877f2;color:#fff}.cp{background:#e6eef7;color:#0d3b66}
.guia{background:#fff;border:3px solid #2f8a83;border-radius:14px;padding:18px;margin:26px 0}
.guia h3{margin:0 0 6px;color:#0d3b66;font-size:21px}
.guia a.g{display:inline-block;background:#2f8a83;color:#fff;padding:12px 18px;border-radius:10px;font-weight:800;text-decoration:none;margin:8px 8px 0 0}
.guia a.m{display:inline-block;background:#fff;color:#1b2330;border:2px solid #d60510;padding:10px 16px;border-radius:10px;font-weight:800;text-decoration:none;margin:8px 8px 0 0}.guia a.m b{color:#d60510}
.guia a.k{display:inline-block;color:#0d3b66;font-weight:700;margin-top:8px}
#rel{width:100%;min-height:150px;border:2px solid #d5deea;border-radius:10px;padding:10px;font:15px/1.5 inherit;margin-top:8px}
"""

JS = r"""
const AREAS=__AREAS__, URL_TESTE="__URL__", CHAVE="obra-teste-v1";
let est={}; try{est=JSON.parse(localStorage.getItem(CHAVE)||"{}")}catch(e){}
const T={ok:"✅ OK",mal:"❌ Problema",ns:"❓ Não sei"};
function conta(p,f){if(window.goatcounter&&goatcounter.count)goatcounter.count({path:"teste: "+p,title:f||p,event:true})}
function desenha(){
 let h="",n=0;
 AREAS.forEach((a,ai)=>{h+='<section class="area"><h2>'+a[0]+' <span class="s" id="s'+ai+'"></span></h2>';
  a[1].forEach((t,ti)=>{n++;const id=ai+"-"+ti,v=est[id]||"";
   h+='<div class="it"><p><span class="n">'+n+'.</span>'+t+'</p><div class="bt">'+
   Object.keys(T).map(k=>'<button class="'+k+(v==k?' on':'')+'" data-id="'+id+'" data-v="'+k+'">'+T[k]+'</button>').join("")+'</div></div>'});
  h+='</section>'});
 document.getElementById("lista").innerHTML=h;atualiza()}
function atualiza(){
 let tot=0,ok=0,mal=0,ns=0,primeira=!Object.keys(est).length;
 AREAS.forEach((a,ai)=>{let o=0,m=0,q=0;a[1].forEach((t,ti)=>{const v=est[ai+"-"+ti];tot++;if(v=="ok"){o++;ok++}else if(v=="mal"){m++;mal++}else if(v=="ns"){q++;ns++}});
  const s=document.getElementById("s"+ai);
  if(m){s.className="s r";s.textContent=m+" problema"+(m>1?"s":"")}else if(q){s.className="s a";s.textContent="por confirmar"}
  else if(o==a[1].length){s.className="s v";s.textContent="tudo bem"}else{s.className="s c";s.textContent=(o+m+q)+"/"+a[1].length}});
 const r=document.getElementById("res"),feitos=ok+mal+ns;
 let msg;
 if(!feitos)msg="<b>Marque cada verificação</b><small>As respostas ficam guardadas só neste telemóvel.</small>";
 else if(mal)msg="<b>🔴 "+mal+" problema"+(mal>1?"s":"")+" a resolver</b><small>"+feitos+" de "+tot+" verificações feitas · envie a lista ao empreiteiro (em baixo)</small>";
 else if(ns)msg="<b>🟡 "+ns+" ponto"+(ns>1?"s":"")+" por confirmar</b><small>"+feitos+" de "+tot+" feitas · pergunte ao empreiteiro</small>";
 else msg="<b>🟢 Até agora, tudo bem</b><small>"+feitos+" de "+tot+" verificações feitas</small>";
 r.innerHTML=msg;
 document.getElementById("rel").value=relatorio();
 if(feitos==tot&&!sessionStorage.getItem("fim")){sessionStorage.setItem("fim",1);conta("concluido",mal+" problemas")}}
function relatorio(){
 const p=[],d=[];let n=0;
 AREAS.forEach((a,ai)=>a[1].forEach((t,ti)=>{n++;const v=est[ai+"-"+ti];if(v=="mal")p.push("• "+t);else if(v=="ns")d.push("• "+t)}));
 if(!p.length&&!d.length)return "";
 let s="Olá! Estive a ver a obra e gostava de falarmos sobre estes pontos:\n";
 if(p.length)s+="\nIsto devia estar assim e não está:\n"+p.join("\n")+"\n";
 if(d.length)s+="\nPode confirmar-me se:\n"+d.join("\n")+"\n";
 return s+"\nObrigado!\n\n(Lista feita com o teste grátis \"A sua obra está bem feita?\": "+URL_TESTE+")"}
document.addEventListener("click",e=>{const b=e.target.closest("button[data-id]");if(!b)return;
 const id=b.dataset.id;est[id]=est[id]==b.dataset.v?undefined:b.dataset.v;if(!est[id])delete est[id];
 localStorage.setItem(CHAVE,JSON.stringify(est));
 b.parentNode.querySelectorAll("button").forEach(x=>x.classList.toggle("on",x==b&&!!est[id]));atualiza()});
function envia(){const t=document.getElementById("rel").value||"Olá! Fiz o teste \"A sua obra está bem feita?\" e está tudo bem até agora. "+URL_TESTE;
 conta("whatsapp-empreiteiro");window.open("https://wa.me/?text="+encodeURIComponent(t),"_blank")}
function copia(){const r=document.getElementById("rel");r.select();navigator.clipboard&&navigator.clipboard.writeText(r.value);conta("copiar");
 const b=document.getElementById("cp");b.textContent="Copiado ✔";setTimeout(()=>b.textContent="Copiar a lista",1500)}
function partilha(onde){const t="Vai remodelar a casa? Este teste grátis mostra em 5 minutos se a obra está a ser bem feita: "+URL_TESTE;conta("partilhar-"+onde);
 if(onde=="wa")window.open("https://wa.me/?text="+encodeURIComponent(t),"_blank");
 else window.open("https://www.facebook.com/sharer/sharer.php?u="+encodeURIComponent(URL_TESTE),"_blank")}
function limpa(){if(confirm("Apagar todas as respostas?")){est={};localStorage.removeItem(CHAVE);desenha()}}
desenha();
"""


def html(base, css_site, contador, grupo):
    url = base + SLUG + ".html"
    areas = json.dumps([[a, itens] for a, itens in AREAS], ensure_ascii=False)
    js = JS.replace("__AREAS__", areas).replace("__URL__", url)
    total = sum(len(i) for _, i in AREAS)
    ld = json.dumps({"@context": "https://schema.org", "@type": "WebApplication", "name": TITULO, "description": DESCRICAO,
                     "applicationCategory": "UtilitiesApplication", "operatingSystem": "Qualquer (navegador)",
                     "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "inLanguage": "pt-PT", "url": url},
                    ensure_ascii=False)
    return f"""<!doctype html><html lang="pt-PT"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITULO}</title><meta name="description" content="{DESCRICAO}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{TITULO}">
<meta property="og:description" content="{DESCRICAO}"><meta property="og:image" content="{base}img/teste-obra.png"><meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<style>{css_site}{CSS_EXTRA}</style><script type="application/ld+json">{ld}</script></head><body>
<header><div class="in"><a href="./">🏠 Guias de Obra</a><a class="btn" href="{G3}">Guia completo</a></div></header>
<main>
<h1>A sua obra está bem feita?</h1>
<p class="lead">Vai remodelar a casa e não é da área? Estas <b>{total} verificações</b> fazem-se com uma fita métrica, um nível e uma lanterna. Marque cada uma durante as visitas à obra: no fim, envia a lista de problemas ao empreiteiro pelo WhatsApp com um toque.</p>
<div class="caixa"><b class="t">Como usar</b>Faça as verificações na altura certa: as de "Paredes abertas" só se veem antes de fechar paredes e tetos, por isso peça ao empreiteiro para o avisar. As respostas ficam guardadas neste telemóvel; pode voltar mais tarde.</div>
<div id="lista"></div>
<h2>Enviar ao empreiteiro</h2>
<p>A lista dos pontos marcados com ❌ e ❓ aparece aqui, pronta a enviar. Pode editá-la antes.</p>
<textarea id="rel" placeholder="Marque as verificações acima: os problemas aparecem aqui."></textarea>
<div class="acoes"><button class="wa" onclick="envia()">Enviar pelo WhatsApp</button><button class="cp" id="cp" onclick="copia()">Copiar a lista</button></div>
<div class="guia"><h3>Quer as 50 verificações, com as regras e as medidas?</h3>
<p>O guia <b>"A Minha Obra Está Bem Feita?"</b> (PDF, 18 páginas) tem as 50 verificações por fase da obra, o sinal de alarme de cada uma, as tolerâncias e a regra de onde vem (RTIEBT, Decreto Regulamentar 23/95, manual Gyptec), o kit do dono de obra e o que fazer quando encontra um problema.</p>
<a class="m" href="{G3_MBWAY}" data-goatcounter-click="mbway: teste-obra -> obra">Pagar com <b>MB WAY</b> · 4,90 €</a><a class="g" href="{G3}">Ver o guia · cartão, 4,90 €</a><a class="k" href="{KIT}">ou os 9 guias e folhas de obra por 29,90 €</a></div>
<p>Ainda vai pedir orçamentos? Veja primeiro <a href="quanto-custa-obra.html"><b>quanto deve custar a sua obra</b></a> (calculadora grátis).</p>
<h2>Conhece alguém que vai remodelar?</h2>
<div class="acoes"><button class="wa" onclick="partilha('wa')">Partilhar no WhatsApp</button><button class="fb" onclick="partilha('fb')">Partilhar no Facebook</button></div>
<p style="margin-top:18px">Dúvidas durante a obra? Pergunte no grupo grátis <a href="{grupo}">Obras em Portugal</a> no Facebook.</p>
<p class="aviso">Teste feito por Lucas Xeres, eletricista. É uma ajuda para o dono de obra; não substitui a vistoria de um técnico habilitado. Os ensaios elétricos e de canalização são feitos por profissionais: o dono de obra verifica e pede os resultados. <a href="#" onclick="limpa();return false">Apagar as minhas respostas</a></p>
<div id="res"></div>
</main><footer>© 2026 Lucas Xeres · <a href="./">Guias de Obra</a></footer>{contador}<script>{js}</script></body></html>"""
