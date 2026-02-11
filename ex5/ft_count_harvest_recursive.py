def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))

    def recurs(day):
        if day > days:
            print("Harvest time!")
            return
        print(f"Day {day}")
        recurs(day + 1)
    recurs(1)
