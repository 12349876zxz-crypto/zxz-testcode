from flask import Flask, request, jsonify

app = Flask(__name__)

# 模拟库存（保留这个是为了兼容之前的负载测试）
inventory = {"book": 10}

@app.route("/login", methods=["GET", "POST"])
def login():
    # 1. 如果是浏览器访问 (GET请求) -> 返回漂亮的登录页面
    if request.method == "GET":
        return """
        <!DOCTYPE html>
        <html lang="zh-CN">
        <head>
            <meta charset="UTF-8">
            <title>企业级订单管理系统 - 安全版</title>
            <style>
                body {
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                    background-color: #f0f2f5;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    height: 100vh;
                    margin: 0;
                }
                .login-box {
                    background-color: white;
                    padding: 40px;
                    border-radius: 10px;
                    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
                    width: 350px;
                    text-align: center;
                }
                h2 { color: #333; margin-bottom: 20px; }
                input {
                    width: 100%;
                    padding: 12px;
                    margin: 10px 0;
                    border: 1px solid #ccc;
                    border-radius: 5px;
                    box-sizing: border-box;
                }
                button {
                    width: 100%;
                    padding: 12px;
                    background-color: #d93025; /* 改成红色，显示这是安全测试版 */
                    color: white;
                    border: none;
                    border-radius: 5px;
                    font-size: 16px;
                    cursor: pointer;
                    margin-top: 10px;
                }
                button:hover { background-color: #b02a20; }
                .footer { margin-top: 20px; font-size: 12px; color: #888; }
            </style>
        </head>
        <body>
            <div class="login-box">
                <h2>安全登录系统</h2>
                <form>
                    <input type="text" id="username" placeholder="请输入账号" required>
                    <input type="password" id="password" placeholder="请输入密码" required>
                    <button type="button" id="login-btn">立即登录</button>
                </form>
                <div class="footer">© 2025 安全测试专用 v3.0</div>
            </div>
        </body>
        </html>
        """
    
    # 2. 如果是测试脚本提交数据 (POST请求) -> 处理登录逻辑 + SQL注入检测
    if request.method == "POST":
        data = request.json
        if not data:
            return jsonify({"error": "Invalid JSON"}), 400
            
        username = data.get("username", "")
        password = data.get("password", "")
        
        # 打印日志方便观察
        print(f"⚠️ 收到登录请求：用户={username}, 密码={password}")

        # --- 关键点：模拟 SQL 注入防御 ---
        # 检查是否包含 ' OR 1=1 或 -- 这些黑客常用字符
        if "' OR 1=1" in username or "--" in username:
            print("🚨 警告：检测到 SQL 注入攻击！已拦截！")
            return jsonify({"error": "检测到 SQL 注入攻击！请求被拦截。"}), 400
        
        # 正常账号验证 (模拟数据库查询)
        if username == "admin" and password == "123456":
            return jsonify({"success": True, "msg": "登录成功"})
        else:
            return jsonify({"error": "用户名或密码错误"}), 401

# 保留之前的订单接口，防止报错
@app.route("/order", methods=["POST"])
def order():
    return jsonify({"success": True})

if __name__ == "__main__":
    # 端口保持 5001
    app.run(debug=True, port=5001)