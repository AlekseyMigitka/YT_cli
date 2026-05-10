# YouTube CLI Report Generator

CLI-приложение для обработки CSV-файлов с метриками YouTube-видео и генерации отчёта о кликбейтных видео.

## Описание

Программа анализирует CSV-файлы с данными о видео и формирует отчёт, в котором отображаются видео с:
- CTR (click-through rate) > 15
- retention_rate < 40

Результат сортируется по убыванию CTR и выводится в консоль в виде таблицы.

## Установка и запуск

### 1. Клонирование проекта
```bash
git clone <repo_url>
cd YT_CLI
```

### 2. Создание виртуального окружения
```bash
python3 -m venv venv
```

### 3. Активация виртуального окружения

macOS / Linux:
```bash
source venv/bin/activate
```

Windows:
```bash
venv\Scripts\activate
```

### 4. Установка зависимостей
```bash
pip install -r requirements.txt
```

## Запуск приложения

```bash
python main.py --report clickbait --files stats1.csv stats2.csv
```

## Параметры CLI

- --report — тип отчёта (clickbait)
- --files — список CSV файлов

## Формат CSV

title,ctr,retention_rate

## Пример вывода

| title | ctr | retention_rate |
|------|-----|----------------|
| Секрет который скрывают тимлиды | 25 | 22 |
| Почему продакшн упал в пятницу вечером | 24 | 21 |
| Как я неделю не мыл кружку и выгорел | 23 | 25 |

## Запуск тестов

```bash
pytest -v
```