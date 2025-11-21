# file: login_app.py
from flask import Flask, request, jsonify

app = Flask(__name__)

# --- 模拟数据库状态 ---
# True = 正常, False = 数据库断开
db_status = True 

# 模拟库存
inventory = {"book": 10}

# --- 1. 故障模拟接口 (用来替代 Docker stop/start) ---
@app.route("/admin/db_switch", methods=["POST"])
def toggle_db():
    global db_status
    action = request.json.get("action")
    if action == "stop":
        db_status = False
        return jsonify({"msg": "数据库已断开 (模拟故障)"})
    elif action == "start":
        db_status = True
        return jsonify({"msg": "数据库已恢复"})
    return jsonify({"error": "无效指令"}), 400

# --- 2. 登录接口 (保持不变) ---
@app.route("/login", methods=["GET"])
def login_page():
    return "<h1>登录页面</h1>"

# --- 3. 订单接口 (增加容错检测) ---
@app.route("/order", methods=["POST"])
def order():
    # 【关键点】每次下单前，先检查数据库连没连上
    if not db_status:
        # 如果数据库断了，返回 503 Service Unavailable
        return jsonify({"error": "数据库连接失败，请稍后再试"}), 503

    # --- 正常的业务逻辑 ---
    data = request.json
    item = data.get("item")
    qty = data.get("qty", 1)

    if item not in inventory:
        return jsonify({"error": "不存在的商品"}), 400
    if inventory[item] < qty:
        return jsonify({"error": "库存不足"}), 400
    
    inventory[item] -= qty
    return jsonify({"success": True, "剩余库存": inventory[item]})

if __name__ == "__main__":
    app.run(debug=True, port=5001)