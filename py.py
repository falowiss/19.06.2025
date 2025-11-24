from datetime import datetime

with open('data.txt', 'w') as file:
    file.write("Это начальные данные.\n")

with open('data.txt', 'a') as file:
    file.write("Дополнительная информация.\n")

with open('data.txt', 'r') as file:
    content = file.read()
    print("Содержимое файла data.txt:")
    print(content)

with open('log.txt', 'w') as file:
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    file.write(f"Текущая дата и время: {current_time}\n")

print("Все операции с файлами завершены успешно.")