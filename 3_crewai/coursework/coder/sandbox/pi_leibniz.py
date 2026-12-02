from decimal import Decimal, getcontext


def compute_pi_like_series(terms: int) -> Decimal:
    # Set enough precision for 1,000,000 terms
    getcontext().prec = 30

    total = Decimal(0)
    sign = Decimal(1)
    for i in range(terms):
        denominator = 2 * i + 1
        total += sign / Decimal(denominator)
        sign = -sign
    return total * 4


if __name__ == '__main__':
    result = compute_pi_like_series(1_000_000)
    print(result)
