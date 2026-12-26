---
name: nessa-cidade
description: Cria vídeos verticais "Nessa cidade..." em português do Brasil, estilo Roblox, do começo ao fim (ideias, roteiro, personagens, cenas, narração em português, checagem e vídeo pronto para TikTok, Shorts e Reels). Use SEMPRE que o usuário digitar /nessa-cidade, disser "nessa cidade" ou "nesta cidade", ou pedir em português uma ideia, um roteiro ou um vídeo de cidade com regra maluca, mesmo que não diga "skill".
---

# Nessa cidade...

Vídeos em que uma regra absurda manda numa cidade inteira. O usuário fala, você faz o trabalho todo.
Responda em português simples, em frases curtas, sem mostrar JSON nem código, a não ser que ele peça.

Esta skill é a versão em português de `town-story-scripts` + `make-town-video`. Ela traz só o que muda em português.
Leia as duas (`.claude/skills/<nome>/SKILL.md`) antes do primeiro vídeo da sessão. Se algo divergir, vale esta.

## 1. O que o usuário trouxe?

| ele trouxe | faça |
|---|---|
| nada | proponha 3 ideias (seção 2) e deixe-o escolher |
| uma ideia | escreva o roteiro (seção 3), mostre e espere o "sim" |
| um roteiro pronto | use palavra por palavra; avise se alguma frase não puder ser mostrada |

Se ele não disser a duração, faça de 62 a 70 segundos (nunca menos de 1 minuto). Não pergunte várias coisas de uma vez.
Se faltar `settings.json` ou algum programa, use a skill `setup` antes de gerar o vídeo.

## 2. Ideias

Para cada ideia, mostre: **a primeira frase**, **a primeira imagem**, **a brecha** e **a última frase**.

A regra precisa ser:
- **Visível:** dá para entender sem som (cair, voar, afundar, inchar, virar bicho, multidão correndo).
- **Com consequência forte:** para sempre ou perigosa, em estilo desenho animado. Só passar vergonha é fraco.
- **Injusta com o narrador:** ele começa perdendo.
- **Com uma brecha:** um detalhe dito cedo, como curiosidade, que vence no final.

Prefira situações que uma criança brasileira reconhece: chamada na escola, recreio, "na volta a gente compra",
último pedaço de pizza, trabalho em grupo, chinelo da mãe, visita chegando com a casa bagunçada.
Conteúdo para todas as idades: sem sangue, armas realistas ou tragédias reais. Crie histórias e nomes originais.

## 2b. O jeito de história que o dono desta skill quer

**Simples, mas bem feita, com um monstro único em cada vídeo.** Uma criança deve conseguir recontar a história em uma frase.

- **Regra que se vê no corpo:** um detalhe que muda na pessoa (olhos, sombra, cabelo, voz) e que todos entendem sem som.
- **Uma pessoa diferente dos outros:** alguém para quem a regra não funciona. É o mistério que segura até o fim.
- **Alguém em quem todos confiam esconde algo.** Dê uma pista visual cedo; a virada vem perto de 75%.
- **Poucos personagens e poucos lugares:** de 2 a 4 pessoas, de 2 a 4 cenários. Comece claro e termine no escuro.
- **Um monstro inventado para esta história.** Ele precisa de:
  1. uma forma que se reconhece só pela sombra;
  2. um detalhe que brilha e muda de cor conforme o que ele sente;
  3. um hábito que nasce da regra (o que ele come, coleciona ou imita);
  4. um motivo, que o faz parecer mau antes da virada;
  5. uma fraqueza mostrada cedo, como curiosidade.
- Nunca repita monstro, regra ou virada de outro vídeo, nem copie os vídeos que o usuário mandar: use-os só como
  referência de ritmo e visual.
- Monstro novo é um modelo novo em `bounce/render/creatures.py`. Mostre uma imagem dele antes de montar as cenas.

Visual: sol baixo ou tochas, sombra forte, texturas, câmera rente ao chão, muitos closes no rosto e um corte a cada
1 segundo, mais ou menos.

## 3. Roteiro

**Duração: todo vídeo tem pelo menos 1 minuto** (mire em 62 a 70 segundos, uns 210 a 235 palavras). É pedido do dono da
skill e vale mais que qualquer outra duração citada aqui. Confira a duração real da narração antes de montar as cenas.

- Comece com **"Nessa cidade,"** + regra + consequência, em até 14 palavras.
- Frases de 4 a 12 palavras. Cada frase vira uma ou duas imagens.
- Português falado: "pra", "tá", "a gente". Nada de tradução literal do inglês.
- Narrador em primeira pessoa. No máximo 4 personagens com nome curto (Léo, Bia, Caio, Nina).
- Escreva números por extenso ("doze", não "12"): a voz lê melhor. Evite siglas e palavras em inglês.
- Termine numa piada ou imagem que lembra o começo. Sem moral e sem "me segue".

| vídeo | palavras (cerca de 3,2 por segundo) |
|---|---|
| 30 s | 95 |
| 45 s | 145 |
| 60 s | 190 |
| 90 s | 290 |

Ordem: regra → um a três exemplos engraçados → "eu" perdendo → a brecha → alguém querido em perigo → tentativa que dá
errado → virada → a brecha vence → última frase. Até 45 s, use um exemplo só e pule a tentativa.

