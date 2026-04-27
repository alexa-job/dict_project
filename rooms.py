import json
import os

def get_positive_number (message):

  while True:
   try:
    value = float(input(message))
    if value>0:
       return value
    else:
       print ("Ошибка! Число должно быть больше")
   except ValueError:
    print ("Введите именно число, а не буквы!")

def save_to_file (date, filename = "rooms_data.json"):
    with open (filename,'w',encoding = 'utf-8') as f:
         json.dump (date, f, ensure_ascii=False, indent=4)
    print (f"Данные сохранены в {filename}")

def load_from_file (filename = "rooms_data.json"):
    if os.path.exists(filename):
       with open (filename, 'r', encoding = 'utf-8') as f:
            return json.load (f)
    return None

#основная прогрвмма
print ("--- Планировщик ремонта 3.0 ---")

old_date = load_from_file()
if old_date:
   print (f"Найдены сохраненые данные от {old_date.get('date', 'неизвесно')}")
   use_old = input("Загрузить их? да/нет: ").lower()
   if use_old == "да":
      rooms = old_date ['rooms']
   else:
      rooms = []
else:
   rooms = []

if not rooms:
   while True:
    try:
       count = int(input ("Сколько комнат: "))
       if count>0:
          break
       else:
          print ("Значение должно быть положительное!")
    except ValueError:
       print ("Введите целое число!")

   for i in range (count):
    print (f"\n --- Комната {i+1} ---")
    length = get_positive_number ('Длина, м: ')
    width = get_positive_number ('Ширина, м: ')


    room = {
        "номер": i+1,
        "длина": length,
        "ширина": width,
        "площадь": length*width
    }
    rooms.append(room)

total_area = 0

for room in rooms:
  l = room ["длина"]
  w = room ["ширина"]
  n = room ["номер"]
  a = room ["площадь"]

  print (f"\nКомната {n}, {l}м х {w}м, полощадь {a} кв.м")

  total_area += a

from datetime import datetime
data_to_save = {
    "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
    "rooms": rooms,
    "total_area": total_area
}
save_to_file(data_to_save)
