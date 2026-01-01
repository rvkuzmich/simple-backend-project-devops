# Simple Web Application with Nginx Reverse Proxy

Простое веб-приложение с использованием Docker и Docker Compose.

## Структура проекта

- `backend/` - Python HTTP сервер
- `nginx/` - Конфигурация Nginx reverse proxy
- `docker-compose.yml` - Docker Compose конфигурация

## Как запустить проект

1. Убедитесь, что у вас установлены Docker и Docker Compose
2. Клонируйте репозиторий
3. Запустите проект командой
`docker-compose up --build -d`
4. После запуска можно проверить статус контейнеров командой
`docker ps`

## Проверка работоспособности
После запуска выполните: `curl http://localhost:8080`

Ожидаемый ответ: `Hello from Effective Mobile!`

## Как работает схема
* Пользователь обращается по адресу http://localhost:8080
* Docker перенаправляет запрос на порт 80 контейнера
* Nginx (порт 80) принимает HTTP-запрос
* Nginx проксирует запрос на backend-сервис (Python приложение) по внутренней docker-сети
* Backend приложение (порт 8080) обрабатывает запрос и возвращает ответ
* Nginx передает ответ обратно пользователю

## Остановка проекта
Для остановки и удаления контейнеров выполните:
`docker-compose down`

Для полной очистки (включая volumes и сети):
`docker-compose down -v`