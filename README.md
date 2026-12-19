# UaiSoccer @Work 2023 – Visão Computacional

Este repositório reúne os estudos de visão computacional da equipe **UaiSoccer** na preparação para a competição **RoboCup @Work 2023**. Aqui estão apenas os códigos de visão. As outras partes do robô (mecânica, navegação, manipulação) não fazem parte deste repositório.

Todos os scripts usam **Python + OpenCV** e processam imagens de webcam ou de vídeos de teste.

## Estrutura

### `Cubos 1/` e `Cubos 2/` – Detecção de cubos coloridos
Detectam cubos azuis, verdes, vermelhos e amarelos por segmentação de cor.
- `ColorFunctions.py`: funções que geram uma máscara para cada cor (em RGB ou HSV), com erosão e dilatação para limpar ruído.
- `Cubes.py`: junta as máscaras de todas as cores e mostra o resultado.
- `Contours.py` (Cubos 1): encontra os contornos de cada máscara e desenha caixas com o nome da cor.
- `deteccao_cubos_coloridos_v1.py` (Cubos 2): versão em um só arquivo que filtra os contornos por área e proporção para manter só os cubos.

### `Cubos com simbolos/` – Marcadores ArUco
- `simbolos.py`: detecta marcadores ArUco (dicionário 4x4_50) pela webcam e desenha o contorno, o centro e o ID de cada um.

### `Cubocomletra/` – Reconhecimento de letras
Testes para identificar as letras (A a I) impressas nos objetos.
- `letra_cont.py`: classifica as letras pelas características dos contornos (área, proporção, solidez e hierarquia).
- `letra_conv.py`: teste com filtros Sobel e kernels diagonais para destacar os traços das letras.
- `jsonsave.py` / `jsonload.py`: salvam contornos de referência em `letterdict.json` e comparam novas letras com eles usando `matchShapes`.
- `mouse_callback.py`: exemplo simples de callback de mouse no OpenCV.

### `detecção da arena/Teste rasp/` – Detecção da arena
Testes feitos para rodar na Raspberry Pi.
- `image.py`: segmenta o piso da arena por cor, remove o que está fora dela e mantém a maior região encontrada.
- `padrao_chao.py`: aplica a detecção em um vídeo e mede o tempo de processamento de cada quadro.

## Como executar

```bash
pip install opencv-contrib-python numpy
cd "Cubos 1"
python Contours.py
```

Aperte `q` para fechar a janela. Os vídeos de teste (`video.mp4`, `video3.mp4`, `video4.mp4`) não estão no repositório. Para testar, troque o caminho no `cv.VideoCapture(...)` por um vídeo seu ou por `0` para usar a webcam.
