import tasks

list = []

while True:
    operation = input('Нажмите:\n1-добавить задачу\n2-вывести задачу\n3-удалить задачу\nВыбор:')
    if operation == '1':
        task = input('Введите задачу:')
        tasks.add_task(list, task)
        print('Задача успешно добавлена!')
    elif operation == '2':
        tasks.print_tasks(list)
    elif operation == '3':
        task = input('Введите задачу:')
        tasks.remove_task(list, task)
    elif operation =='exit':
        print('Спасибо за использование приложения')
        break
    else:
        print('Неизвестная комманда')