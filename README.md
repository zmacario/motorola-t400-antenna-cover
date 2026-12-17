# Capa de antena para Motorola Talkabout T400 (impressão 3D)

Peça de reposição, impressa em 3D, para a capa de borracha da antena do rádio
Motorola Talkabout T400. A capa original racha perto da base com o tempo; esta
versão em TPU encaixa no colar amarelo da antena e cobre a mola, como a original.

Modelo testado: impresso, montado no rádio e funcionando.

![Corte da peça](corte.svg)

## Fotos

Resultado final: o rádio com a capa nova impressa em TPU está à **esquerda**; o da direita tem a capa de borracha original.

<p>
<img src="fotos/05-pronto-frente.jpg" width="49%"> <img src="fotos/06-pronto-frente-2.jpg" width="49%">
</p>
<p><img src="fotos/07-pronto-lado.jpg" width="40%"></p>

Antes: a antena sem a capa quebrada, mostrando o colar amarelo com o dente e a mola.

<p>
<img src="fotos/01-sem-capa-colar.jpg" width="24%"> <img src="fotos/02-sem-capa-topo.jpg" width="24%"> <img src="fotos/03-sem-capa-mola.jpg" width="24%"> <img src="fotos/04-mola-exposta.jpg" width="24%">
</p>

## Medidas

| Item | Medida |
|---|---|
| Altura total | 81 mm (~80 mm visíveis com a capa montada) |
| Diâmetro externo na base | 15,6 mm |
| Diâmetro externo na ponta | 11 mm, com cúpula fechada de 3 mm |
| Furo interno, da base para cima | Ø11,3 mm × 10 mm (encaixe no colar) |
| | Ø9,3 mm × 7 mm (degrau do meio) |
| | Ø7 mm × 58 mm (túnel da mola, topo a 75 mm) |
| Ponta | ~6 mm maciços acima do túnel |

A peça é redonda e não tem trava modelada. A entrada do dente do colar é
cortada à mão depois da impressão (veja "Acabamento").

## Arquivos

| Arquivo | O que é |
|---|---|
| `t400_antenna_cover.scad` | Modelo paramétrico para OpenSCAD (use o painel Customizer para ajustar as medidas) |
| `gen_stl.py` | Gera o STL sem OpenSCAD, em Python, com os mesmos parâmetros do `.scad` |
| `t400_antenna_cover.stl` | A peça pronta para fatiar |
| `t400_antenna_cover_TPU_K1.gcode` | G-code fatiado no OrcaSlicer para Creality K1, bico 0,4 mm, TPU 95A |
| `orcaslicer/` | Perfis do OrcaSlicer usados no G-code: filamento, processo e impressora (veja "Perfis do OrcaSlicer") |
| `corte.svg` | Desenho em corte com as medidas |
| `fotos/` | Fotos antes e depois (sem metadados) |

Para gerar o STL pelo script:

```bash
pip install manifold3d trimesh numpy
python gen_stl.py
```

Se mudar alguma medida, mude nos dois arquivos (`.scad` e `gen_stl.py`) para
eles continuarem iguais.

## Impressão

Impresso em **TPU 95A** numa **Creality K1** (extrusora direct drive), fatiado no
**OrcaSlicer**. Resultado: ~1h07 de impressão, ~9 g de filamento, 405 camadas.

- Em pé, com a base na mesa, sem suporte.
- Brim de 4 mm.
- Camada 0,2 mm, 4 paredes, preenchimento 15% giroide.
- Bico 225 °C, mesa 45 °C, ventoinha 100%.
- Parede externa 25 mm/s, parede interna 30 mm/s, fluxo máximo 3,5 mm³/s.
- Retração 0,8 mm.
- Costura atrás.

O teto do túnel da mola é plano e sai em ponte, assim como os degraus internos
de 1 mm. Com TPU isso sai bem sem suporte.

### Perfis do OrcaSlicer

A pasta `orcaslicer/` tem os três perfis de usuário com que o G-code foi fatiado:

| Arquivo | Tipo | Herda de |
|---|---|---|
| `TPU 95A - Capa T400 @K1.json` | Filamento | Generic TPU @Creality |
| `0.20mm Capa T400 TPU @K1.json` | Processo | 0.20mm Standard @Creality K1 (0.4 nozzle) |
| `Creality K1 (0.4 nozzle) - Copy.json` | Impressora | Creality K1 (0.4 nozzle) |

Para importar: no OrcaSlicer, **Arquivo > Importar > Importar configurações...**
e escolha os três `.json` (o perfil da impressora Creality K1 do sistema
precisa estar instalado). Outra opção é copiar cada arquivo para a pasta de
perfis de usuário (no macOS, `~/Library/Application Support/OrcaSlicer/user/default/`,
nas subpastas `filament`, `process` e `machine`) com o OrcaSlicer fechado.
O perfil da impressora não traz o endereço de rede da K1; configure o seu em
**Conexão** depois de importar.

## Acabamento e montagem

1. Tire o brim.
2. Com um estilete, corte na parede interna da base uma fenda para o dente
   amarelo do colar da antena, na largura do dente (~2,9 mm) e na altura que
   ele precisa para entrar.
3. Encaixe a capa sobre a mola, alinhando a fenda com o dente, e empurre até
   o fundo.

Se o encaixe ficar frouxo ou justo demais, ajuste `socket_d` no modelo (em
passos de 0,2 mm) e imprima de novo.

---

## Licença

Domínio público, pela [CC0 1.0 Universal](LICENSE): pode imprimir, modificar, vender e redistribuir à vontade, sem precisar pedir nem dar crédito. Vale para todos os arquivos do repositório, fotos incluídas. "Motorola" e "Talkabout" são marcas da Motorola; este projeto não tem ligação com a empresa.

## English

3D-printed replacement for the rubber antenna cover of the Motorola Talkabout
T400 two-way radio. Tested and working.

- **Size:** 81 mm tall, 15.6 mm OD at the base tapering to 11 mm with a closed
  dome tip. Inner bore from the base: Ø11.3 × 10 mm (collar), Ø9.3 × 7 mm,
  Ø7 × 58 mm (spring channel).
- **Files:** parametric OpenSCAD model, a Python generator (`manifold3d` +
  `trimesh`), the STL, and an OrcaSlicer G-code for the Creality K1.
- **Print:** TPU 95A, upright, no supports, 0.2 mm layers, 4 walls, 15% gyroid,
  225 °C nozzle, 45 °C bed, 25–30 mm/s walls, 0.8 mm retraction.
- **OrcaSlicer profiles:** `orcaslicer/` holds the filament, process and printer
  user presets used for the G-code. Import them with File > Import > Import Configs.
- **Photos:** see `fotos/`. In the finished photos, the radio with the printed cover is on the left; the right one has the original rubber cover.
- **Post-processing:** there is no modelled latch. Cut a slot for the yellow
  collar tab by hand (~2.9 mm wide) inside the base, then push the cover on.
- **License:** public domain ([CC0 1.0](LICENSE)), photos included. Not affiliated with Motorola.
