# O Prontuário · Manual da rotina diária

Este manual é lido pela tarefa agendada que produz e publica os posts do @oprontuario.med. Siga à risca.

## Peças do sistema

| Peça | Onde | Para quê |
| --- | --- | --- |
| Repositório | `mindmed0123/prontu-rio.med` | Kit de produção (`kit/`) e imagens publicadas (`midia/AAAA-MM-DD/<slug>/`) |
| Chat da produção | A conversa da tarefa diária | Pedro aprova, pede ajuste ou sugere tema **no chat**. O ClickUp não é mais usado. |
| Windsor.ai | Conector `instagram`, conta `17841417732167045` | Publica no Instagram e serve de histórico do que já saiu |
| Link público das imagens | `https://raw.githubusercontent.com/mindmed0123/prontu-rio.med/main/<caminho>` | A API do Instagram exige URL pública de JPEG |
| Sugestões de tema | `kit/sugestoes.md` | Temas pedidos pelo Pedro, com prioridade. Ao usar um, apague a linha e anote "virou post de DD/MM" no commit. |

Cada post fica em `midia/AAAA-MM-DD/<slug>/`: as imagens, `legenda.txt` (texto exato a publicar) e `fontes.md`.

## Identidade visual (não negociável)

- **Fonte da marca:** Instrument Serif, a mesma do P do logo. Todo título e todo "O Prontuário" usam essa fonte. Texto corrido em Inter Tight. Rótulos pequenos em JetBrains Mono.
- **Cores:** tinta `#0E1A1F`, papel `#F3F0E8`, verde `#2EC4A6`, verde escuro `#1F7A6A`.
- **Carrossel:** sempre pelo `template-carrossel.html` via `gen.py`. Não altere CSS, classes ou ordem. A tarja do meio da capa usa a itálica da mesma família, como no template aprovado.
- **Imagens em alta resolução, sem ampliar.** O `gen.py` imprime `scale`: precisa ser ≤ 1 em todas as imagens. Se passar de 1, troque a foto.
- **Capa chamativa:** político, autoridade ou rosto conhecido ligado ao tema sempre que houver foto livre (Agência Senado, STF, Câmara, Planalto no Flickr). Senão, uma foto forte e específica do tema.
- Nada de rosto coberto pelas tarjas da capa (elas ocupam de y≈860 a y≈1165). Logo "O Prontuário" no topo precisa ficar legível; use `topshade` ou estenda o fundo.

## Fotos: licença e origem

- **Permitido:** Flickr com licença 4, 5, 9, 10, 11, 12 (CC BY, CC BY-SA, CC0, domínio público); Pexels; Wikimedia Commons com licença livre; NIH/NIAID (domínio público).
- **Proibido:** licença 0 (todos os direitos reservados), NC (não comercial), imagens de veículos de imprensa, Google Imagens.
- **Flickr:** `python3 kit/flickr.py <pasta> <url-da-foto>...` baixa pelo proxy `i0.wp.com` (o Flickr bloqueia download direto) e imprime a licença.
- **Pexels:** `https://images.pexels.com/photos/ID/pexels-photo-ID.jpeg?auto=compress&cs=tinysrgb&w=2600`.
- **Commons:** `https://i0.wp.com/upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{nome}?w=3000`, com `h = md5(nome_com_underscores)`.
- Busca: use a busca do Flickr (`flickr.com/search/?text=...&license=4,5,9,10,11,12`), Pexels ou a API do Commons. Confira visualmente cada foto antes de usar: o tema tem de bater (já houve foto rotulada errada no Commons).
- Crédito das fotos sempre no fim da legenda.

## Rigor editorial

- Notícias das últimas 48 horas, com fonte primária aberta e lida: resolução, artigo, comunicado oficial ou veículo sério (Folha, Estadão, Valor, O Globo, Poder360, Agência Senado, Agência Câmara, Futuro da Saúde, Medicina S/A, JAMA, NEJM, Lancet, BMJ, PubMed).
- Confira cada número, nome, cargo e data na fonte. Se não confirmar, não use. Exemplo de erro já cometido: chamar de "médico" um senador que não é médico.
- Temas políticos: mostrar os dois lados e incluir "O Prontuário não apoia candidatos."
- Nunca dar conduta clínica para paciente. O público é médico.
- Não repetir tema publicado nos últimos 14 dias. Consulte o feed real: Windsor `get_data`, connector `instagram`, conta `17841417732167045`, campos `timestamp` e `media_caption`, `date_preset` `last_14dT`.

