
def fun(x):
    return x**2-6

def derivative(fun, x, h = 1e-5):
    return (fun(x) - fun(x - h))/h
    

def newton(fun, x_0, tol = 1e-6, max_it = 100):
    x = x_0

    for i in range(max_it):

        fun_prime = derivative(fun, x)

        fun_double_prime = derivative(
        lambda z: derivative(fun, z),
        x)

        x_new = x - fun_prime/fun_double_prime

        if abs(x_new - x) < tol:
            return(x_new)

        x = x_new

    return(x)

print(newton(fun, 2.8))


    
    