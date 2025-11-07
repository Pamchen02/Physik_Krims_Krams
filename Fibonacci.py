import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patch
import matplotlib.animation as animation

laenge = 1400 # nach 1477 wirds zu inf

# < >

def calc_next(fib_array, last_number):
    last_number = last_number + 1
    fib_array[last_number] = fib_array[last_number-1] + fib_array[last_number-2]

    return fib_array, last_number


def re_calc(laenge):
    fib_array = np.zeros(laenge)
    fib_array[1] = 1
    last_number = 1
    while fib_array[-1] == 0:
        fib_array, last_number = calc_next(fib_array, last_number)

    np.savetxt("Ergebnisse/Fibonacci_numbers.txt", fib_array)


def calc_all(start, fib_array):
    last_number = start
    while fib_array[-1] == 0:
        fib_array, last_number = calc_next(fib_array, last_number)

    np.savetxt("Ergebnisse/Fibonacci_numbers.txt", fib_array)


def calc_points(laenge):
    fib_array = np.loadtxt("Ergebnisse/Fibonacci_numbers.txt")
    vektors = np.zeros((4,2))
    vektors[0][:] = [-1, -1]
    vektors[1][:] = [1, -1]
    vektors[2][:] = [1, 1]
    vektors[3][:] = [-1, 1]

    fib_vektors = np.zeros((laenge, 2))
    current_vek = np.zeros(2)
    for index, fib in enumerate(fib_array):
        current_vek += np.array(vektors[index%4][:]*fib_array[index])
        fib_vektors[index][:] = current_vek

    np.savetxt("Ergebnisse/Fibonacci_sprial.txt", fib_vektors)


def main(laenge):
    load_array = np.loadtxt("Ergebnisse/Fibonacci_numbers.txt")
    load_len = len(load_array)
    fib_array = np.zeros(laenge)
    fib_array[:load_len] = load_array
    if load_len < laenge:
        print("test")
        re_calc(laenge)

    calc_points(laenge)



main(laenge=laenge)
