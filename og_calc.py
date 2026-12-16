"""Gera docs/img/quanto-custa-obra.png (imagem de partilha da calculadora, 1200 × 630). Correr: python og_calc.py"""
from playwright.sync_api import sync_playwright

H = """<html><body style="margin:0;width:1200px;height:630px;background:#0d3b66;font-family:Segoe UI,sans-serif;color:#fff;position:relative;overflow:hidden">
<div style="position:absolute;left:70px;top:60px;font-size:34px;font-weight:900;background:#071f38;padding:10px 26px;border-radius:40px">Guias de <span style="color:#f2a900">Obra</span></div>
<div style="position:absolute;left:70px;top:150px;width:700px;font-size:84px;line-height:1.02;font-weight:900">Quanto custa a <span style="color:#f2a900">minha obra?</span></div>
<div style="position:absolute;left:70px;top:390px;width:680px;font-size:34px;line-height:1.3;color:#dbe7f3">Casa de banho, cozinha, pintura, chão ou a casa toda. Com material, mão de obra e IVA.</div>
<div style="position:absolute;left:70px;top:520px;font-size:32px;font-weight:900;background:#f2a900;color:#071f38;padding:12px 28px;border-radius:16px">Calculadora grátis · preços 2026</div>
<div style="position:absolute;right:70px;top:150px;width:330px;background:#fff;border-radius:28px;padding:28px;color:#0d3b66;box-shadow:0 20px 60px rgba(0,0,0,.35)">
<div style="font-size:26px;font-weight:700">🛁 Casa de banho</div><div style="font-size:22px;color:#5a6676;margin-top:6px">preço de referência</div>
<div style="font-size:38px;font-weight:900;color:#d1452f;margin:10px 0;white-space:nowrap">3 000 a 4 200 €</div>
<div style="display:flex;height:16px;border-radius:9px;overflow:hidden"><i style="width:48%;background:#f2a900"></i><i style="width:52%;background:#4ea3e6"></i></div>
<div style="font-size:20px;margin-top:10px;color:#3a4657">Material · Mão de obra · IVA</div>
<div style="margin-top:20px;font-size:24px;font-weight:800;background:#e3f5e9;color:#1f6b3a;border-radius:12px;padding:12px">O seu orçamento está dentro?</div></div>
</body></html>"""

with sync_playwright() as p:
    b = p.chromium.launch(channel="msedge")
    pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.set_content(H)
    pg.wait_for_timeout(300)
    pg.screenshot(path="docs/img/quanto-custa-obra.png")
    b.close()
