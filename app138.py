def findcombo(n, index, coins, current):
    if index == len(coins) - 1:
        current[index] = n // coins[index]
        print(
            "500:", current[0],
            "100:", current[1],
            "10:", current[2],
            "5:", current[3],
            "1:", current[4],
        )
        return
    
    coinvalue = coins[index]
    for i in range(n // coinvalue + 1):
        current[index] = i
        remaining = n - i * coinvalue
        findcombo(remaining, index + 1, coins, current)

coins = [500, 100, 10, 5, 1]
n = int(input("Enter the amount of n: "))
current = [0] * len(coins)
findcombo(n, 0, coins, current)