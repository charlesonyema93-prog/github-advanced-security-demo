def summarize_sales(orders):
  if not orders:
    return {"orders": 0, "revenue": 0.0}

  revenue = sum{float(order["amount"]) for order in orders)

  return {
      "orders": len(orders),
      "revenue": round(revenue, 2)
  }


if __name__ == "__main__":
  sample_orders = [
    {"amount": 100},
    {"amount": 250},
    {"amount": 150}
  ]

  print(summarize_sales(sample_orders))
