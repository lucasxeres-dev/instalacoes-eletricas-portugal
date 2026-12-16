"""Calculadora grátis "Quanto custa a minha obra?" (preço de referência de uma remodelação).

Gerada pelo construir.py em docs/quanto-custa-obra.html.
Os preços vêm DIRETAMENTE do catálogo do Orçamento de Remodelação (02-PROJETOS/06-orcamento-remodelacao/js/catalogo.js):
preços por unidade, sem IVA, de referência de dezembro de 2026 (Habitissimo, Zaask, Worten Resolve, Leroy Merlin).
As contas são as mesmas do programa: chão = c × l; paredes = 2(c + l) × pé-direito − portas × 1,6 − janelas × 1,44;
rodapé = perímetro − portas × 0,8; contentor = arredondar para cima (m² de demolição ÷ 35); a gama multiplica só o material;
IVA 6 % (verba 2.27, remodelação de habitação) com a regra dos 20 %: se o material passar de 20 % do total, o material paga 23 %.
O intervalo mostrado (−15 % a +20 %) é uma margem para as diferenças entre empresas e zonas: é uma estimativa, não um preço certo.
Ideia de divulgação: o dono de obra compara o orçamento que recebeu e envia o resultado pelo WhatsApp (com o link).
"""
import json
import re
from pathlib import Path

SLUG = "quanto-custa-obra"
TITULO = "Quanto custa a minha obra? Calculadora grátis de remodelação (preços 2026)"
DESCRICAO = ("Calcule em 1 minuto o preço de referência de uma casa de banho, cozinha, pintura, chão novo ou remodelação total "
             "em Portugal, com material, mão de obra e IVA. Compare com o orçamento que recebeu.")
CATALOGO = Path(__file__).parents[1] / "06-orcamento-remodelacao" / "js" / "catalogo.js"
G1 = "https://xereslucas.gumroad.com/l/orcamento-remodelacao"
G2 = "https://xereslucas.gumroad.com/l/checklist-remodelacao"
KIT = "https://xereslucas.gumroad.com/l/kit-completo-obra"
TESTE = "teste-obra-bem-feita.html"

PRECISOS = ["dem_pav", "dem_azul", "dem_louca", "dem_coz", "pav_flut", "pav_vin", "pav_cer", "pav_rodape", "par_azul", "par_rep",
            "pin_par", "pin_teto", "can_rede", "can_sanita", "can_lav", "can_duche", "ele_ponto", "car_porta", "coz_mov",
            "coz_banc", "coz_eletro", "can_lava", "cai_jan", "ger_cont", "ger_prot", "ger_limp"]


def catalogo():
    """Lê do catalogo.js: chave -> [nome, unidade, material, mão de obra] (sem IVA)."""
    txt = CATALOGO.read_text(encoding="utf-8")
    cat = {}
    for k, n, u, m, mo in re.findall(r"(\w+):\s*T\('\w+','([^']+)','([^']+)','\w+',([\d.]+),([\d.]+)", txt):
        cat[k] = [n, u, float(m), float(mo)]
    falta = [k for k in PRECISOS if k not in cat]
    if falta:
        raise SystemExit(f"calc_obra: faltam no catálogo {falta} ({CATALOGO})")
    data = re.search(r"referência de (\w+ de \d{4})", txt)
    return {k: cat[k] for k in PRECISOS}, (data.group(1) if data else "2026")


