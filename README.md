# Flap Balbino - Jogo 2D Python

## 📝 Descrição
Demo jogável de um jogo estilo Flappy Bird desenvolvido em Python com Pygame. O jogador controla o Balbino que deve passar por obstáculos (canos) sem colidir.

## 🎮 Controles
- **SPACE**: Pular / Iniciar jogo
- **ESC**: Voltar ao menu principal (durante o jogo)
- **R**: Reiniciar jogo (após game over)

## 🚀 Como Executar

### Método 1: Python Direto
1. Instale o Pygame:
   ```bash
   pip install pygame
   ```

2. Execute o jogo:
   ```bash
   python main.py
   ```

### Método 2: Gerar Executável (.exe)
1. Instale o PyInstaller:
   ```bash
   pip install pyinstaller
   ```

2. Gere o executável:
   ```bash
   pyinstaller --onefile --windowed --add-data "assets;assets" --icon=assets/icon.png main.py
   ```

3. O executável estará em `dist/main.exe`

## 📦 Estrutura do Projeto
```
BalbinoGame/
├── main.py          # Código principal do jogo
├── assets/          # Assets do jogo
│   └── bird.png     # Sprite do pássaro
└── README.md        # Este arquivo
```

## 🎯 Características
- ✅ Menu inicial com controles
- ✅ Física de gravidade e pulo
- ✅ Sistema de pontuação
- ✅ Detecção de colisão
- ✅ Canos aleatórios
- ✅ Tela de Game Over
- ✅ Opção de reiniciar
- ✅ Interface gráfica (não usa console)
- ✅ Carrega imagens da pasta assets

## 🛠️ Tecnologias
- Python 3.x
- Pygame

## 📋 Requisitos Atendidos
- [x] Jogo 2D jogável
- [x] Menu inicial com controles listados
- [x] Sem uso de console
- [x] Uso de assets (bird.png)
- [x] Código original
- [x] Pronto para gerar .exe

## 🎨 Assets
- `bird.png`: Sprite do pássaro (40x40 pixels)
- Os canos são gerados dinamicamente com formas geométricas

## 📊 Sistema de Pontuação
- Cada cano ultrapassado = +1 ponto
- Pontuação é exibida durante o jogo
- Recorde mostrado na tela de Game Over

## 🐛 Observações
- Se a imagem do bird não for encontrada, o jogo usa um retângulo amarelo
- O jogo roda a 60 FPS para gameplay suave
- Dificuldade: Média (canos aparecem a cada 1.5 segundos)
