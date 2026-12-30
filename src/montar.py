"""Gera ../index.html: junta fonte.html, o visual e as regras de mesa.html e a biblioteca MQTT."""
from pathlib import Path
aqui = Path(__file__).parent
base = (aqui / 'mesa.html').read_text('utf-8')
def entre(ini, fim): return base.split(ini, 1)[1].split(fim, 1)[0]
partes = {
    '/*CSS*/': entre('<style>', '</style>'),
    '<!--DESENHOS-->': '<svg width="0" height="0"' + entre('<svg width="0" height="0"', '\n<div id="app">'),
    '/*REGRAS*/': '/* ---------- baralho' + entre('/* ---------- baralho', 'function novaRodada('),
    '/*MQTT*/': (aqui / 'mqtt-5.18.1.min.js').read_text('utf-8'),
}
pagina = (aqui / 'fonte.html').read_text('utf-8')
for marca, texto in partes.items():
    assert pagina.count(marca) == 1, marca
    pagina = pagina.replace(marca, texto)
(aqui / '../index.html').write_text(pagina, 'utf-8')
print(len(pagina) // 1024, 'KB')
