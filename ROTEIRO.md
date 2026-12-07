# Roteiro audiovisual — Modelagem Matemática: o caso das abelhas

Duração total: **234 s (3 min 54 s)**. Resolução 1920×1080, 30 fps.

## Análise do material

- **Tema central:** modelagem/modelação matemática na educação básica, ilustrada com o caso das abelhas.
- **Conceitos:** razão e proporção (regra de três); função por partes e taxa de variação (coeficiente angular); ajuste linear e decomposição vetorial (seno e cosseno); pavimentação do plano e relação área/perímetro.
- **Autores:** o `.tex` traz apenas "Autor 1 a 4". Edite `AUTORES` em `conteudo.py`.
- **Instituição:** Doutorado em Educação & Marketing Educacional.
- **Referências:** as 6 da bibliografia, exibidas integralmente nos créditos.

## Pontos do material que NÃO foram preenchidos nem "consertados" no vídeo

1. **P(t) tem descontinuidades.** Em t = 21 as expressões dão 4.750 e 6.750; em t = 41 dão 41.750 e 42.000. O vídeo mostra isso como etapa de validação (o próprio slide original pede essa verificação).
2. **"40.000 / 1,5 ≈ 26.667 trechos"** (slide 3) não tem origem explicada. Ficou fora do vídeo.
3. **"Ângulo medido a partir do eixo Sul":** exibido como no slide, sem inferir a orientação dos eixos.
4. **Citação "Biembengut & Bassanezi, 2002"** não corresponde à bibliografia (Bassanezi 2002; Biembengut 1999). O vídeo cita as duas obras separadamente.
5. **Acréscimo (cena 6):** os perímetros de triângulo, quadrado e hexágono com a mesma área são calculados no código pela fórmula do polígono regular. Não constam no material; é a quantificação do argumento "relação eficiente entre área e perímetro". Para removê-la, apague as etiquetas `P ≈ ...` em `Cena06Favo`.

## Cenas

| # | Cena | Início | Dur. | O que acontece |
|---|------|--------|------|----------------|
| 1 | Abertura | 0:00 | 14 s | Um favo cresce do centro para fora. Pergunta: "Por que as abelhas constroem hexágonos?". Título. |
| 2 | Introdução | 0:14 | 30 s | Ponte entre situação real e linguagem matemática; as três etapas (interação, matematização, modelo e validação); Modelação. |
| 3 | Esforço físico | 0:44 | 36 s | Três dados (24 km/h, 0,5 mg/km, 40.000 km); regra de três; X = 20 g. |
| 4 | Dinâmica populacional | 1:20 | 56 s | Hipóteses; gráfico P(t) trecho a trecho; inclinação = taxa de variação; validação (saltos). |
| 5 | Requebrado | 2:16 | 34 s | y = 967,74x − 1919,35 → 983,87 m; vetor em 30°; y ≈ 491,93 m e x ≈ 852,05 m. |
| 6 | Favo | 2:50 | 22 s | Triângulo, quadrado e hexágono com a mesma área; hexágono com menor perímetro. |
| 7 | Síntese | 3:12 | 18 s | Resultados das quatro situações e mensagem final. |
| 8 | Créditos | 3:30 | 24 s | Autores, instituição e 6 referências (2 telas). |

## Narração (pt-BR)

A cena 8 não tem narração. Os textos estão em `conteudo.py` (`NARRACAO`) e os tempos de entrada de cada elemento (`self.ate(...)`) em `cenas.py` foram calculados para ~2 palavras/s.

**1 — Abertura.** Dentro de uma colmeia, tudo parece seguir uma ordem. Por que as abelhas constroem hexágonos? Vamos descobrir como a Matemática ajuda a responder.

**2 — Introdução.** A Modelagem Matemática é uma ponte entre a situação real e a linguagem formal. Ela segue três etapas: na interação, reconhecemos o problema e o tema; na matematização, formulamos hipóteses, simplificamos e resolvemos; e, na validação, interpretamos a solução e avaliamos o modelo na realidade. Em cursos com currículo fixo, chamamos esse processo de Modelação Matemática.

**3 — Esforço físico.** Uma abelha campeira voa a cerca de vinte e quatro quilômetros por hora e gasta meio miligrama de mel a cada quilômetro. Para produzir um litro de mel, a colônia voa cerca de quarenta mil quilômetros. Com uma regra de três simples, calculamos o gasto: meio miligrama vezes quarenta mil quilômetros dá vinte mil miligramas, ou seja, vinte gramas de mel. Razão e proporção conectam a Matemática à Educação Ambiental.

**4 — Dinâmica populacional.** Vamos acompanhar a população da colmeia ao longo do tempo. Partimos de dez mil abelhas, que vivem quarenta dias; as larvas levam vinte e um dias para nascer, e a rainha põe dois mil ovos por dia. Nos primeiros vinte e um dias só há mortes, duzentas e cinquenta por dia: a população cai em linha reta. Quando as larvas nascem, o saldo passa a ser de mil setecentos e cinquenta abelhas por dia. Depois vem o crescimento pleno, até o equilíbrio de oitenta mil abelhas. A inclinação de cada reta mostra a taxa de variação da população. Na validação, porém, aparecem saltos entre os trechos: o modelo pede ajustes.

**5 — Requebrado.** Na dança do requebrado, uma reta relaciona segundos por volta a metros percorridos. Para três segundos por volta, substituímos x por três e obtemos aproximadamente novecentos e oitenta e três vírgula oitenta e sete metros. Com esse valor como raio e um ângulo de trinta graus, decompomos o vetor: o seno dá a coordenada y, e o cosseno, a coordenada x.

**6 — Favo.** Por que o favo é hexagonal? Só três polígonos regulares pavimentam o plano: o triângulo, o quadrado e o hexágono. Para a mesma área, o hexágono tem o menor perímetro. Mais espaço aproveitado, menos material.

**7 — Síntese.** Da colmeia à sala de aula: regra de três, função por partes, trigonometria e geometria do favo. A Modelagem transforma o cotidiano em investigação científica e reflexão sociocrítica.

## Verificação dos 4 minutos

- [ ] `python montar.py` termina com "OK: dentro do limite" (ele mede com `ffprobe`).
- [ ] Nenhuma linha `[AVISO]` no terminal durante o render (cena com conteúdo maior que sua duração).
- [ ] Nenhum `[AVISO] narração ... não cabe` na montagem (voz mais longa que a cena).
- [ ] Autores reais em `conteudo.py` (o render avisa se ainda forem "Autor N").
- [ ] Trilha com licença verificada; se a licença exigir atribuição, acrescente a linha nos créditos.
- [ ] Assistir o vídeo inteiro: nada cortado nas bordas, nada sobreposto, equações legíveis.
