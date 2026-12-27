# Checklist — contratação, entrega e licença (Claude/designer 3D)

Preparado em 27/12/2026. Nada contratado ainda; usar ao fechar com o Claude ou outro designer.

## Antes de contratar

- [ ] William aprova contratar e o orçamento da prova pequena.
- [ ] Enviar: `docs/brief-claude-design-3d.md`, stills atuais (`assets/previews/`) e o **vídeo/prints de referência** (anexar em `assets/reference/` — sem a referência visual, o brief não fecha).
- [ ] Confirmar escopo: só cena/arte ou também ajuda na integração Three.js/app.
- [ ] Combinar por escrito: prazo, valor, forma de pagamento, revisões incluídas e o que é extra.

## Prova pequena (antes do trabalho completo)

- [ ] Prova paga: 1 still dia (casinha + pet) no estilo proposto — pintura em camadas, sem forma geométrica aparente.
- [ ] William julga na tela dele. Só aprova se parecer pintura do vídeo de referência.
- [ ] Se não aprovar: ajustar direção ou parar aqui, sem fechar o restante.

## Entrega completa

- [ ] Cena refeita: modelagem orgânica, texturas pintadas, luz quente, sombras macias.
- [ ] GLB otimizado: alvo até ~3 MB, texturas comprimidas.
- [ ] Grupos nomeados estáveis: `Cachorro`, `Gato`, `Noite`, flores individuais identificáveis (15+, em ordem).
- [ ] Animações nomeadas e documentadas: idle pet (cachorro/gato), pulinho + corações (~1,5s), flores por índice com estado mantido, ambiente vivo (carpa, borboletas, vaga-lumes, plantas, nuvens, água), dia/noite por código, câmera parallax com limites, reduzir movimento.
- [ ] Stills dia e noite em alta + loop curto (5s) para aprovação.
- [ ] Fonte editável (.blend ou equivalente) + todas as texturas, em `assets/source/`.
- [ ] GLB final em `assets/export/`, previews em `assets/previews/`.

## Licença e direitos (fechar por escrito)

- [ ] Direito de uso comercial pela DoggyShine, sem prazo e sem royalty por venda/uso no app.
- [ ] Arquivos-fonte são da DoggyShine; contratado não reutiliza a cena/personagens para terceiros.
- [ ] Arte própria, sem copiar o planner de referência (mesmo clima, mundo DoggyShine) e sem asset de terceiros sem licença declarada.
- [ ] Se usar fonte, textura ou modelo de biblioteca: listar origem e licença de cada um.

## Aceite final

- [ ] Cena rodando no protótipo `ds-app-cozy`, no celular do William: fluida (30 fps+), sem travar o painel, bem enquadrada em mobile e desktop.
- [ ] Concluir cuidado abre flores e dispara reação do pet; dia/noite e cachorro/gato alternam.
- [ ] William aprova na tela dele. Sem isso, não é "pronto".
