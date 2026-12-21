"""Gera as páginas internas acompanhamento/ e exames/ no visual do site.

Uso: python _ferramentas/gerar_paginas.py
Cabeçalho, rodapé, formulário e ícones vêm do index.html (como nos artigos).
Para mudar um texto, edite as listas abaixo e rode de novo.
"""
import html
from gerar_artigos import RAIZ, DOMINIO, pecas_do_site, pagina

e = html.escape
MOTIVO_PLANO = 'Plano de acompanhamento'

# ---------------------------------------------------------------- PLANOS
OFERECE = [
    'Consultas cardiológicas periódicas',
    'Planejamento terapêutico individualizado',
    'Acompanhamento e ajuste das medicações',
    'Acompanhamento com nutricionista',
    'Orientação com profissional de educação física',
    'Avaliação da composição corporal por bioimpedância, quando indicada',
    'Avaliação e acompanhamento dos exames cardiovasculares',
    'Definição e monitoramento de metas de saúde',
    'Canal direto de comunicação para dúvidas sobre o tratamento, conforme as regras do programa',
    'Educação em saúde para entender a doença e seguir o tratamento',
]

PLANOS = [
    ('hipertensao', 'Controle da Hipertensão Arterial', None,
     'Para quem tem pressão alta e quer controlá-la de forma adequada, reduzindo o risco de complicações cardiovasculares.',
     ['Monitoramento dos níveis de pressão arterial', 'Individualização e ajuste das medicações',
      'Orientação para medir a pressão em casa', 'Estratégias nutricionais para controle da hipertensão',
      'Orientação para a prática segura de exercícios físicos', 'Avaliação de possíveis repercussões da hipertensão em outros órgãos']),
    ('colesterol', 'Controle do Colesterol e da Aterosclerose', 'Gordura nas artérias',
     'Para quem tem colesterol elevado, predisposição genética ou placas de aterosclerose.',
     ['Avaliação individualizada do risco cardiovascular', 'Definição de metas de colesterol',
      'Acompanhamento dos marcadores laboratoriais', 'Otimização do tratamento medicamentoso',
      'Estratégias nutricionais e mudanças no estilo de vida', 'Prevenção de infarto e acidente vascular cerebral']),
    ('coronaria', 'Doença Arterial Coronariana', 'Depois de um infarto',
     'Para quem tem diagnóstico de doença coronariana, histórico de infarto, angioplastia com stent ou cirurgia de revascularização do miocárdio.',
     ['Prevenção de novos eventos cardiovasculares', 'Otimização do tratamento cardiológico',
      'Controle rigoroso dos fatores de risco', 'Acompanhamento da capacidade funcional',
      'Orientação para o retorno seguro às atividades físicas', 'Encaminhamento para reabilitação cardiovascular, quando indicada']),
    ('insuficiencia', 'Insuficiência Cardíaca', None,
     'Para quem precisa de acompanhamento especializado e contínuo no tratamento da insuficiência cardíaca.',
     ['Introdução e otimização das medicações', 'Monitoramento dos sintomas e sinais de descompensação',
      'Acompanhamento do peso, da pressão arterial e da frequência cardíaca', 'Avaliação da evolução da função cardíaca',
      'Orientação nutricional individualizada', 'Orientação para atividade física conforme a condição clínica',
      'Estratégias para reduzir o risco de internações e melhorar a qualidade de vida']),
    ('fibrilacao', 'Fibrilação Atrial', None,
     'Para quem tem diagnóstico de fibrilação atrial e precisa de acompanhamento especializado para controlar a arritmia e prevenir complicações.',
     ['Monitoramento da arritmia e dos sintomas', 'Avaliação das estratégias de controle do ritmo e da frequência cardíaca',
      'Avaliação do risco de acidente vascular cerebral', 'Acompanhamento do tratamento anticoagulante, quando indicado',
      'Controle dos fatores de risco associados à arritmia', 'Orientação para a prática segura de atividade física']),
    ('obesidade', 'Obesidade e Saúde Cardiometabólica', None,
     'Para quem tem sobrepeso ou obesidade, uma doença crônica que pede tratamento contínuo. O plano é multidisciplinar: o cardiologista conduz o tratamento junto com nutricionista e profissional de Educação Física, para melhorar a saúde metabólica e diminuir o risco de doenças cardiovasculares.',
     ['Avaliação do risco cardiovascular e metabólico', 'Acompanhamento da composição corporal',
      'Tratamento individualizado da obesidade, conduzido pelo cardiologista', 'Tratamento medicamentoso, quando indicado',
      'Acompanhamento com nutricionista para a orientação alimentar',
      'Acompanhamento com profissional de Educação Física para orientar as atividades físicas e preservar a massa muscular',
      'Controle dos fatores de risco cardiometabólicos']),
    ('esporte', 'Cardiologia do Esporte e Performance', None,
     'Para atletas amadores e profissionais, e para quem quer começar ou intensificar os exercícios com segurança para o coração.',
     ['Avaliação cardiovascular individualizada', 'Estratificação do risco associado à prática esportiva',
      'Avaliação da capacidade funcional e cardiorrespiratória', 'Orientação sobre intensidade e segurança do treinamento',
      'Acompanhamento nutricional e físico', 'Avaliação da evolução da saúde cardiovascular ao longo dos treinamentos']),
    ('prevencao', 'Prevenção Cardiovascular e Longevidade', None,
     'Para quem quer cuidar da saúde de forma preventiva, mesmo sem sintomas ou doença do coração diagnosticada.',
     ['Identificação precoce dos fatores de risco cardiovascular', 'Avaliação individualizada do risco de desenvolver doenças cardíacas',
      'Acompanhamento dos indicadores de saúde', 'Construção de hábitos de vida saudáveis',
      'Melhora da capacidade física e da saúde metabólica', 'Planejamento de saúde cardiovascular a longo prazo']),
]


