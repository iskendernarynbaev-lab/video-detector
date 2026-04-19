# Установка

```aiignore
MacOS
python3 -m venv venv
source venv/bin/activate

Windows
python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt
```

В переменных const.py укажите путь к видео либо положите видео в корень проекта

# Как запустить

Первым делом запустите команду
```aiignore
python -m zone.drawer
```
для того чтобы сделать разметку на кадре

```aiignore
левая кнопка мыши — добавить точку
правая кнопка мыши — удалить последнюю точку
Enter — сохранить зону
Esc — выйти без сохранения
```
После этого будет создан файл restricted_zones.json

После чего запустите
```aiignore
python main.py
```
и видео будет обработано на проникновение людей на закрытую зону с ALARM-ом на экране

![Uploading Снимок экрана 2026-04-18 в 22.35.48.png…]()

![Uploading Снимок экрана 2026-04-18 в 22.37.49.png…]()

![Uploading Снимок экрана 2026-04-18 в 22.37.37.png…]()


