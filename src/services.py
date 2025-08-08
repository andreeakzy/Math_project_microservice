from cache import cache

def pow_service(base: float, exponent: float) -> float:
    key = f"pow:{base}:{exponent}"
    cached = cache.get(key)
    if cached is not None:
        return cached
    result = base ** exponent
    cache.set(key, result)
    return result

def fib_service(n: int) -> int:
    memo = {0: 0, 1: 1}

    def fib(k):
        if k in memo:
            return memo[k]
        memo[k] = fib(k - 1) + fib(k - 2)
        return memo[k]

    return fib(n)

def fact_service(n: int) -> int:
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res