def botao(rotulo, origem, classe='btn btn-ouro', motivo=MOTIVO_PLANO):
    return f'<a class="{classe}" data-agendar="{e(motivo)}" data-origem="{origem}" href="#agendar">{e(rotulo)}</a>'


def planos_html(pre):
    oferece = ''.join(f'<li><svg class="i"><use href="#i-check"/></svg><span>{e(x)}</span></li>' for x in OFERECE)
    indice = ''.join(f'<a href="#plano-{s}"><span>{n:02d}</span>{e(t)}</a>' for n, (s, t, *_ ) in enumerate(PLANOS, 1))
    cards = ''
    for n, (slug, tit, apelido, para, itens) in enumerate(PLANOS, 1):
        ap = f'<small class="apelido">“{e(apelido)}”</small>' if apelido else ''
        li = ''.join(f'<li>{e(x)}</li>' for x in itens)
        cards += f'''
      <article class="plano rv" id="plano-{slug}">
        <div class="plano-cab"><span class="num">{n:02d}</span><div><h3>{e(tit)}</h3>{ap}</div></div>
        <p class="para-quem">{e(para)}</p>
        <b class="trab">O que trabalhamos</b>
        <ul>{li}</ul>
        {botao('Quero este plano', 'plano-' + slug, 'btn btn-linha')}
      </article>'''
    return f'''<section class="pg-hero">
  <div class="cont">
    <nav class="trilha" aria-label="Você está em"><a href="{pre}">Início</a> › Planos de acompanhamento</nav>
    <div class="pg-hero-grade">
      <div>
        <span class="olho">Planos de Cuidado em Cardiologia</span>
        <h1>Um cuidado que vai além da consulta</h1>
        <p class="lead">Cuidar do coração exige continuidade, planejamento e acompanhamento especializado. Os planos oferecem assistência individualizada, com acompanhamento cardiológico, orientação nutricional e atividade física.</p>
        <p class="lead">Em programas de <b>6 ou 12 meses</b>, o trabalho é prevenir doenças cardiovasculares, controlar as que já foram diagnosticadas e construir uma vida mais saudável, ativa e longeva.</p>
        <div class="acoes">{botao('Agendar avaliação cardiológica', 'pg-acomp-topo', 'btn btn-zap')}<a class="btn btn-linha" href="#planos">Ver os 8 planos</a></div>
      </div>
      <figure class="pg-foto"><img src="{pre}assets/acolhimento-paciente.webp" alt="Dr. Anderson Juliani conversando com paciente no consultório" width="900" height="1125" fetchpriority="high"></figure>
    </div>
  </div>
</section>

<section class="claro oferece-sec">
  <div class="cont">
    <div class="cab rv"><span class="olho">Em todos os planos</span><h2>O que os planos oferecem</h2></div>
    <ul class="oferece rv">{oferece}</ul>
    <div class="equipe rv">
      <div><b>Cardiologista</b><span>Consultas periódicas, metas, exames e ajuste das medicações.</span></div>
      <div><b>Nutricionista</b><span>Planejamento alimentar alinhado ao tratamento do coração.</span></div>
      <div><b>Educação física</b><span>Orientação para se exercitar com segurança e constância.</span></div>
    </div>
  </div>
</section>

<section class="planos-sec" id="planos">
  <div class="cont">
    <div class="cab rv"><span class="olho">Conheça os planos</span><h2>Oito programas, um para cada momento de vida</h2>
      <p class="lead">Na consulta de avaliação, o Dr. Anderson indica qual programa é o mais adequado para o seu caso.</p></div>
    <nav class="indice rv" aria-label="Planos">{indice}</nav>
    <div class="planos">{cards}
    </div>
  </div>
</section>

<section class="acomp como-sec">
  <div class="cont">
    <div class="cab rv"><span class="olho">Como começar</span><h2>Do primeiro contato ao acompanhamento</h2></div>
    <div class="como rv">
      <div><span>1</span><h3>Avaliação cardiológica</h3><p>Uma consulta completa define o seu ponto de partida, os seus riscos e as suas metas.</p></div>
      <div><span>2</span><h3>Escolha do programa</h3><p>Você recebe a indicação do plano mais adequado, de 6 ou 12 meses.</p></div>
      <div><span>3</span><h3>Acompanhamento</h3><p>Consultas periódicas, nutricionista, educação física e canal direto para dúvidas sobre o tratamento.</p></div>
    </div>
  </div>
</section>

<section class="pg-fim">
  <div class="cont">
    <h2>Sua saúde merece mais do que consultas pontuais</h2>
    <p class="lead">Conheça os planos de acompanhamento e descubra qual programa combina com o seu momento de vida. Atendimento particular, presencial em Balneário Camboriú ou online.</p>
    {botao('Agendar avaliação cardiológica', 'pg-acomp-fim', 'btn btn-zap')}
  </div>
</section>'''


