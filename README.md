# Dungeon Escape

Pequeno jogo feito com `pgzero` (Pygame Zero).

**Arquivo principal:** `intro.py`

**Estrutura:**
- `intro.py` - código do jogo
- `images/` - imagens/tiles/sprites
- `music/` - músicas
- `sounds/` - efeitos sonoros

**Requisitos (virtualenv):**
- Python 3.8+ recomendado
- `pgzero` (que depende de `pygame`)

**Instalação (Linux)**
1. Criar e ativar um venv:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```
2. Instalar pacotes Python:
```bash
pip install pgzero pygame
```
3. (Opcional) Criar `requirements.txt` com:
```
pgzero
pygame
```
e instalar com `pip install -r requirements.txt`.

Se a instalação do `pygame` falhar, instale dependências do sistema (exemplo Debian/Ubuntu):
```bash
sudo apt update
sudo apt install build-essential libsdl2-dev libsdl2-image-dev libsdl2-mixer-dev libsdl2-ttf-dev libportmidi-dev libswscale-dev
```
e tente reinstalar o `pygame`.

**Como rodar**
- Com `pgzrun` (recomendado):
```bash
pgzrun intro.py
```
- Ou diretamente com Python (às vezes necessário dependendo da versão):
```bash
python intro.py
```

**Controles / Jogabilidade**
- Teclas de seta: mover o herói em grade por tiles.
- Menu inicial: botões Start, Toggle Sound e Quit (clicar com mouse).
- O objetivo é alcançar o portal (`portal`) no canto oposto.

**Observações úteis**
- Se o som não tocar, verifique `sounds_enabled` em `intro.py` e suas pastas `music/` e `sounds/` estarem preenchidas.
- Se `pgzrun` não for encontrado, verifique se o venv está ativado e `pgzero` instalado.
- Erros relacionados ao SDL/Áudio normalmente requerem as bibliotecas nativas (veja seção acima).

Se quiser, eu crio também o `requirements.txt` e executo um teste básico de importação.