## Mix diário (5 posts)

1. Carrossel de notícia · Carreira e Regulação (CFM, CRM, honorários, residência, Enamed)
2. Carrossel de notícia · Mercado (SUS, ANS, hospitais, operadoras, política de saúde)
3. Carrossel "estudo em 1 minuto" · Ciência (artigo recente, com números e limitações)
4. Carrossel de notícia · o tema mais forte do dia, de qualquer editoria (de preferência delicado ou viral, com rigor)
5. Quiz do plantão ou "número do dia", em carrossel de 2 slides (modelos em `kit/exemplos/posts-simples-quiz-numero.html`, renderizados por `kit/render-posts.js`)

Se houver tema em `kit/sugestoes.md`, priorize-o e remova a linha depois de usar.

Horários de publicação: 07h, 10h, 12h, 17h e 20h. Distribua os 5 posts nesses horários, o mais forte às 12h.

## Como produzir cada carrossel

1. Escreva capa (3 tarjas curtas), 3 slides (manchete até ~65 caracteres, texto até ~200 caracteres) e a legenda (gancho na primeira linha, contexto, pergunta para comentários, "Link na bio", créditos, 6 a 8 hashtags, sempre `#oprontuario`).
2. Baixe as fotos para uma pasta de trabalho.
3. Monte o JSON como em `kit/exemplos/` e rode:
   ```
   python3 kit/gen.py config.json
   cd <pasta com node_modules do playwright> && node kit/render-carrossel.js /tmp/carrossel.html <pasta-de-saida>
   ```
   Saída: 5 PNG 1080x1350. `render-carrossel.js` imprime as alturas de título e texto; título com mais de 2 linhas (altura > 130) deve ser encurtado.
4. Olhe cada slide renderizado (capa inteira em tamanho real). Corrija enquadramento e texto até ficar no padrão.
5. Converta para JPEG qualidade 95 (`subsampling=0`), menos de 8 MB cada, salve em `midia/AAAA-MM-DD/<slug>/01-capa.jpg` etc., junto com `legenda.txt` e `fontes.md`. Faça commit e push.
6. Confirme que cada URL raw responde `200 image/jpeg`.

## Reels: 3 modelos fixos, em rodízio

> **SUSPENSO desde 17/12/2026, a pedido do Pedro ("pode parar de postar reels, eles não estão dando certo").** Não produza nem publique reels, nem o story do reel. Cada post vira só carrossel + story do carrossel. As instruções abaixo ficam guardadas para quando o Pedro pedir a volta.

Cada reel sai num de três modelos fixos, todos em 1080x1920 e renderizados com `node kit/reel/render-reel.js <html> <saida.mp4> 30`. Os modelos se intercalam na ordem A → B → C → A…, seguindo a ordem dos horários do dia, e o rodízio continua de um dia para o outro: veja em `kit/reel/rodizio.md` qual foi o modelo do último reel e comece pelo seguinte; depois de produzir, atualize o arquivo. Nunca use o mesmo modelo em dois reels seguidos.

| Modelo | Visual | Gerador | Exemplo | Melhor para |
| --- | --- | --- | --- | --- |
| A · Painel de dados | Fundo liso tinta/papel, contadores e barras animadas | `python3 kit/reel/gen-reel.py cfg.json saida.html` | `kit/reel/exemplos/modelo-a/` | Números fortes, comparações |
| B · Foto e manchete | Foto em tela cheia com zoom lento, selo verde e manchete em blocos; fecho em fundo verde | `python3 kit/reel/gen-reel-bc.py cfg.json saida.html` com `"modelo":"B"` | `kit/reel/exemplos/modelo-b/` | Notícia, política, temas com rosto ou cena |
| C · Editorial tipográfico | Papel, barra de progresso de story, índice 01/02/03 gigante em itálico, manchete em serifa palavra a palavra | `python3 kit/reel/gen-reel-bc.py cfg.json saida.html` com `"modelo":"C"` | `kit/reel/exemplos/modelo-c/` | Estudo em 1 minuto, explicação passo a passo |