# ---------------------------------------------------------------- EXAMES
EXAMES = [
    ('ecg', 'i-pulso', 'Eletrocardiograma', 'ECG', 'Cerca de 10 minutos, no consultório',
     'Registra a atividade elétrica do coração por alguns segundos, com eletrodos colocados no peito, nos braços e nas pernas. É rápido, indolor e não usa radiação.',
     ['Check-up e avaliação do risco cardiovascular', 'Palpitações, falta de ar ou tontura',
      'Antes de começar ou intensificar exercícios', 'Acompanhamento de pressão alta e de remédios que agem no coração'],
     ['Use roupa que facilite expor o peito', 'Evite cremes ou óleos no tórax no dia do exame', 'Não precisa de jejum'],
     None),
    ('mapa', 'i-pressao', 'MAPA 24 horas', 'Monitorização ambulatorial da pressão arterial', '24 horas, com a sua rotina normal',
     'Um aparelho pequeno, preso à cintura e ligado a uma braçadeira no braço, mede a pressão várias vezes ao longo do dia e durante o sono. Mostra como a pressão se comporta fora do consultório.',
     ['Confirmar o diagnóstico de pressão alta', 'Identificar a hipertensão do avental branco ou a mascarada',
      'Ver se o tratamento está controlando a pressão nas 24 horas', 'Avaliar a pressão durante a noite'],
     ['Vá com roupa de manga larga', 'Mantenha a rotina normal e anote atividades, sintomas e horários de remédio',
      'Não é possível tomar banho com o aparelho', 'Durante as medidas, deixe o braço parado e relaxado'],
     'mapa-24-horas-o-que-e'),
    ('holter', 'i-holter', 'Holter 24 horas', 'Registro contínuo do ritmo cardíaco', '24 horas, com a sua rotina normal',
     'Eletrodos no peito ficam ligados a um gravador pequeno, que registra todos os batimentos do coração durante 24 horas. Flagra alterações que um exame curto não pega.',
     ['Palpitações, coração acelerado ou falhando', 'Tontura ou desmaio sem causa definida',
      'Investigar e acompanhar arritmias', 'Avaliar o efeito do tratamento no ritmo do coração'],
     ['Use roupa confortável, que cubra os eletrodos', 'Anote horários e o que sentiu, se tiver sintomas',
      'Não é possível tomar banho com o aparelho', 'Mantenha suas atividades de sempre'],
     None),
]


