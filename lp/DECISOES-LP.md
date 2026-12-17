# LP de campanhas · Dr. Anderson Juliani · decisões (14/12/2026)

Endereço de teste: https://crase-ag.github.io/site-dr-anderson-juliani/lp/
A página está com `noindex`, para não competir com o site institucional no Google.

## As 9 dobras (reunião de 17/12/2026)
Títulos e textos copiados do site, sem reescrever. O layout da LP foi mantido.
1. **Topo**: "Cuido do seu coração para você viver mais e sem medo.", com o texto, o CTA e o aviso de atendimento particular do site. Nas campanhas com `?tema=` o título continua mudando para bater com o anúncio.
2. **Agenda rápida**: "A pressão subiu? O colesterol veio alterado? Não espere meses por uma consulta.", com os sintomas e o alerta de emergência.
3. **Por onde você começa**: as 4 abas do site (Quero prevenir, Pressão ou colesterol alto, Treino ou sou atleta, Já tive infarto ou uso stent). O botão "Qual avaliação é a minha?", no topo, leva até aqui.
4. **Atendimento particular e exames**: os exames feitos no consultório e o bloco do que não é feito.
5. **Avaliações do Google**: 4 depoimentos e a nota, sem link para o Google, para não criar saída.
6. **Esporte**: foto de treino na rua. "Performance de verdade é a que dura a vida toda".
7. **Planos de acompanhamento**: "Um cuidado que vai além da consulta". O botão "Conhecer os planos" rola até a lista dos 8 planos, e cada plano abre o formulário.
8. **Sobre o médico**: as fotos da palestra e dos congressos, a formação e o botão "Agendar consulta".
9. **Agendamento e contato**: os mesmos textos do site, com o formulário.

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
