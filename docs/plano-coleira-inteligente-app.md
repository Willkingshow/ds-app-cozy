# Plano — coleira inteligente dentro do app cozy (estudo, 27/12/2026)

Pergunta do William em 27/12/2026: "como vamos por o sistema de coleira inteligente aí dentro? Tem alguma ideia de como faríamos?"
Só plano. Nada implementado.

**DECISÃO DO WILLIAM (27/12/2026, correção): tudo integrado no APP NOVO.** A pessoa ativa a coleira dentro do app novo — não é aba de coleira no app atual como destino. O app atual fica loja/transição; o app novo vira o hub do pet: jardim de cuidados + ativação da coleira, perfil do pet e modo perdido, com a coleira entrando na **fase final** do app novo (não no MVP do jardim).

## Ponto de partida honesto: o que existe hoje

- **Coleira/tag inteligente atual = NFC + código + link.** Não é GPS, não mede atividade/sono, não tem bateria. Quem encontra o pet escaneia/aproxima o celular e cai na página/perfil do pet (Workspace). Ativação por link/NFC web, ~5 ativações/dia em dezembro, 79% das contas novas ativam (leitura de 12/12/2026). Travamentos conhecidos: cadastro obriga logar de novo, "já cadastrado" sem saída, página pública aceita qualquer texto como código — correções já estudadas aguardando decisão dele (nota 38 e `coleira-olly-mini.md`).
- **Olly Mini = aparelho de verdade** (piloto: 50 claimed, 29 sem aparelho vinculado; deixar como está, decisão de 12/12/2026; nota 39 estuda retomar sem depender de importação acima de US$ 50).
- **App cozy hoje:** sem conta obrigatória, offline, 1 pet, cuidados/humor/semana salvos no aparelho. Coleira entra como camada opcional — quem não tem coleira usa o app inteiro do mesmo jeito.

Consequência: localização/mapa, atividade/sono, bateria e cerca virtual **só existem com hardware** (Olly Mini ou futuro). Com a tag atual, o que dá para fazer já é ativação, perfil, modo perdido por escaneamento e o jardim reagindo. Não prometer GPS para quem comprou tag NFC — isso já é fonte de atrito no atendimento.

## Ideia central

O pet do jardim **é** o pet da coleira: mesmo perfil, mesma foto/nome. A coleira vira o botão físico do app — escaneou, caiu no perfil; ativou, o jardim ganha a coleirinha no pet; pet perdido, o jardim entra em modo busca. O app cozy vira a casa bonita do sistema que hoje vive em página web solta, e a coleira vira o motivo de baixar o app (encarte com QR já previsto no lançamento cruzado).

Referência de UI enviada por William em 27/12/2026 (`assets/reference/referencia-ui-petgarden-tags.png`): status visível no topo, tipo “Coleira Conectada”, junto do jardim/painel de cuidados. Na tag atual, esse status significa **tag ativada/vinculada ao perfil**, não conexão ao vivo. **Sem bateria e sem GPS na tag atual**; percentual de bateria da imagem só entra com hardware futuro que tenha bateria.

## Caminho A — Tag atual dentro do app novo (sem hardware novo)

Entra na fase final do app novo, reaproveitando o que já funciona:

1. **Ativação por código/NFC dentro do app:** escanear QR, aproximar NFC (Android; iPhone lê NFC com o app aberto ou pela câmera) ou digitar o código. Validar o código **antes** de pedir conta (corrige travamento conhecido). Conta DoggyShine opcional: ativar primeiro, criar conta depois para sincronizar — sem obrigar relogar redigitando senha.
2. **Perfil do pet unificado:** nome, foto, espécie, cor, contato do tutor, informações de saúde que o tutor quiser mostrar (alergia, remédio) — o mesmo perfil alimenta o jardim (cachorro/gato, cor do pelo) e a página pública de quem escaneia.
3. **Página pública de escaneamento:** quem acha o pet vê foto, nome e botão de contato (WhatsApp/telefone) sem precisar de app nem conta. Continua web, como hoje, só que gerada do mesmo perfil.
4. **Modo perdido (versão tag):** tutor liga no app; a página pública passa a mostrar "estou perdido" em destaque + contato; cada escaneamento avisa o tutor (push/e-mail) com hora e, se quem escaneou permitir, localização aproximada **do celular de quem escaneou** — deixar isso explícito, não é rastreio da coleira.
5. **Jardim reage:** pet com coleira ativada aparece com a coleirinha na cena; escaneamento/modo perdido muda o clima do jardim (ex.: lanternas acesas, pet esperando na porta) — sensação cozy a serviço da função.
6. **Vários pets/tags:** uma tag por pet, troca rápida de perfil; jardim mostra o pet selecionado.

Pré-requisitos: corrigir os travamentos de ativação já mapeados (validar código antes do login, fechar exposição de códigos, saídas no "já cadastrado") — sem isso, o app só muda a vitrine do mesmo atrito.

## Caminho B — Olly Mini / hardware com GPS (quando o aparelho voltar)

Só com decisão da nota 39 (custo/importação) e aparelho validado. Aí sim entram:

1. **Localização/mapa:** última posição + histórico de passeio, atualização conforme o aparelho (não prometer tempo real se o hardware não entrega).
2. **Cerca virtual:** raio de casa; saiu, push para o tutor. Precisa de precisão e bateria que sustentem — testar antes de anunciar.
3. **Atividade/sono:** passos/minutos ativos e descanso estimados, apresentados como tendência calma ("hoje ele se mexeu mais"), nunca diagnóstico de saúde.
4. **Bateria:** nível no app, aviso de bateria fraca, lembrete de carga virando cuidado no jardim.
5. **Modo perdido (versão GPS):** localização mais frequente, compartilhamento temporário com quem ajuda a procurar, página pública igual à da tag.
6. **Passeio vira cuidado automático:** saiu e voltou = cuidado "passeio" concluído e flor abrindo, sem o tutor marcar na mão. É o fecho bonito entre hardware e planner.

## Privacidade e regras (valem para os dois caminhos)

- Localização é dado sensível: só com conta, só para o tutor e quem ele autorizar; página pública nunca mostra endereço nem rotina do pet.
- Contato na página pública: tutor escolhe o que aparece (WhatsApp, telefone ou formulário sem expor número).
- Exclusão de conta/dados dentro do app (exigência das lojas) e política de privacidade clara em PT-BR.
- Permissões mínimas: NFC/câmera só na ativação, localização só no caminho B, notificação só para escaneamento/cerca/bateria.
- Sem conta, o app cozy continua completo; coleira é opcional, nunca venda casada (mesma regra do Clube).

## Ordem decidida

1. **MVP do app novo:** jardim de cuidados, sem coleira.
2. **Fase final do app novo:** caminho A integrado — ativação da coleira no próprio app novo, perfil do pet e modo perdido, corrigindo os travamentos conhecidos no mesmo pacote. App atual segue loja/transição, sem virar destino da coleira.
3. **Depois:** caminho B só quando o Olly Mini tiver decisão de custo/hardware (nota 39) — mapa/cerca/atividade nascem com o aparelho, não antes.

## Decisões que faltam do William

1. Página web pública de escaneamento continua para quem encontra o pet sem app? (Ativação é no app novo; quem escaneia não tem app.)
2. Modo perdido por escaneamento com aviso ao tutor: entra junto da fase final (caminho A)?
3. Olly Mini: mapa/atividade continuam esperando a decisão da nota 39?
