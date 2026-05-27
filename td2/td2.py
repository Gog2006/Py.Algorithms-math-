# imports
from math import sin, cos, pi

# algorithm that calculates the area of the polygon around the circle with radius r(1) 
r = 1 
alpha_0 = 2 * pi / 3
# n N is the number of the sides of the polygon, n=0 is N=3, n=1 is N=6, n=2 is N=12, n=3 is N=24, n=4 is N=48

def alpha(i):
    return alpha_0 / (2 ** i)


def aire_poligone(n, r):
    
    # Formula: 3 * r^2 * 2^n * sin(alpha(n) / 2)
    alpha_n = alpha(n)
    angle = alpha_n / 2
    return 3 * (r ** 2) * (2 ** n) * sin(angle)


def Rn(n):
    # Rn = 1 / cos(alpha(n) / 2)
    return 1 / cos(alpha(n) / 2)


def aire_poligone_exterieur(n, r):
    """Calculate the area of the exterior polygon"""
    return (Rn(n) ** 2) * aire_poligone(n, r)


# Main 
if __name__ == "__main__":
    r = 1
    circle_area = pi * r ** 2

    for n in range(999, 1001):
        alpha_val = alpha(n)
        interior = aire_poligone(n, r)
        exterior = aire_poligone_exterieur(n, r)
        
        print(f"\nn = {n}")
        print(f"Number of sides (N) = {3 * (2 ** n)}")
        print(f"Alpha({n}) = {alpha_val}")
        print(f"Interior polygon area: {interior}")
        print(f"Exterior polygon area: {exterior}")
        print(f"Circle area (pi * r^2) = {circle_area}")
        print(f"Error interior: {abs(interior - circle_area)}")
        print(f"Error exterior: {abs(exterior - circle_area)}")