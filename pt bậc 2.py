import math

def solve_quadratic_equation(a, b, c):
    if a == 0:
        # Trường hợp phương trình trở thành phương trình bậc nhất bx + c = 0
        if b == 0:
            if c == 0:
                return "Phương trình có vô số nghiệm"
            else:
                return "Phương trình vô nghiệm"
        else:
            return f"Phương trình có nghiệm x = {-c / b}"
    else:
        delta = b**2 - 4*a*c
        if delta < 0:
            return "Phương trình vô nghiệm"
        elif delta == 0:
            x = -b / (2*a)
            return f"Phương trình có nghiệm kép x = {x}"
        else:
            x1 = (-b + math.sqrt(delta)) / (2*a)
            x2 = (-b - math.sqrt(delta)) / (2*a)
            return f"Phương trình có hai nghiệm phân biệt x1 = {x1} và x2 = {x2}"

# Ví dụ
a = float(input("Nhập hệ số a: "))
b = float(input("Nhập hệ số b: "))
c = float(input("Nhập hệ số c: "))

result = solve_quadratic_equation(a, b, c)
print(result)
