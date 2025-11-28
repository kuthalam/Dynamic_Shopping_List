import requests

from RetailerInterface import get_price_amazon, get_price_walmart, get_price_target

def compare_prices(product_name):
    results = []
    results.append(get_price_amazon(product_name))
    results.append(get_price_walmart(product_name))
    results.append(get_price_target(product_name))

    ## Rank the results by price
    results = sorted(results, key=lambda x: x["price"])[:3] # Get top 3 cheapest
    cheapest = min(results, key=lambda x: x["price"])
    return cheapest, results

if __name__ == "__main__":
    product = "body lotion"
    cheapest, all_prices = compare_prices(product)

    print(f"Cheapest option for '{product}':")
    print(f"{cheapest['retailer']} - ${cheapest['price']} ({cheapest['url']})")

    print("\nAll prices:")
    for r in all_prices:
        print(f"{r['retailer']}: ${r['price']} ({r['url']})")
