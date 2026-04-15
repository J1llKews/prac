def fib(n, memo=None):
    print (n)
    global count
    count += 1

    if memo is None:
        memo = {}

    if n < 0:
        print('incorrect input')
    elif n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        if n in memo:
            return memo[n]
        memo[n] = fib(n-1, memo) + fib(n-2, memo)
        return memo[n]

count = 0

print(fib(25))
print("колво итераций ", count)