CSS_EXTRA = """
.cx{background:#fff;border-radius:14px;padding:16px;margin:14px 0;box-shadow:0 1px 3px rgba(13,59,102,.12)}
.tipos{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px}
.tipos button{border:2px solid #d5deea;background:#fff;border-radius:12px;padding:12px 10px;font:700 15px/1.3 inherit;font-family:inherit;color:#1b2330;cursor:pointer;text-align:left;min-height:64px}
.tipos button span{display:block;font-size:24px;margin-bottom:2px}
.tipos button.on{border-color:#0d3b66;background:#e6eef7;color:#0d3b66}
.campos{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px}
label{display:block;font-weight:700;font-size:15px;color:#0d3b66}
label input,label select{display:block;width:100%;margin-top:4px;font:16px inherit;font-family:inherit;padding:10px;border:2px solid #d5deea;border-radius:10px;background:#fff;color:#1b2330}
.chk{display:flex;gap:8px;align-items:center;font-weight:600;color:#1b2330;margin-top:12px}
.chk input{width:22px;height:22px;margin:0}
.res{background:#0d3b66;color:#fff;border-radius:16px;padding:20px;margin:18px 0}
.res .v{font-size:34px;font-weight:900;line-height:1.1;color:#f2a900}
.res small{display:block;color:#cfe0f2;font-size:14px;margin-top:6px}
.barra{display:flex;height:14px;border-radius:99px;overflow:hidden;margin:14px 0 6px;background:#123f6d}
.barra i{display:block}.leg{display:flex;gap:16px;flex-wrap:wrap;font-size:14px;color:#dbe7f3}
.leg b{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:6px;vertical-align:-1px}
table.l{width:100%;border-collapse:collapse;font-size:15px}
table.l td{padding:8px 4px;border-bottom:1px solid #e3e9f1;vertical-align:top}
table.l td.n{text-align:right;white-space:nowrap;font-weight:700}
table.l tr.d td{background:#f2f5f9;font-weight:800;color:#0d3b66}
.ver{border-radius:12px;padding:14px;margin-top:12px;font-weight:600}
.ver.ok{background:#e3f5e9;color:#1f6b3a}.ver.baixo{background:#fff4d6;color:#7a5600}.ver.alto{background:#fde8e6;color:#a12d21}
.acoes button,.acoes a{display:inline-block;margin:6px 8px 0 0;padding:12px 16px;border-radius:10px;font-weight:800;text-decoration:none;border:0;font-size:15px;cursor:pointer;font-family:inherit}
.wa{background:#25d366;color:#06301a}.cp{background:#e6eef7;color:#0d3b66}
.guia{background:#fff;border:3px solid #2f8a83;border-radius:14px;padding:18px;margin:26px 0}
.guia h3{margin:0 0 6px;color:#0d3b66;font-size:21px}
.guia a.g{display:inline-block;background:#2f8a83;color:#fff;padding:12px 18px;border-radius:10px;font-weight:800;text-decoration:none;margin:8px 8px 0 0}
.guia a.k{display:inline-block;color:#0d3b66;font-weight:700;margin-top:8px}
"""

