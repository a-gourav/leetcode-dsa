from typing import List

class Cashier:
    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]):
        """
        Initialize the Cashier system.
      
        Args:
            n: Every nth customer will receive the discount
            discount: Discount percentage to apply
            products: List of product IDs
            prices: List of corresponding product prices
        """
        # Counter to track the number of customers
        self.customer_count = 0
        # Every nth customer gets a discount
        self.n = n
        # Discount percentage
        self.discount = discount
        # Dictionary mapping product ID to its price
        self.product_price_map = {product_id: price 
                                  for product_id, price in zip(products, prices)}

    def getBill(self, product: List[int], amount: List[int]) -> float:
        """
        Calculate the bill for a customer's purchase.
      
        Args:
            product: List of product IDs being purchased
            amount: List of quantities for each product
          
        Returns:
            Total bill amount after applying discount (if applicable)
        """
        # Increment customer counter
        self.customer_count += 1
      
        # Check if current customer is eligible for discount (every nth customer)
        discount_percentage = self.discount if self.customer_count % self.n == 0 else 0
      
        # Calculate total bill
        total_bill = 0.0
        for product_id, quantity in zip(product, amount):
            # Calculate subtotal for this product
            subtotal = self.product_price_map[product_id] * quantity
            # Apply discount if eligible and add to total
            total_bill += subtotal - (discount_percentage * subtotal) / 100
          
        return total_bill


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product, amount)
