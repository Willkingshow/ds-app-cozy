# Brief — melhorar o 3D do app cozy DoggyShine (para contratar o Claude)

Preparado em 27/12/2026 a pedido de William. Nada contratado ainda; este pacote é para ele entregar ao Claude e pedir orçamento/prova.

## O pedido em uma frase

Refazer/refinar a cena 3D do app para ficar **o mais próximo possível da animação do vídeo de referência** — ilustração pintada, suave, em camadas, com sensação de pintura viva — **e não formas geométricas** (cones, esferas e caixas estilizadas de jogo low-poly). Palavras do William em 27/12/2026: "a ideia do 3d era ficar o mais próximo possível daquela animação do vídeo, e não formas geométricas".

## Referência

- Vídeo de referência: reels do planner cozy "Maya" analisados em 26/12/2026 (`~/workspace/videos-analise-20261226/analise.md`, IDs DhZOxCNB4Fy e DhI8EhXSVLr).
- Imagens enviadas por William em 27/12/2026, em `assets/reference/`:
  - `referencia-diorama-pintado.png`: alvo visual da cena — diorama pintado detalhado, casinha, jardim denso, lago, cercas, pedras, flores e árvores orgânicas.
  - `referencia-ui-petgarden-tags.png`: referência de UI/composição — jardim grande, painel de cuidados, nível/XP, humor e status da coleira. **PetGarden não é nome fechado**; marca segue direção DS + natureza.
- O que importa: pintura em camadas com profundidade, detalhe rico sem poluição, cores quentes/suaves, bordas macias, luz acolhedora, movimento lento e pet integrado. O diferencial é a **sensação**, não só a função.
- Não copiar arte, nome ou layout literal das referências: mesmo clima/qualidade, mundo próprio DoggyShine.

## Estado atual (ponto de partida, não de chegada)

Protótipo interativo `ds-app-cozy` já roda com cena Blender via Three.js. William aprovou a direção ("Ficou melhor mesmo") e a distribuição do painel, mas a cena ainda é diorama geométrico — é isso que precisa subir de nível.

Arquivos em `~/workspace/planner-cozy-blender/`:

| Arquivo | O que é |
|---|---|
| `cena_cozy.glb` | Cena atual refinada, 1,7 MB, 95 animações (é a que roda no app) |
| `cena_cozy_v1.glb` | Versão anterior, 1,1 MB |
| `cena_cozy.blend` | Projeto Blender da cena atual (6,2 MB) |
| `cena_cozy_v2.py` | Script que gera a cena refinada (100% procedural) |
| `cena_cozy.py` | Script da primeira versão |
| `render/still_v2.png` | Still dia da cena atual |
| `render/still_v2_noite.png` | Still noite (lua, estrelas, vaga-lumes, lanternas) |
| `render/cozy_loop.gif` / `cozy_loop.mp4` | Loop de 5s da v1 (120 frames, 540×960) |
| `render/still.png` | Still da v1 |

Cena atual contém: ilha diorama, casinha (telhas, varanda, floreiras, janela redonda, correio), lago com carpa girando, 15 flores que abrem, cachorro e gato alternáveis, borboletas, árvores balançando, nuvens, grupo noite (lua/estrelas/vaga-lumes/lanternas), textura pintada procedural exportada no GLB.

## O que entregar

1. **Cena nova ou refeita** com visual pintado: modelagem orgânica (sem primitiva aparente), materiais/texturas pintadas à mão ou procedurais convincentes, iluminação quente, sombras macias. Se o caminho melhor for híbrido (planos pintados em camadas + elementos 3D), propor com prova — o critério é a sensação do vídeo, não a técnica.
2. **GLB otimizado para celular** (ver critérios abaixo), com os grupos nomeados de forma estável para o app controlar: `Cachorro`, `Gato`, `Noite`, flores individuais identificáveis (15 ou mais, em ordem), pet, casinha, lago.
3. **Arquivo-fonte editável** (.blend ou equivalente) + texturas, para a DoggyShine poder ajustar depois sem depender do contratado.
4. **Stills dia e noite** em alta para aprovação antes da integração final, e um loop curto (5s) mostrando o movimento.

## Animações necessárias (contrato com o app)

O app já chama estes comportamentos; a cena nova precisa manter ou melhorar cada um:

- **Idle do pet** (cachorro e gato): respiração, piscar, rabo abanando (cachorro), orelhas mexendo — loop contínuo, movimento lento.
- **Reação ao concluir cuidado:** pulinho com corações, duração curta (~1,5s), disparável por código a qualquer momento.
- **Flores abrindo:** cada cuidado concluído abre um grupo de flores (hoje 3 por cuidado, 15 no total); animação individual por flor, estado aberto/fechado controlável por código e mantido.
- **Ambiente vivo:** carpa nadando no lago, borboletas batendo asa (dia), vaga-lumes (noite), árvores/plantas balançando, nuvens derivando, água com movimento.
- **Dia/noite:** troca controlável por código (hora real ou toque): luz, céu, lua/estrelas, lanternas acesas à noite. Transição suave se possível.
- **Câmera:** movimento leve de respiração/parallax; usuário pode arrastar para olhar ao redor (limites suaves, sem virar a cena).
- **Reduzir movimento:** o app tem opção de acessibilidade; animações precisam poder ser pausadas/reduzidas por código sem quebrar a cena.

## Integração (como roda hoje)

- **Three.js + GLTFLoader** dentro do protótipo web `ds-app-cozy`; depois, o mesmo GLB deve servir ao app das lojas (webview ou engine equivalente — confirmar com o Claude se ele entrega só a cena ou também ajuda na integração).
- O app controla por código: mostrar/esconder `Cachorro`/`Gato`/`Noite`, abrir flores por índice, disparar reação do pet, dia/noite.
- Painel do app (cuidados, humor, semana, perfil) já existe e não é escopo deste trabalho — só a cena.

## Critérios de aceite

Visual (julgamento do William na tela dele — é ele quem aprova):
- Parado, parece pintura do vídeo de referência, não modelo geométrico.
- Em movimento, sensação calma e viva, sem movimento brusco ou "cara de IA".
- Dia e noite aprovados em still antes da entrega final.

Técnico (medir e reportar):
- GLB leve para celular: alvo **até ~3 MB** (hoje 1,7 MB); texturas comprimidas, polígonos enxutos sem perder a forma orgânica.
- Roda fluido em celular intermediário: **30 fps ou mais** na cena, sem travar a rolagem do painel.
- Carrega rápido e não bloqueia a abertura do app; funciona offline depois de baixado.
- Responsivo: cena bem enquadrada em mobile (retrato) e desktop, sem cortar casinha/pet.
- Animações nomeadas e documentadas (lista do que o código pode disparar).
- Fonte editável entregue junto; nada de cena "caixa-preta" que só o contratado altera.

## Como contratar (sugestão de ordem)

1. Enviar este brief + vídeo de referência + stills atuais e pedir **prova paga pequena**: 1 still dia da casinha/pet no estilo proposto, antes do trabalho completo.
2. William aprova o still na tela dele; só então fechar o restante (cena completa, animações, noite).
3. Combinar por escrito: arquivos-fonte, direito de uso comercial pela DoggyShine, prazo e o que é revisão incluída.
4. Entrega final só é aceita rodando no protótipo, no celular do William.

## Fora de escopo

Nome/logo do app (segue em aberto, base DS + natureza), painel/funções do app, publicação nas lojas, coleira inteligente (plano separado em `plano-coleira-inteligente-app.md`).
