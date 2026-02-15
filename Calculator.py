def add(n1, n2):
    return n1 + n2
def subtract(n1, n2):
    return n1 - n2
def mult(n1, n2):
    return n1 * n2
def div(n1, n2):
    return n1 / n2
operations = {
    "+": add,
    "-": subtract,
    "*": mult,
    "/": div,
}
New_calc = "n"
while (True):
    if (New_calc == "n"):
        F_num = float(input("\nWhat's the first number?: "))
    else:
        F_num = Output
    print("+\n-\n*\n/")
    operation = input("Pick an operation: ")
    if operation not in operations:
        print("Invalid operation")
        continue
    N_num = float(input("What's the next number?: "))
    Output = operations[operation](F_num, N_num)
    Statement = f"{F_num} {operation} {N_num} = {Output}"
    print(Statement)
    New_calc = input(f"Type 'y' to continue calculating with {Output}, or type 'n' to start a new calculation else type 'exit' to exit: ")
    if New_calc == "exit":
        break
    elif New_calc == "y":
        continue
    elif New_calc == "n":
        continue
    else:
        print("Invalid input.\nNew Calculation:")
        New_calc = 'n'