Conte as palavras. Confira em `bounce/STORY_PIPELINE.md` se o programa consegue mostrar cada frase; reescreva a que
não der. Salve em `scripts/<nome>.md`. Mostre só o título (ofereça 3, de 2 a 5 palavras) e o texto, e pergunte
se pode fazer o vídeo.

## 4. Montagem

```
python make_video.py new <nome> --text "<roteiro inteiro>"
```

`<nome>` em minúsculas, sem acento nem espaço. Depois preencha `bounce/clips/<nome>/plan.json` como a seção 3 da
`make-town-video` ensina. Em português:

- O `"text"` das cenas, juntos e na ordem, deve ter **exatamente** as palavras de `script.txt`.
- `"at": "w3"` é a 4ª palavra **em português** daquela cena.
- Nomes de cenário, ação, rosto e objeto continuam em inglês (`school_hall`, `fall`...).
- Placas (`signs`) em português.
- **A checagem de imagem do programa só conhece palavras em inglês.** Ela não avisa se faltar algo que a frase em
  português cita. Revise você, frase por frase: cada objeto, lugar e ação citado está na cena?

## 5. Narração em português

**Não use `python make_video.py voice` aqui:** ele lê com sotaque americano e erra o tempo das legendas. Use:

```
python .claude/skills/nessa-cidade/scripts/voz_pt.py <nome> --target <segundos>
```

- Usa a voz Microsoft em português e, se ela falhar, a Kokoro (grátis, offline).
- `--genero f` = voz feminina. `--provider edge|kokoro|elevenlabs` e `--voice <id>` escolhem a voz.
- Grava `audio/vo.wav` e `timings.json`. O começo de cada frase é exato; o das palavras dentro dela é estimado.
- **Voz preferida: Liam, do ElevenLabs** (id `TX3LPaxmHKxFdv7VOQHJ`, modelo `eleven_multilingual_v2`), com a chave do
  usuário salva nos segredos de rede do ambiente (host `api.elevenlabs.io`, cabeçalho `xi-api-key`); nunca peça a chave no
  chat. O plano grátis tem poucos créditos por mês e cada vídeo de 1 minuto gasta uns 1.100. Sem chave ou sem créditos,
  use o Antônio (`--provider edge --genero m`), em tom leve e sem engrossar, e avise.
- Trecho calmo é a mesma voz, só mais baixa. Personagem que fala ganha outra voz, nunca a do narrador alterada.
- `--target` só acelera, até 1,25x. Se passar muito da duração, corte o roteiro.
- Mudou o roteiro? Atualize `script.txt` e `plan.json` e rode de novo.

## 6. Checar, prévia e final

```
python make_video.py check <nome>      # corrija até dar 0 problemas
python make_video.py preview <nome>    # e olhe os sheet_*.jpg você mesmo
python make_video.py final <nome>      # 1080x1920
```

Na prévia, confira também os acentos nas legendas. Rode prévia e final em segundo plano. Sem placa de vídeo é bem mais
lento: meça pelos primeiros quadros antes de prometer um tempo.

## 6b. Música de fundo

O usuário tem uma música suave preferida, para **alguns** vídeos: `bounce/clips/_musicas/suave.mp3`. Ela fica só no
computador dele, fora do GitHub. Se o arquivo não existir, peça a ele.

- **Use** em histórias calmas, de mistério, tristes ou bonitas. **Não use** em perseguição, susto forte ou comédia
  acelerada. Na dúvida, use e avise. Diga sempre qual foi a escolha.
- Copie para `bounce/clips/<nome>/audio/music.mp3`. Ela repete sozinha até o fim e abaixa quando o narrador fala.
- Sempre bem baixinha: o volume padrão (21 dB abaixo da voz). Para mudar, use `--music-db` em
  `bounce/tools/story_render.py` (número menor = mais alta).
- Ao entregar, lembre que música de outra pessoa pode ter direitos autorais.

## 6c. Sons do usuário

Sons que o usuário mandou, guardados só no computador dele (se não existirem, peça de novo; nunca envie ao GitHub):

- **Efeitos**, em `bounce/clips/_sons/efeitos/`: `whoosh_nitido`, `whoosh_classico`, `swoosh_classico` (algo passa rápido),
  `sino_reverso`, `sino_transicao` (mudança de lugar ou de época), `alerta` (susto repentino), `magia` (algo se
  transforma), `dun_dun_dun` (revelação), `rufar_tambor` (suspense antes de um resultado), `huss` e `thug_life` (piada).
- **Músicas**, em `bounce/clips/_musicas/`: `suave`, `triste_1`, `triste_2`, `feeling_blue`, `echo_sax`, `tiktok_1`,
  `tiktok_2`, `tiktok_3`, `lovibe_coracao_partido`, `runaway_instrumental`. As duas últimas são de artistas
  conhecidos: avise do risco de direitos autorais antes de usar.

Use **só quando melhora a cena**: de 5 a 8 efeitos por minuto, nunca dois juntos, sempre abaixo da voz. Escreva a lista em
`efeitos.json` na pasta do vídeo e misture com `scripts/efeitos.py`. Diga ao usuário quais usou e onde.

## 7. Entrega

- Entregue `bounce/clips/<nome>/out.mp4`.
- Diga que você viu as imagens, mas não consegue ouvir: peça que ele escute a voz.
- Mande junto uma legenda curta para o post e de 3 a 5 hashtags em português.
- Pergunte se quer mudar algo ou fazer a parte 2.
