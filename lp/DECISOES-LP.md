# LP de campanhas · Dr. Anderson Juliani · decisões (14/12/2026)

Endereço de teste: https://crase-ag.github.io/site-dr-anderson-juliani/lp/
A página está com `noindex`, para não competir com o site institucional no Google.

## As 6 dobras
1. **Topo**: o título muda conforme a campanha. Logo abaixo vêm quatro pontos: horário na mesma semana, particular, exames no consultório e planos de 6 ou 12 meses. Depois a nota 5,0 do Google e uma foto real.
2. **Atendimento rápido + o que você encontra no consultório**: primeiro um bloco escuro com "não espere meses", os sintomas e o aviso de emergência (192). Depois ECG, MAPA e Holter, e o bloco vermelho do que não é feito. Juntamos as duas partes numa dobra para manter 6 no total. O horário rápido é o argumento mais forte contra o convênio, por isso fica logo depois do topo.
3. **Esporte**.
4. **Planos de Cuidado**: o mesmo texto do site (6 ou 12 meses, nutricionista, educação física, canal direto), os 3 passos e os 8 planos. Cada plano abre o formulário com o motivo "Plano de acompanhamento" e registra qual plano foi tocado (origem `plano-...`). Não há link para a página do plano, para não criar saída.
5. **Quem atende**: foto de palestrante no congresso, a frase sobre o atendimento particular, 4 linhas de formação, CRM, RQE e 2 avaliações reais do Google.
6. **Onde fica**: endereço, horário e mapa, com o formulário ao lado.

(17/12/2026) Incrementada com as informações-chave do site, sem passar de 6 dobras.

Sem menu, sem Instagram, sem blog e sem links para fora. O único link é o de Privacidade (exigência da LGPD), que abre em outra aba.

## Título por campanha (`?tema=`)
A página aceita só esta lista fechada. Sem o parâmetro, vale o texto de consulta.

| Campanha | URL final | O que muda |
|---|---|---|
| Consultas (Google) | /lp/ | Texto padrão de consulta |
| Exames (Google) | /lp/?tema=exames | Título sobre ECG, MAPA e Holter. Motivo "Exame" já marcado |
| Pressão / colesterol (Google) | /lp/?tema=pressao | Título de tratamento de pressão e colesterol |
| Check-up | /lp/?tema=checkup | Título de check-up. Motivo "Prevenção e check-up" |
| Esporte | /lp/?tema=esporte | Título de avaliação para treinar. A dobra de esporte sobe para o 2º lugar |
| Plano de acompanhamento | /lp/?tema=acompanhamento | Título do plano. A dobra do plano sobe para o 2º lugar |

O texto do botão principal e o motivo já marcado no formulário acompanham o tema.

## Formulário
- A ordem agora é **O que você procura? → nome → WhatsApp**. A pergunta de qualificação vem primeiro porque dá menos atrito.
- Junto do formulário, a frase "Atendimento particular, sem convênio" faz o filtro.
- Ao enviar: os dados vão para o CRM (`ENDPOINT` em assets/site.js, ainda vazio) e a pessoa segue para o WhatsApp do consultório.
- O CRM recebe também `pagina_tipo: "lp"`, o `event_id` e a origem (UTMs, gclid, gbraid, wbraid, fbclid e tema). A origem fica guardada por 90 dias no navegador.

## Rastreamento
- dataLayer:
  - `lp_form_inicio` (primeiro clique no formulário);
  - `generate_lead` (envio), com `event_id` para deduplicar Pixel e CAPI.
- **O motivo não vai para os eventos**: dado clínico não pode ir para o pixel (regra da ficha).
- **O GTM-WB6S5P9T ainda não foi instalado**, só ficou o comentário no `<head>`. Instalar quando a LP estiver no domínio do consultório, para não contar conversão de teste no github.io.

## Regras do CFM e da ficha aplicadas
- CRM e RQE no topo, no selo e no rodapé.
- Sem promessa de resultado e sem prazo de agenda.
- Sem preço do plano.
- Avaliações reais, com nome e inicial do sobrenome.
- Não usa "cardiologista do esporte", porque o RQE de esporte ainda não foi confirmado. A página fala em "avaliação para quem treina".
- Títulos sem itálico e sem palavra em outra cor (padrão visual da ficha).

## Pendências antes de veicular
- [ ] Dr. Anderson validar a página: lista de exames, textos e avaliações.
- [ ] Confirmar se exame pode ser agendado sem consulta. Se puder, o tema "exames" pode dizer isso.
- [ ] URL do CRM no `ENDPOINT`.
- [ ] Publicar no domínio do consultório e instalar o GTM.
- [ ] Trocar as URLs finais dos anúncios pelas da tabela acima.

## Hipóteses de teste A/B
1. Formulário no topo da página no computador, ao lado do título, contra o modelo atual (botão que abre o formulário).
2. No tema "consulta", título atual ("sem pressa e com um plano claro") contra frase das avaliações ("explica com clareza e passa segurança").
3. No tema "exames", dobra de exames no 2º lugar (atual) contra a dobra de esporte, para ver se o público de exame também clica no esporte.
