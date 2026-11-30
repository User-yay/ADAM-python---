def no_notes(a):
    q = [2000, 500, 200, 100, 50, 20, 10, 5, 2, 1]
    x = 0
    for i in range(10):
        q = Q[i]
        x = a//q
        print("Notes of {} = {}". format(x.q))
        a = a%q

amount = int(input("enter total amount"))
no_notes