JS = r"""
const C=__CAT__, URL_CALC="__URL__", CHAVE="obra-preco-v1";
const TIPOS={sala:{n:'Sala',c:5,l:4,p:1,j:2},quarto:{n:'Quarto',c:3.5,l:3,p:1,j:1},cozinha:{n:'Cozinha',c:3.5,l:2.8,p:1,j:1},
 wc:{n:'Casa de banho',c:2.4,l:1.8,p:1,j:1},corredor:{n:'Corredor',c:5,l:1.1,p:0,j:0},hall:{n:'Hall de entrada',c:2.2,l:1.8,p:1,j:0}};
const TIPOLOGIAS={T0:['sala','cozinha','wc','hall'],T1:['sala','quarto','cozinha','wc','hall'],T2:['sala','quarto','quarto','cozinha','wc','corredor','hall'],
 T3:['sala','quarto','quarto','quarto','cozinha','wc','wc','corredor','hall'],T4:['sala','quarto','quarto','quarto','quarto','cozinha','wc','wc','corredor','hall']};
const AREA_TIP={T0:40,T1:55,T2:75,T3:100,T4:125};
const GAMAS={eco:0.75,med:1,pre:1.6}, PD=2.6;
const OBRAS=[
 {id:'wc',n:'Casa de banho completa',i:'🛁',div:'wc'},
 {id:'coz',n:'Cozinha completa',i:'🍳',div:'cozinha'},
 {id:'pint',n:'Pintar uma divisão',i:'🖌️',div:'quarto'},
 {id:'pintcasa',n:'Pintar a casa toda',i:'🏠',casa:1},
 {id:'chao',n:'Chão novo na casa',i:'🟫',casa:1},
 {id:'total',n:'Remodelação total da casa',i:'🏗️',casa:1},
 {id:'jan',n:'Janelas novas',i:'🌤️'}];
let S={obra:'wc',c:'',l:'',tip:'T2',area:'',gama:'med',chao:'pav_flut',nj:4,hab:true,orc:''};
try{Object.assign(S,JSON.parse(localStorage.getItem(CHAVE)||'{}'))}catch(e){}
const $=id=>document.getElementById(id);
const r2=x=>Math.round(x*100)/100;
const eur=x=>x.toLocaleString('pt-PT',{maximumFractionDigits:0})+' €';
const num=v=>{const x=parseFloat(String(v).replace(',','.'));return isFinite(x)&&x>0?x:null};
function conta(p,t){if(window.goatcounter&&goatcounter.count)goatcounter.count({path:'preco: '+p,title:t||p,event:true})}
function med(d){const per=2*(d.c+d.l);return{chao:r2(d.c*d.l),teto:r2(d.c*d.l),par:r2(Math.max(0,per*PD-d.p*1.6-d.j*1.44)),
 rod:r2(Math.max(0,per-d.p*0.8)),ml:Math.max(d.c,d.l),portas:d.p,jan:r2(d.j*1.44)}}
const AUTO={dem_pav:'chao',dem_azul:'par',dem_coz:'ml',pav_flut:'chao',pav_vin:'chao',pav_cer:'chao',pav_rodape:'rod',par_azul:'par',
 par_rep:'par',pin_par:'par',pin_teto:'teto',car_porta:'portas',coz_mov:'ml',coz_banc:'ml',cai_jan:'jan',ger_prot:'chao',ger_limp:'chao'};
function pack(t,g,chao){
 if(t==='wc')return[['dem_louca',1],['dem_pav'],['dem_azul'],['can_rede',4],['pav_cer'],['par_azul'],['can_sanita',1],['can_lav',1],['can_duche',1],['ele_ponto',3],['pin_teto'],['car_porta']];
 if(t==='coz'){const ml=g.ml,az=r2(ml*0.6);return[['dem_coz',ml],['dem_pav'],['pav_cer'],['par_azul',az],['pin_par',r2(Math.max(0,g.par-az))],['pin_teto'],
  ['coz_mov',ml],['coz_banc',ml],['coz_eletro',3],['can_rede',3],['can_lava',1],['ele_ponto',8]]}
 if(t==='pint')return[['par_rep'],['pin_par'],['pin_teto']];
 if(t==='chao')return[['dem_pav'],[chao||'pav_flut'],['pav_rodape']];
 return[['dem_pav'],['pav_flut'],['pav_rodape'],['par_rep'],['pin_par'],['pin_teto'],['ele_ponto',4],['car_porta']]}
function divisoes(){
 const o=OBRAS.find(x=>x.id===S.obra);
 if(o.casa){const lista=TIPOLOGIAS[S.tip],soma=lista.reduce((s,t)=>s+TIPOS[t].c*TIPOS[t].l,0),A=num(S.area)||AREA_TIP[S.tip],k=Math.sqrt(A/soma);
  return lista.map(t=>({t,n:TIPOS[t].n,c:TIPOS[t].c*k,l:TIPOS[t].l*k,p:TIPOS[t].p,j:TIPOS[t].j}))}
 const T=TIPOS[o.div||'quarto'];return[{t:o.div,n:T.n,c:num(S.c)||T.c,l:num(S.l)||T.l,p:T.p,j:T.j}]}
function calcula(){
 const o=OBRAS.find(x=>x.id===S.obra),gf=GAMAS[S.gama]||1,linhas=[];let dem=0,chaoTot=0;
 const junta=(div,k,q)=>{if(!(q>0))return;const c=C[k],mat=r2(q*c[2]*gf),mo=r2(q*c[3]);linhas.push({div,n:c[0],u:c[1],q:r2(q),mat,mo});
  if(k==='dem_pav'||k==='dem_azul')dem+=q};
 if(S.obra==='jan'){const n=Math.max(1,Math.round(num(S.nj)||1));junta('Janelas','cai_jan',n*1.44)}
 else divisoes().forEach(d=>{const g=med(d);chaoTot+=g.chao;
  let t=S.obra;if(S.obra==='total')t=d.t==='wc'?'wc':d.t==='cozinha'?'coz':'total';if(S.obra==='pintcasa')t='pint';
  const molhada=d.t==='wc'||d.t==='cozinha';
  if(S.obra==='chao'&&molhada)return;  // chão novo: casas de banho e cozinha costumam ficar com o cerâmico
  const lista=S.obra==='pintcasa'&&molhada?[['pin_teto']]:pack(t,g,S.chao);  // paredes de azulejo não se pintam
  lista.forEach(([k,q])=>junta(d.n,k,q??g[AUTO[k]]))});
 if(['wc','coz','total','chao'].includes(S.obra)){junta('Obra','ger_prot',chaoTot);junta('Obra','ger_limp',chaoTot);
  if(dem>0)junta('Obra','ger_cont',Math.ceil(dem/35))}
 const mat=r2(linhas.reduce((s,x)=>s+x.mat,0)),mo=r2(linhas.reduce((s,x)=>s+x.mo,0)),base=r2(mat+mo);
 let iva,regra;
 if(!S.hab){iva=r2(base*0.23);regra='IVA 23 % (não é habitação ou o material é comprado à parte).'}
 else if(mat<=base*0.2){iva=r2(base*0.06);regra='IVA 6 %: em obras de remodelação de uma habitação, quando o material não passa de 20 % do total.'}
 else{iva=r2(mat*0.23+mo*0.06);regra='O material passa de 20 % do total: o material paga IVA 23 % e a mão de obra 6 % (regra da verba 2.27).'}
 return{linhas,mat,mo,base,iva,total:r2(base+iva),regra,min:Math.round((base+iva)*0.85/10)*10,max:Math.round((base+iva)*1.2/10)*10,o}}
function campos(){
 const o=OBRAS.find(x=>x.id===S.obra);let h='';
 if(S.obra==='jan')h+=`<label>Quantas janelas? (cerca de 1,2 × 1,2 m)<input id="nj" type="number" inputmode="numeric" min="1" value="${S.nj}"></label>`;
 else if(o.casa){h+=`<label>Tipologia<select id="tip">${Object.keys(TIPOLOGIAS).map(t=>`<option${t===S.tip?' selected':''}>${t}</option>`).join('')}</select></label>
  <label>Área útil (m²)<input id="area" type="number" inputmode="decimal" placeholder="${AREA_TIP[S.tip]}" value="${S.area}"></label>`;
  if(S.obra==='chao')h+=`<label>Tipo de chão<select id="chao"><option value="pav_flut"${S.chao==='pav_flut'?' selected':''}>Flutuante laminado</option><option value="pav_vin"${S.chao==='pav_vin'?' selected':''}>Vinílico (resistente à água)</option><option value="pav_cer"${S.chao==='pav_cer'?' selected':''}>Cerâmico ou porcelânico</option></select></label>`}
 else{const T=TIPOS[o.div];h+=`<label>Comprimento (m)<input id="c" type="number" inputmode="decimal" step="0.1" placeholder="${T.c}" value="${S.c}"></label>
  <label>Largura (m)<input id="l" type="number" inputmode="decimal" step="0.1" placeholder="${T.l}" value="${S.l}"></label>`}
 h+=`<label>Gama dos materiais<select id="gama"><option value="eco"${S.gama==='eco'?' selected':''}>Económica</option><option value="med"${S.gama==='med'?' selected':''}>Média</option><option value="pre"${S.gama==='pre'?' selected':''}>Premium</option></select></label>`;
 $('campos').innerHTML=h;$('hab').checked=S.hab}
function mostra(){
 const R=calcula();localStorage.setItem(CHAVE,JSON.stringify(S));
 const pm=R.base?R.mat/R.base*100:0;
 $('res').innerHTML=`<div>${R.o.i} ${R.o.n}: preço de referência</div><div class="v">${eur(R.min)} a ${eur(R.max)}</div>
  <small>Valor central ${eur(R.total)} com IVA (${eur(R.base)} + IVA ${eur(R.iva)}). ${R.regra}</small>
  <div class="barra"><i style="width:${pm}%;background:#f2a900"></i><i style="width:${100-pm}%;background:#4ea3e6"></i></div>
  <div class="leg"><span><b style="background:#f2a900"></b>Material ${eur(R.mat)}</span><span><b style="background:#4ea3e6"></b>Mão de obra ${eur(R.mo)}</span></div>`;
 let h='',div='';R.linhas.forEach(x=>{if(x.div!==div){div=x.div;h+=`<tr class="d"><td colspan="2">${div}</td></tr>`}
  h+=`<tr><td>${x.n}<br><small>${x.q.toLocaleString('pt-PT')} ${x.u==='ponto'&&x.q>1?'pontos':x.u}</small></td><td class="n">${eur(x.mat+x.mo)}</td></tr>`});
 $('linhas').innerHTML=h;compara(R)}
function compara(R){
 R=R||calcula();const v=num(S.orc),el=$('ver');if(!v){el.className='';el.innerHTML='';return}
 let c,t;if(v<R.min*0.9){c='baixo';t=`O seu orçamento (${eur(v)}) está <b>bem abaixo</b> da referência. Pode ser uma boa proposta, mas confirme linha a linha se não falta nada da lista em baixo: o que fica de fora costuma aparecer depois como "trabalho a mais".`}
 else if(v<R.min){c='baixo';t=`O seu orçamento (${eur(v)}) está <b>um pouco abaixo</b> da referência. Confirme se inclui tudo o que está na lista e se o IVA está incluído.`}
 else if(v<=R.max){c='ok';t=`O seu orçamento (${eur(v)}) está <b>dentro</b> do intervalo de referência. Confirme ainda o que está incluído e as fases de pagamento.`}
 else{c='alto';t=`O seu orçamento (${eur(v)}) está <b>acima</b> da referência. Peça o detalhe por trabalho, com quantidades, e compare com a lista em baixo. Pode haver bons motivos (acesso difícil, materiais melhores, prazos curtos), mas devem estar escritos.`}
 el.className='ver '+c;el.innerHTML=t}
function texto(){const R=calcula(),v=num(S.orc);
 return `${R.o.n}: pelas contas da calculadora grátis, o preço de referência fica entre ${eur(R.min)} e ${eur(R.max)} com IVA`+
  (v?` (o orçamento que recebi é de ${eur(v)})`:'')+`. Faça a sua conta: ${URL_CALC}`}
document.addEventListener('click',e=>{const b=e.target.closest('[data-obra]');if(!b)return;S.obra=b.dataset.obra;S.c='';S.l='';
 document.querySelectorAll('[data-obra]').forEach(x=>x.classList.toggle('on',x===b));campos();mostra();conta('calculado',S.obra)});
document.addEventListener('input',e=>{const id=e.target.id;if(!id||!(id in S))return;S[id]=e.target.type==='checkbox'?e.target.checked:e.target.value;
 if(id==='tip'){S.area='';campos()}mostra()});
document.addEventListener('change',e=>{if(e.target.id==='orc'){const R=calcula(),v=num(S.orc);if(v)conta('comparar',v<R.min?'abaixo':v<=R.max?'dentro':'acima')}});
function envia(){conta('whatsapp');window.open('https://wa.me/?text='+encodeURIComponent(texto()),'_blank')}
function copia(){conta('copiar');const t=texto();if(navigator.clipboard)navigator.clipboard.writeText(t);const b=$('cp');b.textContent='Copiado ✔';setTimeout(()=>b.textContent='Copiar o resultado',1500)}
$('tipos').innerHTML=OBRAS.map(o=>`<button data-obra="${o.id}" class="${o.id===S.obra?'on':''}"><span>${o.i}</span>${o.n}</button>`).join('');
$('orc').value=S.orc;campos();mostra();
"""


