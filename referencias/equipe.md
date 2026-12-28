# Divisão de trabalho que funcionou

Uma pessoa coordenando (você) e a equipe de `agentes/`: até 4 de cenas, 1 de som, 2 críticos, 1 espectador e 1 aprovador. As três últimas peças saíram assim, da ideia aprovada à primeira prévia, em poucas horas.

## Ordem
1. **Núcleo primeiro, sozinho.** Mundos, herói (objeto 3D, materiais, pose), chão, pancadas em `tempo.js` com os graves medidos. Nada de agente ainda: mudar o núcleo com 4 pessoas em cima quebra todo mundo.
2. **Uma cena da peça como régua (c01).** Ela define o nível, o tamanho da letra, a luz. Renderize, olhe, refaça até estar no nível das cinco peças. Os agentes copiam o que veem, então cena-régua fraca vira peça fraca.
3. **`cenas.py` e o BRIEF.** Preencha `motor/BRIEF.md`: a tabela de cenas com palavra@tempo e a tabela de costuras com dono e contrato. As regras dos críticos já vão no brief do primeiro passe: é mais barato do que uma segunda rodada.
4. **4 agentes em paralelo**, 3 a 4 cenas SEGUIDAS cada (assim a maioria das costuras fica dentro do mesmo agente). Cada um com `SO=`, `SAIDA=saida-<letra>` e `x_<letra>.js`.
5. **Som enquanto eles trabalham** (`som.md`), com os instantes que cada um devolver.
6. **Prévia, `critica.py`, os 2 críticos e o espectador em paralelo**, correção pelos MESMOS agentes de cena (eles têm o contexto), prévia de novo, aprovador.

Sem agentes disponíveis, faça as cenas em ordem você mesmo; o brief continua valendo como lista de conferência.

## Contrato de costura
O erro clássico: duas cenas certas que não casam no corte. O dono da passagem EXPORTA uma função (câmera, objeto, velocidade do chão) e as duas cenas chamam a mesma. No brief: nome da função, de que tempo a que tempo ela vale, velocidade no corte. Enquanto o dono não entrega, o outro deixa a chamada pronta e avisa.

## O que vai em cada pedido
Os agentes já trazem a régua. O pedido só leva o que é desta peça:
> **gianvtypo-cenas:** Skill em `<pasta da skill>`, peça em `<pasta>`. Suas cenas: c0X, c0Y, c0Z e as passagens p0X, p0Y. `SAIDA=saida-b`, auxiliar `src/x_b.js`. Difícil aqui: (o ponto em que esta cena pode falhar). Outros 3 agentes usam a mesma placa: um render por vez.
>
> **gianvtypo-critico-cena / gianvtypo-critico-movimento / gianvtypo-espectador:** Skill em `...`, prévia em `<pasta>/critica/<nome>`. Rodada N. Corrigido desde a última: (lista). Tiras extras: (caminhos).
>
> **gianvtypo-aprovador:** Skill em `...`, peça em `<pasta>`, portão (1 ideia, 2 storyboard, 3 prévia). Relatórios em `critica/<nome>/`.

Confira cada apontamento no quadro antes de corrigir: crítico também erra, principalmente em duração medida em folha espaçada.

## Placa de vídeo
Um render por vez em cada agente, no máximo 14 quadros por chamada. Vídeo inteiro só o coordenador roda, e não durante o trabalho dos 4.
