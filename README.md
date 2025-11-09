## Программа принимает два аргумента --files и --report

Для проверки устанавливаем зависимости

```
pip install -r requirements.txt
```

Запустить программу можно следующий образом из корня

```
python app/main.py --files your_csv_file --report average-rating
```

## Запуск тестов

Можно запустить тесты из корня

```
python -m pytest -q 
```
Так же можно запустить тесты через Docker
## Запуск проекта через Docker

### Сборка контейнера
```
docker build -t project .
```
Запуск тестов 
```
docker run --rm project  
```

Так же можно использовать готовые примеры и сними запустить программу

```
docker run --rm myproject python -m app.main --files app/examples/products2.csv --report average-rating

```