# ============================================================
# 题目 12：面向对象 —— 封装 / 继承 / 多态
# 知识点：class、__init__、self、实例属性、方法重写、super()
# 难度：⭐⭐⭐ 中级（重点）
# ------------------------------------------------------------
# 要求：
#   1. 定义 Order 类：
#      - __init__(self, order_id, customer, amount)，存为实例属性；
#      - info(self)：返回字符串 "订单{id} 客户{customer} 金额{amount}"；
#      - discount(self)：返回原价 amount。
#   2. 定义 VipOrder(Order) 子类：
#      - 重写 discount()：金额打 8 折，round(金额*0.8, 2)；
#      - 重写 info()：在父类 info 结果后追加 " [VIP]"（用 super().info()）。
#
# 示例：
#   Order(1, "张三", 100).discount()        -> 100
#   VipOrder(2, "李四", 100).discount()     -> 80.0
#   VipOrder(2, "李四", 100).info() 含 "VIP"
# ============================================================


class Order:
    def __init__(self, order_id, customer, amount):
        # TODO: 赋值给 self.order_id / self.customer / self.amount
        ...

    def info(self) -> str:
        # TODO: 返回描述字符串
        ...

    def discount(self):
        # TODO: 返回原价
        ...


class VipOrder(Order):
    def discount(self):
        # TODO: 8 折，round(..., 2)
        ...

    def info(self) -> str:
        # TODO: super().info() + " [VIP]"
        ...


if __name__ == "__main__":
    o = Order(1, "张三", 100)
    assert o.discount() == 100
    assert "张三" in o.info()

    v = VipOrder(2, "李四", 100)
    assert v.discount() == 80.0
    assert "VIP" in v.info()
    print("✅ 12 通过")
