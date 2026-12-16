# Brief · matérias completas da Passagem de Plantão (beehiiv) · lote 38 a 68

Cada matéria nasce de um post já publicado no Instagram do O Prontuário. A pasta do post (`midia/<data>/<slug>/`) tem `legenda.txt` (texto publicado) e `fontes.md` (fontes já abertas e conferidas). Comece por elas, abra de novo as fontes que for usar e aprofunde com fontes abertas adicionais quando precisar (contexto, números, outro lado). A matéria é mais completa que o post: explica contexto, números, os dois lados, limitações e o que muda para o médico.

Público: médicos brasileiros. Tom: jornalismo de serviço, direto, sem adjetivos, sem conduta clínica para paciente. Português do Brasil. Frases curtas. Nunca inventar número, nome, data ou cargo: só o que estiver em fonte aberta que você leu de verdade. Se não confirmar, não use. Temas políticos: mostrar os dois lados e incluir "O Prontuário não apoia candidatos." quando houver candidato envolvido. Dinheiro: dizer de onde sai e quem recebe. Estudos: desenho, população, números principais com IC, limitações, financiamento. Casos policiais ou judiciais: só o que as fontes dizem, presunção de inocência, sem expor familiares, use "segundo a promotoria/polícia".

Para ler páginas, use curl (a rede está liberada) ou o PubMed. JAMA e alguns sites bloqueiam curl: use o resumo do PubMed.

## Formato obrigatório do arquivo .md (copie a estrutura de `newsletter/2026-11-13/36-santa-casa-recuperacao-judicial.md`; leia esse arquivo antes)

```
# Matéria NN · <tema curto>

- **Editoria:** <Mercado | Carreira e Regulação | Ciência>
- **Título:** <até 95 caracteres, sem ponto final>
- **Subtítulo (linha fina):** <até 150 caracteres>
- **Capa:** capas/NN-<slug>.png
- **Slug:** <slug-curto-sem-acentos>
- **Post de origem:** midia/<data>/<slug>

---

> **Em 30 segundos**
>
> - 4 bullets com os fatos centrais e números

<parágrafo de abertura, 2 a 3 frases, por que isso importa agora>

## <seções> (2 a 4 seções com H2; pelo menos uma tabela markdown quando houver números ou comparação)

## O que isso significa para o médico
- 3 bullets começando em negrito: **Para quem ...**, prático

---

**Fontes**

- [Veículo: título (DD/MM/AAAA)](url)   (4 a 8 fontes; prefira primárias)
```

Tamanho: 700 a 1.100 palavras no corpo. Contextualize no tempo: a matéria vai ao ar em dezembro de 2026, então escreva com datas absolutas ("em 18 de novembro"), não "ontem" ou "nesta terça".

## Capa

Gere a capa com:
`cd /tmp && node /home/claude/prontu-rio.med/kit/capa-newsletter.js /home/claude/prontu-rio.med/newsletter/2026-12-16/capas/NN-<slug>.png "<EDITORIA · TEMA CURTO>" "<parte branca do título da capa>" "<parte verde>" "<data do post por extenso, ex.: 18 de novembro de 2026>" NN`
O título da capa é uma versão curta (até ~70 caracteres no total) e termina com ponto. Se o script disser "ATENCAO", encurte. Abra a imagem (Read) e confira.

## Entrega

Salve em `/home/claude/prontu-rio.med/newsletter/2026-12-16/NN-<slug>.md` e a capa em `capas/`. Não faça commit. Responda só com: número, título, subtítulo, slug, editoria, nº de palavras, URLs que você abriu de verdade, e qualquer dado que não conseguiu confirmar (e por isso ficou de fora).
