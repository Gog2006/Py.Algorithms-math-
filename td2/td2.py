# imports
from math import sin, cos, pi

# algorithm that calculates the area of the polygon around the circle with radius r(1) 
r = 1 
alpha_0 = 2 * pi / 3


def alpha(i):
    return alpha_0 / (2 ** i)


def aire_poligone(n, r):
    # Formula: 3 * r^2 * 2^n * (1/2) * sin(alpha(n) / (2(n+1)))
    return 3 * (r ** 2) * (2 ** n) * (1/2) * sin(alpha(n) / (2 * (n + 1)))


def Rn(n):
    # Rn = 1 / cos(alpha(n) / 2(n+1))
    return 1 / cos(alpha(n) / (2 * (n + 1)))


def aire_poligone_exterieur(n, r):
    return (Rn(n) ** 2) * aire_poligone(n, r)





# Main execution
if __name__ == "__main__":
    for n in range(0, 5):
        print(f"\n--- Iteration {n} ---")
        print(f"Alpha({n}) = {alpha(n)}")
        print(f"Interior polygon area (n={n}): {aire_poligone(n, r)}")
        print(f"Rn({n}) = {Rn(n)}")
        print(f"Exterior polygon area (n={n}): {aire_poligone_exterieur(n, r)}")