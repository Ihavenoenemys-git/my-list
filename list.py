my_list = []
# Функції для роботи зі списком

# Додати елемент
def add_list(add):
    my_list.append(add)
    print(f'Елемент {add} додано в список')

# Видалити елемент
def remove_list(rem):
    if len(my_list) == 0:
        print('Список порожній, видаляти нічого')
        return
    if rem in my_list:
            my_list.remove(rem)
    else:
        print("Такого елемента немає")
    print(f'Елемент {rem} видалено зі списку')

# Показати список
def show_list():
    if  len(my_list) == 0:
        print('Список порожній, показувати нічого')
        return
    print('Ось ващ список епт:')
    print(my_list)
    print(f'Всього елементів в списку: {len(my_list)}')        

# Очистити список
def clear_list():
    if len(my_list) == 0:
        print('Список порожній, очищати нічого')
        return
    choise = input('Ви дійсно хочете очистити список? (y/n): \n')
    if choise == 'y':
        my_list.clear()
        print('Список очищено')
        print(my_list)
    else:
        print('Список не очищено')

# Вийти з програми
def exit_list():
    choise = input('Ви точно хочете вийти? (y/n):  \n')
    if choise == 'y':
        print('баю бай епт')
        exit()
    else:
        print('Ви не вийшли')


while True:
    print('Список розумний що піздец' )
    print('1. Додати елемент в список')
    print('2. Видалити елемент зі списку')
    print('3. Показати список')
    print('4. Очистити список')
    print('5. Вийти')
    choice = input('Ведіть номер дії: \n')
    if choice == '1':
        add_list(input('Введіть елемент для додавання: \n'))
    elif choice == '2':
        remove_list(input('Введіть елемент для видалення: \n'))
    elif choice == '3':
        show_list()
    elif choice == '4':
        clear_list()
    elif choice == '5':
        exit_list()
    else:
        print('Невірний вибір, спробуйте ще раз')