def html(base, css_site, contador, grupo):
    cat, data = catalogo()
    url = base + SLUG + ".html"
    js = JS.replace("__CAT__", json.dumps(cat, ensure_ascii=False)).replace("__URL__", url)
    ld = json.dumps({"@context": "https://schema.org", "@type": "WebApplication", "name": TITULO, "description": DESCRICAO,
                     "applicationCategory": "UtilitiesApplication", "operatingSystem": "Qualquer (navegador)",
                     "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "inLanguage": "pt-PT", "url": url},
                    ensure_ascii=False)
    return f"""<!doctype html><html lang="pt-PT"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITULO}</title><meta name="description" content="{DESCRICAO}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:title" content="Quanto custa a minha obra? Calculadora grátis">
<meta property="og:description" content="{DESCRICAO}"><meta property="og:image" content="{base}img/quanto-custa-obra.png"><meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<style>{css_site}{CSS_EXTRA}</style><script type="application/ld+json">{ld}</script></head><body>
<header><div class="in"><a href="./">🏠 Guias de Obra</a><a class="btn" href="{TESTE}">Teste grátis da obra</a></div></header>
<main>
<h1>Quanto custa a minha obra?</h1>
<p class="lead">Escolha a obra, ponha as medidas e veja o <b>preço de referência</b> em Portugal, com material, mão de obra e IVA. Depois compare com o orçamento que recebeu.</p>
<div class="cx"><b>1. Que obra vai fazer?</b><div class="tipos" id="tipos" style="margin-top:10px"></div></div>
<div class="cx"><b>2. Medidas e gama</b> <small>(em branco usa uma medida habitual)</small><div class="campos" id="campos" style="margin-top:10px"></div>
<label class="chk"><input type="checkbox" id="hab"> É uma casa de habitação e a empresa fornece o material (IVA reduzido)</label></div>
<div class="res" id="res" aria-live="polite"></div>
<div class="cx"><b>3. Já tem um orçamento?</b>
<label style="margin-top:8px">Valor total do orçamento, com IVA (€)<input id="orc" type="number" inputmode="decimal" placeholder="ex.: 8500"></label>
<div id="ver" aria-live="polite"></div>
<div class="acoes"><button class="wa" onclick="envia()">Enviar o resultado pelo WhatsApp</button><button class="cp" id="cp" onclick="copia()">Copiar o resultado</button></div></div>
<h2>O que o orçamento deve incluir</h2>
<p>Estas são as linhas que entram na conta. Um orçamento sério diz cada uma com a quantidade; se faltar alguma, pergunte se está incluída.</p>
<div class="cx"><table class="l" id="linhas"></table></div>
<div class="guia"><h3>Vai pedir orçamentos? Faça a sua própria conta, divisão a divisão</h3>
<p>A folha <b>"Orçamento de Remodelação por Divisão"</b> (Excel) faz esta conta com as suas medidas, a sua gama e os seus preços, e mostra o material a comprar. A <b>"Checklist da Remodelação"</b> (PDF) diz o que perguntar ao empreiteiro antes de assinar.</p>
<a class="g" href="{G1}">Folha de orçamento · 9,90 €</a><a class="g" href="{G2}" style="background:#0d3b66">Checklist · 4,90 €</a><br><a class="k" href="{KIT}">ou os 9 guias e folhas de obra por 29,90 €</a></div>
<p>Durante a obra, faça também o <a href="{TESTE}">teste grátis "A sua obra está bem feita?"</a> (20 verificações, 5 minutos).</p>
<p>Dúvidas sobre preços ou orçamentos? Pergunte no grupo grátis <a href="{grupo}">Obras em Portugal</a> no Facebook.</p>
<p class="aviso">Calculadora feita por Lucas Xeres, eletricista. Preços de referência de {data}, por unidade e sem IVA, a partir de sites de orçamentos e lojas (Habitissimo, Zaask, Worten Resolve, Leroy Merlin); pé-direito de 2,6 m e medidas habituais quando não as indica. O intervalo (−15 % a +20 %) cobre as diferenças normais entre empresas e zonas. É uma estimativa para orientar: o preço real depende do estado da casa, do acesso, dos materiais escolhidos e da empresa. Licenças, projeto, quadro elétrico e eletrodomésticos não estão incluídos.</p>
</main><footer>© 2026 Lucas Xeres · <a href="./">Guias de Obra</a></footer>{contador}<script>{js}</script></body></html>"""
