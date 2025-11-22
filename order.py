class Order:
    def __init__(self, order_id: int, customer_id: int, coffee_id: int, store=None):
        self.order_id = order_id
        self._customer_id = customer_id
        self._coffee_id = coffee_id
        self._store = store  
