def best_chocolate(prices,window_size):
    current_sum  = sum(prices[0:window_size])
    best_total = current_sum

    print(f"Window 1: {prices[0:window_size]} == {current_sum}")
    for i in range(window_size, len(prices)):
        left_chocolate = prices[i - window_size]
        right_chocolate = prices[i]

        current_sum = current_sum - left_chocolate + right_chocolate
        window = prices[i - window_size +1:i+1]
        print(f"Window: {window} == {current_sum}")

        if current_sum > best_total:
            best_total = current_sum

    return best_total

prices = [1, 2, 3, 4, 5, 6, 7, 8, 9]
answer = best_chocolate(prices, 3)
print("best total:", answer)
