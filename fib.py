def n_fib(i, n, memo=None):
    print(i)
    global count
    count += 1

    if memo is None:
        memo = {}


    if i <= 0:
        return 0
    if 1 <= i <= n:
        return 1

    if i in memo:
        return memo[i]


    s = 0
    for k in range(1, n+1):
        s += n_fib(i - k, n, memo)

    memo[i] = s
    return s


count = 0
print(n_fib(9, 2)) 
print("кол-во итераций:", count)