- Modelo B: fotos com as mesmas regras de licença; o gerador imprime `scale`, que precisa ser ≤ 1 (do Pexels, baixe com `?h=2400` as fotos horizontais). Manchete em até 3 linhas, separadas por `|`.
- Modelo C: 3 cenas; uma palavra em `<i>` por manchete, no máximo.
- **Todo carrossel do dia ganha um reel**, inclusive o quiz (o reel do quiz faz a pergunta e manda para o carrossel; nunca entrega a resposta).
- **Música:** 12 faixas fixas da Mixkit (licença gratuita para redes sociais, sem crédito obrigatório), em rodízio próprio 01 → 12 → 01… (veja e atualize `kit/reel/rodizio.md`, que registra a faixa de cada reel para medir desempenho). Renderize o reel sem som e aplique a música com `sh kit/reel/add-musica.sh <mudo.mp4> kit/reel/musicas/<faixa>.mp3 midia/.../reel.mp4`. Não use música de outras fontes sem licença.
- Salve como `midia/AAAA-MM-DD/<slug>/reel.mp4` + `legenda-reel.txt` e atualize `kit/reel/rodizio.md` (modelo e música).

## Stories

Todo carrossel e todo reel publicado vai para o story logo depois de publicado.
- Carrossel: gere a arte 1080x1920 a partir da capa com `node kit/story.js midia/.../01-capa.jpg /tmp/story.png "Novo no feed"` (no quiz, use `01-pergunta.jpg` e o rótulo "Quiz do plantão"), converta para JPEG (`story.jpg` na pasta do post) e publique com `create_story` e `image_url`.
- Reel: publique o próprio `reel.mp4` com `create_story` e `video_url`.
- Story não tem legenda e some em 24 horas.

## Aprovação no chat (sem ClickUp)

O ClickUp não é mais usado. A aprovação acontece no chat da própria tarefa de produção.

1. Ao terminar, mande no chat, post por post, na ordem dos horários: as imagens (SendUserFile, uma prévia por post com os slides lado a lado) e, numa mensagem (SendUserMessage), horário, título, legenda exata e fontes.
2. Mande ao Pedro uma notificação curta (PushNotification) listando os 5 posts e horários, dizendo que a aprovação é no chat.
3. Espere a resposta do Pedro no chat. Ele pode:
   - **Aprovar** (todos ou alguns): para cada post aprovado, agende a publicação com `send_later` no horário dele (fuso de São Paulo). Se o horário já passou, publique na hora.
   - **Pedir ajuste**: refaça o post, faça novo commit e push, mande a nova prévia e espere a aprovação.
   - **Descartar** ou **trocar horário**: siga o pedido.
4. Nunca publique o que o Pedro não aprovou no chat. Sem resposta, nada é publicado.

## Publicação

Para cada post aprovado, agende com `send_later` a publicação do carrossel no horário dele, seguida do story do carrossel. Reels estão suspensos (veja a seção de reels).

No horário agendado do carrossel:
1. Leia `midia/AAAA-MM-DD/<slug>/legenda.txt` (do repositório no GitHub) e monte as URLs raw das imagens, na ordem dos nomes de arquivo.
2. Antes de publicar, confira no Windsor (`get_data`, campos `timestamp` e `media_caption`, `date_preset` `last_1dT`) que o post ainda não está no feed, para nunca publicar duas vezes.
3. Publique com Windsor `execute_action`: connector `instagram`, account `17841417732167045`, action `create_carousel_post` (ou `create_image_post` para imagem única), params `image_urls` e `caption`.
4. Publique o story do carrossel (`create_story` com a URL raw de `story.jpg`).
5. (Suspenso enquanto os reels estiverem suspensos.) No horário do reel (30 min depois), confira de novo o feed, publique `reel.mp4` com `create_video_post` (`video_url` = URL raw do GitHub, `caption` = `legenda-reel.txt`, `share_to_feed` true) e em seguida o story com `create_story` e o mesmo `video_url`.
6. Se der certo, avise no chat com os media ids. Se der erro, mande notificação ao Pedro com o erro. Erro de permissão do Instagram significa reconectar em `onboard.windsor.ai/app/instagram` pela opção "Connect with Facebook instead", o que só o Pedro pode fazer.
