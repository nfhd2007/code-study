# 参考答案 12：面向对象
class Order:
    def __init__(self, order_id, customer, amount):
        self.order_id = order_id
        self.customer = customer
        self.amount = amount

    def info(self) -> str:
        return f"订单{self.order_id} 客户{self.customer} 金额{self.amount}"

    def discount(self):
        return self.amount


class VipOrder(Order):
    def discount(self):
        return round(self.amount * 0.8, 2)

    def info(self) -> str:
        return super().info() + " [VIP]"


if __name__ == "__main__":
    o = Order(1, "张三", 100)
    assert o.discount() == 100
    assert "张三" in o.info()

    v = VipOrder(2, "李四", 100)
    assert v.discount() == 80.0
    assert "VIP" in v.info()
    print("✅ 12 通过")
