def solve_linear_equation(a, b):
    if a == 0:
        if b == 0:
            return "Phương trình có vô số nghiệm"
        else:
            return "Phương trình vô nghiệm"
    else:
        return f"Phương trình có nghiệm x = {-b / a}"

a = float(input("Nhập a: "))
b = float(input("Nhập b: "))

result = solve_linear_equation(a, b)
print(result)
