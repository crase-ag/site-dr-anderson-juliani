"""Gera as páginas de artigos (blog/) no visual do site a partir dos arquivos .md.

Uso (precisa do pacote "markdown"):
    python _ferramentas/gerar_artigos.py "<pasta com artigos/*.md e paginas/blog/img>"

- Cria blog/<slug>/index.html para cada artigo e blog/index.html com a lista.
- Copia as imagens de paginas/blog/img para blog/img.
- Atualiza os cards de artigos da página inicial (entre <!-- ARTIGOS:INICIO --> e <!-- ARTIGOS:FIM -->).
- Cabeçalho, rodapé, formulário e ícones vêm do index.html, então mudanças lá aparecem aqui ao rodar de novo.
"""
import html, json, re, shutil, sys
from pathlib import Path
import markdown

RAIZ = Path(__file__).resolve().parent.parent
DOMINIO = 'https://drandersonjuliani.com.br'
DATA_ISO, DATA_BR = '2026-12-10', '10/12/2026'
MOTIVO = {
    'Hipertensão': 'Pressão alta ou colesterol alto', 'Colesterol': 'Pressão alta ou colesterol alto',
    'Exames': 'Exame (ECG, MAPA ou Holter)', 'Esporte': 'Avaliação para treinar ou esporte',
    'Sintomas': 'Quero horário rápido (pressão, colesterol ou sintomas)',
}


def ler_md(p):
    t = p.read_text(encoding='utf-8')
    _, fm, corpo = t.split('---', 2)
    meta = {}
    for linha in fm.strip().splitlines():
        k, _, v = linha.partition(':')
        meta[k.strip()] = v.strip()
    meta['corpo'] = corpo.strip()
    return meta


def faqs(corpo):
    m = re.search(r'## Perguntas frequentes\n([\s\S]*?)(?=\n## |\Z)', corpo)
    if not m:
        return []
    return [(q.strip(), re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', a.strip()))
            for q, a in re.findall(r'### (.+)\n([\s\S]*?)(?=\n### |\Z)', m.group(1))]


def links_relativos(h, prefixo):
    """Links internos do texto: /blog/x/ -> ../x/ ; outras rotas do site antigo -> página inicial."""
    h = re.sub(r'href="/blog/([^"/]+)/?"', lambda m: f'href="{prefixo}blog/{m.group(1)}/"', h)
    h = re.sub(r'href="/(?!/)[^"]*"', f'href="{prefixo}index.html#por-onde"', h)
    h = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" target="_blank" rel="noopener"', h)
    return h


def pecas_do_site():
    s = (RAIZ / 'index.html').read_text(encoding='utf-8')
    def entre(a, b):
        i = s.index(a); return s[i:s.index(b, i) + len(b)]
    return {
        'head_fontes': '\n'.join(re.findall(r'<link rel="(?:preconnect|stylesheet)"[^>]*fonts[^>]*>', s)),
        'sprite': entre('<svg width="0" height="0"', '</svg>'),
        'faixa': entre('<div class="faixa">', '</div>'),
        'header': entre('<header class="topo">', '</header>'),
        'footer': entre('<footer>', '</footer>'),
        'dialog': entre('<dialog id="agendar"', '</dialog>'),
        'barra': entre('<div class="barra">', '</div>'),
    }


def ajustar_navegacao(h, prefixo):
    h = re.sub(r'(<a\b[^>]*?)href="#(?!agendar")([^"]*)"', lambda m: f'{m.group(1)}href="{prefixo}index.html#{m.group(2)}"', h)
    h = h.replace('href="privacidade.html"', f'href="{prefixo}privacidade.html"')
    h = re.sub(r'href="(blog|exames|acompanhamento)/', lambda m: f'href="{prefixo}{m.group(1)}/', h)
    h = h.replace('href="assets/', f'href="{prefixo}assets/').replace('src="assets/', f'src="{prefixo}assets/')
    return h


def pagina(titulo, descricao, canonico, prefixo, conteudo, pecas, extra_head='', og_tipo='article'):
    corpo = '\n'.join([pecas['sprite'], pecas['faixa'], pecas['header'],
                       f'<main id="inicio">\n{conteudo}\n</main>', pecas['footer'], pecas['dialog'], pecas['barra']])
    corpo = ajustar_navegacao(corpo, prefixo)
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':
new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
}})(window,document,'script','dataLayer','GTM-WB6S5P9T');</script>
<!-- End Google Tag Manager -->
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(titulo)}</title>
<meta name="description" content="{html.escape(descricao)}">
<link rel="canonical" href="{canonico}">
<meta property="og:title" content="{html.escape(titulo)}">
<meta property="og:description" content="{html.escape(descricao)}">
<meta property="og:type" content="{og_tipo}">
<link rel="icon" href="{prefixo}assets/favicon-aj.svg" type="image/svg+xml">
<link rel="icon" href="{prefixo}assets/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{prefixo}assets/apple-touch-icon.png">
{pecas['head_fontes']}
<link rel="stylesheet" href="{prefixo}assets/site.css">
{extra_head}<script>document.documentElement.classList.add('js');window.RAIZ='{prefixo}'</script>
</head>
<body>
<!-- Google Tag Manager (noscript) -->
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-WB6S5P9T"
height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<!-- End Google Tag Manager (noscript) -->
{corpo}
<script src="{prefixo}assets/site.js"></script>
</body>
</html>
'''


def card(a, prefixo):
    return (f'<a class="art-card" href="{prefixo}blog/{a["slug"]}/">'
            f'<img src="{prefixo}blog/img/{a["slug"]}.webp" alt="" loading="lazy" width="800" height="450">'
            f'<small>{html.escape(a["categoria"])} · {html.escape(a["leitura"])}</small>'
            f'<b>{html.escape(a.get("card") or a["title"])}</b>'
            f'<span>{html.escape(a["resumo"])}</span></a>')


def main(origem):
    origem = Path(origem)
    arts = [ler_md(p) for p in sorted((origem / 'artigos').glob('*.md'))]
    pecas = pecas_do_site()
    blog = RAIZ / 'blog'
    (blog / 'img').mkdir(parents=True, exist_ok=True)
    for img in (origem / 'paginas' / 'blog' / 'img').glob('*.webp'):
        shutil.copy(img, blog / 'img' / img.name)

    for a in arts:
        pre = '../../'
        corpo_md = re.sub(r'## Perguntas frequentes\n', '## Perguntas frequentes\n', a['corpo'])
        h = markdown.markdown(corpo_md, extensions=['tables', 'sane_lists'])
        h = links_relativos(h, pre)
        relacionados = [b for b in arts if b['slug'] != a['slug']]
        relacionados = ([b for b in relacionados if b['categoria'] == a['categoria']] +
                        [b for b in relacionados if b['categoria'] != a['categoria']])[:3]
        motivo = MOTIVO.get(a['categoria'], 'Prevenção e check-up do coração')
        conteudo = f'''<article class="artigo">
  <div class="cont estreito">
    <nav class="trilha" aria-label="Você está em"><a href="{pre}index.html">Início</a> › <a href="{pre}blog/">Conteúdos</a> › {html.escape(a['categoria'])}</nav>
    <span class="olho">{html.escape(a['categoria'])} · {html.escape(a['leitura'])} de leitura</span>
    <h1>{html.escape(a['h1'])}</h1>
    <p class="autor-linha">Por <b>Dr. Anderson Juliani</b>, cardiologista · CRM/SC 23.173 · RQE 27.868 · Publicado em {DATA_BR}</p>
    <figure class="capa-art"><img src="{pre}blog/img/{a['slug']}.webp" alt="{html.escape(a.get('imagem_alt',''))}" width="1200" height="675">
      <figcaption>{html.escape(a.get('imagem_credito',''))}</figcaption></figure>
    <div class="texto">
{h}
    </div>
    <aside class="cta-art">
      <h2>{html.escape(a.get('cta_titulo') or 'Quer cuidar do seu coração com clareza?')}</h2>
      <p>{html.escape(a.get('cta_texto') or 'Agende uma consulta para entender seu risco e sair com um plano claro.')}</p>
      <a class="btn btn-ouro" data-agendar="{html.escape(motivo)}" href="#agendar">Agendar consulta</a>
    </aside>
    <p class="aviso-art">Conteúdo informativo. Não substitui a consulta médica. Em caso de dor no peito ou emergência, ligue 192.</p>
  </div>
  <div class="cont">
    <h2 class="rel-tit">Leia também</h2>
    <div class="art-grade">{''.join(card(b, pre) for b in relacionados)}</div>
  </div>
