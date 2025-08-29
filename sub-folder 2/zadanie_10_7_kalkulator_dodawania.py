# 10.7

while True:
    number_1 = input("Podaj liczbę: ")
    number_2 = input("Podaj kolejną liczbę: ")

    try:
        sum = int(number_1) + int(number_2)
    except ValueError:
        print('Wszystkie podawane wartości muszą stanowić liczby, a nie litery.')
    else:
        print(f'Suma z dodanych liczb to: {sum}.')