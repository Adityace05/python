#Name:-Aditya khade
#Roll No.:-24CE10070

from math import radians, degrees, sin, cos, tan

# Question 1
print("Question 1")
P = 70e03
EI = 4.9e06
F_L = lambda L: 0.1 - ((P * L**3) / (3 * EI))
F_L_prime = lambda L: -((3 * P * L**2) / (3 * EI))

def newton_raphson(f, df, x0, maxiter = 10):
    print("Iteration", "Li", "f(Li)", "\t\tf'(Li)", sep='\t\t\t\t')
    i = 1
    while maxiter:
        p = f(x0)
        q = df(x0)
        print(i, f'{x0:.10f}', f'{p:.20f}', q, sep='\t\t\t\t')
        x1 = x0 - (p / q)
        x0 = x1
        maxiter -= 1
        i += 1
    
    return x1
    
def secant(f, x1, x2, maxiter = 10, p = lambda x: f'{x:.10f}'):
    print("Iteration", "L1", "L2", "\tf(L1)", "\t\tf(L2)", "\t\tL3", sep='\t\t\t\t')
    i = 1
    while maxiter:
        v1 = f(x1)
        v2 = f(x2)
        x3 = x2 - ((v2 * (x1 - x2)) / (v1 - v2))
        print(i, p(x1), p(x2), f'{v1:.20f}', f'{v2:.20f}', p(x3), sep='\t\t\t\t')

        x1 = x2
        x2 = x3
        maxiter -= 1
        i += 1
    
    return x3

def false_position(x0, x1, f, maxiter = 10, p = lambda x: f'{x:.10f}'):
    print("Iteration", "L1", "L2", "\tf(L1)", "\t\tf(L2)", "\t\tL3", sep='\t\t\t\t')
    step = 0
    while maxiter:
        step += 1
        v0 = f(x0)
        v1 = f(x1)


        x2 = x0 - (x1-x0) * v0/( v1 - v0 )
        print(step, p(x0), p(x1), f'{v0:.20f}', f'{v1:.20f}', p(x2), sep='\t\t\t\t')

        if f(x0) * f(x2) < 0:
            x1 = x2
        else:
            x0 = x2
        
        maxiter -= 1

    return x2

print("Using Newton-Raphson method")
tv = newton_raphson(F_L, F_L_prime, 1.5)
print(f'True value: {round(tv, 3)}')

print("\nUsing Secant method")
tv = secant(F_L, 1, 5)
print(f'True value: {round(tv, 3)}\n')

# Question 2
print("Question 2")

cp = 5e03
phid = radians(25)
y = 18e03
z = 6
FoS = 1.5
F_B = lambda B: FoS - (cp / (yz * sin(B) * cos(B)) + (tan(phid) / tan(B)))
yz = y * z

print("Using secant method")
tv = secant(F_B, radians(15), radians(22), maxiter=7, p = lambda x: f'{round(degrees(x), 5):.10f}')
print(f'True value: {round(degrees(tv), 3)}\n')

print("Using false position method")
tv = false_position(radians(15), radians(22), F_B, p=lambda x: f'{round(degrees(x), 5):.10f}')
print(f'True value: {round(degrees(tv), 3)}')
