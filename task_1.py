import timeit

COINS = [50, 25, 10, 5, 2, 1]


def find_coins_greedy(amount):
    """Find coins by greedy algorithm."""
    result = {}
    rest = amount

    for coin in COINS:
        count = rest // coin
        if count > 0:
            result[coin] = count
            rest -= coin * count
    return result


def find_min_coins(amount):
    """Find minimum coins by dynamic programming."""
    min_coins = [0] + [float("inf")] * amount
    last_coin = [0] * (amount + 1)

    for current_amount in range(1, amount + 1):
        for coin in COINS:
            if coin <= current_amount and min_coins[current_amount - coin] + 1 < min_coins[current_amount]:
                min_coins[current_amount] = min_coins[current_amount - coin] + 1
                last_coin[current_amount] = coin

    result = {}
    current_amount = amount
    while current_amount > 0:
        coin = last_coin[current_amount]
        result[coin] = result.get(coin, 0) + 1
        current_amount -= coin
    return result


def main():
    amount = 113
    print("Amount:", amount)
    print("Greedy:", find_coins_greedy(amount))
    print("Dynamic programming:", find_min_coins(amount))

    big_amount = 10000
    greedy_time = timeit.timeit(lambda: find_coins_greedy(big_amount), number=1000)
    dp_time = timeit.timeit(lambda: find_min_coins(big_amount), number=100)

    print(f"Greedy time for {big_amount}: {greedy_time:.6f} sec / 1000 runs")
    print(f"DP time for {big_amount}: {dp_time:.6f} sec / 100 runs")


if __name__ == "__main__":
    main()