def exames_html(pre):
    indice = ''.join(f'<a href="#{s}"><svg class="i"><use href="#{ic}"/></svg>{e(t)}</a>' for s, ic, t, *_ in EXAMES)
    blocos = ''
    for slug, ic, tit, sub, dur, oque, quando, prep, artigo in EXAMES:
        q = ''.join(f'<li>{e(x)}</li>' for x in quando)
        p = ''.join(f'<li>{e(x)}</li>' for x in prep)
        art = f'<a class="ler" href="{pre}blog/{artigo}/">Ler o artigo completo sobre o exame</a>' if artigo else ''
        blocos += f'''
    <article class="ex-det rv" id="{slug}">
      <div class="ex-cab">
        <div class="ic"><svg class="i"><use href="#{ic}"/></svg></div>
        <div><h2>{e(tit)}</h2><span class="sub">{e(sub)}</span></div>
        <span class="dur"><svg class="i"><use href="#i-relogio"/></svg>{e(dur)}</span>
      </div>
      <p class="oque">{e(oque)}</p>
      <div class="ex-cols">
        <div><b>Quando é indicado</b><ul>{q}</ul></div>
        <div><b>Como se preparar</b><ul>{p}</ul></div>
      </div>
      <div class="ex-acoes">{botao('Agendar ' + tit.split(' ')[0] if slug != 'ecg' else 'Agendar eletrocardiograma', 'exame-' + slug, 'btn btn-ouro', 'Exame (ECG, MAPA ou Holter)')}{art}</div>
    </article>'''
    return f'''<section class="pg-hero">
  <div class="cont">
    <nav class="trilha" aria-label="Você está em"><a href="{pre}">Início</a> › Exames</nav>
    <div class="pg-hero-grade">
      <div>
        <span class="olho">Exames no consultório</span>
        <h1>ECG, MAPA e Holter em Balneário Camboriú</h1>
        <p class="lead">Os três exames são feitos no próprio consultório, com quem vai interpretar o resultado e explicar o que ele significa para você. Atendimento particular, sem convênio.</p>
        <nav class="indice-ex" aria-label="Exames">{indice}</nav>
      </div>
      <figure class="pg-foto"><img src="{pre}assets/aferindo-pressao.webp" alt="Dr. Anderson Juliani medindo a pressão de um paciente" width="900" height="1125" fetchpriority="high"></figure>
    </div>
  </div>
</section>

<section class="claro exames-sec">
  <div class="cont">{blocos}
    <p class="aviso-art">As orientações de preparo são gerais. A equipe confirma os detalhes no agendamento.</p>
  </div>
</section>

<section class="antes nao-sec">
  <div class="cont">
    <div class="nao-ex rv">
      <h3>O que não fazemos</h3>
      <div class="nao-grade">
        <div><small>Exame de esforço</small><ul><li>Teste ergométrico (esteira)</li></ul></div>
        <div><small>Exames de imagem</small><ul><li>Cintilografia</li><li>Ressonância cardíaca</li><li>Angiotomografia</li></ul></div>
        <div><small>Outros exames</small><ul><li>Cateterismo</li><li>VOP (velocidade de onda de pulso)</li></ul></div>
        <div><small>Crianças</small><ul><li>Cardiologia pediátrica. Atendemos só adultos.</li></ul></div>
      </div>
      <p>Quando algum desses for necessário, você recebe a indicação na consulta e faz no local de sua preferência.</p>
    </div>
  </div>
</section>

<section class="pg-fim">
  <div class="cont">
    <h2>Precisa de um desses exames?</h2>
    <p class="lead">Deixe seus dados e continue pelo WhatsApp com a equipe do consultório.</p>
    {botao('Agendar exame ou consulta', 'pg-exames-fim', 'btn btn-zap', 'Exame (ECG, MAPA ou Holter)')}
  </div>
</section>'''


def main():
    pecas = pecas_do_site()
    pre = '../'
    paginas = [
        ('acompanhamento', 'Planos de acompanhamento cardiológico · Dr. Anderson Juliani',
         'Planos de Cuidado em Cardiologia de 6 ou 12 meses em Balneário Camboriú: hipertensão, colesterol, infarto, insuficiência cardíaca, fibrilação atrial, obesidade, esporte e prevenção.',
         planos_html(pre)),
        ('exames', 'ECG, MAPA e Holter em Balneário Camboriú · Dr. Anderson Juliani',
         'Eletrocardiograma, MAPA 24 horas e Holter 24 horas no consultório do Dr. Anderson Juliani, cardiologista em Balneário Camboriú. Como funciona, quando é indicado e como se preparar.',
         exames_html(pre)),
    ]
    for slug, titulo, desc, conteudo in paginas:
        d = RAIZ / slug; d.mkdir(exist_ok=True)
        (d / 'index.html').write_text(pagina(titulo, desc, f'{DOMINIO}/{slug}/', pre, conteudo, pecas, og_tipo='website'), encoding='utf-8')
    print('acompanhamento/ e exames/ gerados')


if __name__ == '__main__':
    main()
