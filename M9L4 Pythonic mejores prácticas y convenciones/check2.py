def calc_points(a, b, c):
    total = a + b + c
    return total


def sort_students():
    harry = 20
    hermione = 25
    ron = 18
    draco = 30
    gryffindor = calc_points(harry, hermione, ron)
    slytherin = calc_points(draco, 0, 0)
    print("Puntos de Gryffindor: ", gryffindor)
    print("Puntos de Slytherin: ", slytherin)


sort_students()
