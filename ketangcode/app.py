# file: app.py
from flask import Flask, request, jsonify

app = Flask(__name__)

# 模拟库存数据 (内存中)
inventory = {"book": 10000000} 

@app.route("/order", methods=["POST"])
def order():
    # 获取请求参数
    data = request.json
    if not data:
        return jsonify({"error": "Invalid JSON"}), 400
        
    item = data.get("item")
    # 原代码: qty = data.get("qty", 1)
    # 修改后:
    qty = data.get("quantity", 1)

    # 1. 检查商品是否存在
    if item not in inventory:
        return jsonify({"error": "不存在的商品"}), 400
    
    # 2. 检查库存是否充足
    if inventory[item] < qty:
        return jsonify({"error": "库存不足"}), 400
    
    # 3. 扣减库存
    inventory[item] -= qty
    
    # 返回成功响应
    return jsonify({"success": True, "剩余库存": inventory[item]})

if __name__ == "__main__":
    app.run(debug=True)