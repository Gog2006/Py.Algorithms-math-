#region exercise 1.1 : function recursive definition of a sequence
#region functions
def u_recursive1(n):
    # u(n) = n!
    # u(n+1) = (n+1) * u(n)
    if n<2:
        return 1
    else:
        return n * u_recursive1(n - 1) 
#endregion
# endregion



#region exercise 1.2 : loop definition of a sequence

#region functions
def u_recursive2(n):
   fact = 1
   for i in range(1, n + 1):
       fact *= i
   return fact
#endregion

# endregion


#region exercise 2.1 : series Geometrics
# a appartient ]0, inf[ but a!=1
#U(n)=1+.....+ a^n
def u_geometric1(a, n):
    if n == 0:
        return 1
    else:
        return u_geometric1(a, n - 1) + a ** n
#endregion




# region Main
def main():
    n = 2;  # Example value for n
    print("u dans le rang ", n, " = ", u_recursive1(n))#exercice 1.1
    print("u dans le rang ", n, " = ", u_recursive2(n))#exercice 1.2
    print("u dans le rang ", n, " = ", u_geometric1(2, n))#exercice 2.1 wirh a=2



#TO TEST THE LIMIT OF THE RECURSION, WE CAN UNCOMMENT THE FOLLOWING LINES
    # n=1000;
    # print("u dans le rang ", n, " = ", u_recursive1(n))#exercice 1.1 error de depassement de la pile
    # print("u dans le rang ", n, " = ", u_recursive2(n))#exercice 1.2 ok
    # print("u dans le rang ", n, " = ", u_geometric(2, n))#exercice 2



if __name__ == "__main__":
    main()