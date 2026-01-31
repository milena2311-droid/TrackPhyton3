def find_common_participants(group1, group2, sep=','):
    """
    Находит общих участников в двух группах.

    Аргументы:
    group1 - строка с участниками первой группы
    group2 - строка с участниками второй группы
    sep - разделитель (по умолчанию запятая)

    Возвращает:
    Список общих участников, отсортированных в алфавитном порядке
    """
    # Разделяем строки на списки участников
    list1 = group1.split(sep)
    list2 = group2.split(sep)

    # Находим пересечение множеств (общие элементы)
    # Множества автоматически удаляют дубликаты
    common = set(list1) & set(list2)

    # Возвращаем отсортированный список
    return sorted(common)


# Примеры использования
if __name__ == "__main__":
    # Пример с разделителем по умолчанию (запятая)
    participants_first_group = "Иванов,Петров,Сидоров"
    participants_second_group = "Петров,Сидоров,Смирнов"

    result = find_common_participants(participants_first_group, participants_second_group)
    print("Общие участники (разделитель по умолчанию):", result)

    # TODO Проверьте работу функции с разделителем отличным от запятой
    participants_first_group = "Иванов|Петров|Сидоров"
    participants_second_group = "Петров|Сидоров|Смирнов"

    # Вызываем функцию с явным указанием разделителя
    result = find_common_participants(participants_first_group, participants_second_group, '|')
    print("Общие участники (разделитель '|'):", result)