</article>'''
        canon = f'{DOMINIO}/blog/{a["slug"]}/'
        schema = {
            '@context': 'https://schema.org', '@type': 'MedicalWebPage', 'headline': a['h1'],
            'description': a['meta'], 'datePublished': DATA_ISO, 'dateModified': DATA_ISO,
            'about': {'@type': 'MedicalCondition', 'name': a.get('sobre', a['categoria'])},
            'author': {'@type': 'Physician', 'name': 'Dr. Anderson Juliani', 'medicalSpecialty': 'Cardiovascular',
                       'identifier': 'CRM/SC 23.173 · RQE 27.868'},
            'mainEntityOfPage': canon, 'inLanguage': 'pt-BR',
        }
        extra = f'<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>\n'
        fq = faqs(a['corpo'])
        if fq:
            extra += '<script type="application/ld+json">' + json.dumps({
                '@context': 'https://schema.org', '@type': 'FAQPage',
                'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': r}} for q, r in fq]
            }, ensure_ascii=False) + '</script>\n'
        d = blog / a['slug']; d.mkdir(exist_ok=True)
        (d / 'index.html').write_text(pagina(a['title'] + ' · Dr. Anderson Juliani', a['meta'], canon, pre, conteudo, pecas, extra), encoding='utf-8')

    # lista de artigos
    pre = '../'
    lista = f'''<section class="claro conteudos">
  <div class="cont">
    <div class="cab"><span class="olho">Conteúdos</span><h1 class="h1-blog">Cardiologia explicada <em>sem termos difíceis</em></h1>
    <p class="lead">Artigos do Dr. Anderson Juliani sobre pressão, colesterol, exames, esporte e prevenção.</p></div>
    <div class="art-grade">{''.join(card(a, pre) for a in arts)}</div>
  </div>
</section>'''
    (blog / 'index.html').write_text(pagina('Conteúdos · Dr. Anderson Juliani, cardiologista', 'Artigos de cardiologia do Dr. Anderson Juliani: pressão alta, colesterol, exames, esporte e prevenção do infarto.', f'{DOMINIO}/blog/', pre, lista, pecas), encoding='utf-8')

    # cards na página inicial (os 3 primeiros)
    idx = RAIZ / 'index.html'
    s = idx.read_text(encoding='utf-8')
    novo = '<!-- ARTIGOS:INICIO -->\n      <div class="art-grade">' + ''.join(card(a, '') for a in arts[:3]) + '</div>\n      <!-- ARTIGOS:FIM -->'
    s = re.sub(r'<!-- ARTIGOS:INICIO -->[\s\S]*?<!-- ARTIGOS:FIM -->', novo, s)
    idx.write_text(s, encoding='utf-8')
    print(f'{len(arts)} artigos gerados em blog/')


if __name__ == '__main__':
    main(sys.argv[1])
