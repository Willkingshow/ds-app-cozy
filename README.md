# DS App Cozy — design e cena 3D

Repositório público criado por William em 27/12/2026 para compartilhar com o Claude (ou outro designer/3D contratado): https://github.com/Willkingshow/ds-app-cozy. Pacote inicial completo publicado: textos, scripts, fonte .blend, GLBs e previews.

## O que é

Novo app separado, marca DoggyShine: jardim cozy animado com pet, cuidados diários que fazem flores abrirem, humor do tutor e revisão semanal. Na parte final do desenvolvimento, a coleira inteligente entra integrada: a pessoa ativa a coleira dentro do app novo (plano em `docs/plano-coleira-inteligente-app.md`).

O protótipo interativo roda neste repositório com cena Blender via Three.js/GLTFLoader: https://willkingshow.github.io/ds-app-cozy/. As edições são feitas pelo GitHub e conferidas nesse link. A distribuição do painel (mobile e desktop) foi aprovada por William em 27/12/2026. O que falta subir de nível é a arte da cena.

## Objetivo do trabalho de design/3D

Refazer/refinar a cena para ficar **o mais próximo possível da animação do vídeo de referência**: ilustração pintada, suave, em camadas, com sensação de pintura viva — **não formas geométricas** de diorama low-poly. Brief completo em `docs/brief-claude-design-3d.md`.

Resumo do contrato com o app:

- GLB otimizado para celular (alvo até ~3 MB, 30 fps+ em aparelho intermediário), grupos nomeados estáveis: `Cachorro`, `Gato`, `Noite`, flores individuais (15+).
- Animações disparáveis por código: idle do pet, pulinho com corações ao concluir cuidado, flores abrindo por índice, ambiente vivo, dia/noite, câmera com parallax, opção de reduzir movimento.
- Fonte editável (.blend ou equivalente) + texturas entregues junto.
- Prova paga pequena primeiro: 1 still dia aprovado por William na tela dele antes do trabalho completo.

## Estrutura

```
docs/        brief do Claude, plano da coleira inteligente
assets/
  source/    fonte editável atual (.blend + scripts que geram a cena)
  export/    GLBs atuais que rodam no protótipo
  previews/  stills dia/noite e loop da cena atual
  reference/ diorama pintado + UI de referência enviados por William em 27/12/2026
checklists/  contratação, entrega e licença
```

## Estado e decisões

- Nome/logo: em aberto (base DS + natureza; DS Petala é direção aprovada, não nome final). Decidir depois do desenho.
- Coleira inteligente: parte final, integrada ao app novo. App atual fica loja/transição.
- Nada publicado em loja. Publicação só com decisão de William.
- Direitos: material DoggyShine, uso comercial da empresa. Ao contratar, fechar por escrito fonte + direito de uso (ver `checklists/contratacao-entrega-licenca.md`).

## Inventário

Lista completa dos arquivos atuais, tamanhos e o que ficou de fora: `INVENTARIO.md`.
