# 2026-VK-EDU-Web-13-Makarov-M

# ДЗ_6
## Локальный запуск

## Запуск через Docker Compose

0. в каталоге \web-qna переименуйте .env.example в .env, либо же создайте свой .env по примеру
1. Выполните команду:
   docker compose up --build
2. Заполните БД командой docker compose exec web python manage.py fill_db [ratio] //вместо ratio подставьте значение
3. Приведите БД к согласованному состоянию командой docker compose exec web python manage.py recalc_ratings 
4. Откройте в браузере: http://127.0.0.1/

# Тесты
## Статика через nginx
<img width="1079" height="901" alt="image" src="https://github.com/user-attachments/assets/92d3a402-24da-4a49-8f84-b098ca81d8ce" />

## Получение статики через gunicorn
<img width="1169" height="877" alt="image" src="https://github.com/user-attachments/assets/a62f1d64-1c3e-427f-9862-c489a91693dc" />

## Запрос динамики через gunicorn
<img width="996" height="868" alt="image" src="https://github.com/user-attachments/assets/9b114a3c-7d03-4b85-89f0-edae4dfe98ae" />

## Получение динамики через nginx без кэширования
<img width="994" height="872" alt="image" src="https://github.com/user-attachments/assets/f382e54a-3ff5-495c-8233-1b748be1b33b" />

## Получение динамики через nginx с кэшированием
<img width="1011" height="857" alt="image" src="https://github.com/user-attachments/assets/5b5e190a-fede-4e32-97c5-19e26224f570" />
