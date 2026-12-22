# Темна справа — TikTok / YouTube Shorts

Матеріали для каналу коротких відео українською: таємниці, аферисти та нерозкриті справи.

## Структура

| Папка | Що всередині |
|---|---|
| `pakety/` | Тижневі пакети роликів: сценарії, назви, хештеги, розклад, інструкції зі збирання в CapCut і відкладеної публікації |
| `kanal/` | Оформлення каналу: аватар (1000×1000) і обкладинка YouTube (2560×1440) |
| `foto/` | Реальні фото для роликів (лише public domain / вільні ліцензії) |
| `tools/` | Скрипт, яким згенеровано аватар і обкладинку |

## Фото

- `foto/2_cooper.jpg` — фоторобот Д. Б. Купера від ФБР (public domain, роботу уряду США), Wikimedia Commons: `File:DBCooper.jpg`.

## Як перегенерувати оформлення

Потрібні Python 3 і Pillow, а також шрифти в `tools/fonts/` (не зберігаються в репозиторії, ліцензія SIL OFL, з github.com/google/fonts):

- `Oswald.ttf` — `ofl/oswald/Oswald[wght].ttf`
- `PTSerif-Italic.ttf` — `ofl/ptserif/PT_Serif-Web-Italic.ttf`

Запуск із кореня репозиторію:

```bash
python3 tools/oformlennya.py
```
