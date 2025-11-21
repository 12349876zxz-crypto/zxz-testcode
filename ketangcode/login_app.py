# file: login_app.py
from flask import Flask, request, jsonify

app = Flask(__name__)

inventory = {"book": 10}

@app.route("/login")
def login_page():
    # 这里返回一段更“正式”的 HTML + CSS 代码
    return """
    <!DOCTYPE html>
    <html lang="zh-CN">
    <head>
        <meta charset="UTF-8">
        <title>企业级订单管理系统</title>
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
                box-sizing: border-box; /* 确保padding不撑大宽度 */
            }
            button {
                width: 100%;
                padding: 12px;
                background-color: #1877f2;
                color: white;
                border: none;
                border-radius: 5px;
                font-size: 16px;
                cursor: pointer;
                margin-top: 10px;
            }
            button:hover { background-color: #166fe5; }
            .footer { margin-top: 20px; font-size: 12px; color: #888; }
        </style>
    </head>
    <body>
        <div class="login-box">
            <h2>用户登录</h2>
            <form>
                <input type="text" id="username" placeholder="请输入账号" required>
                <input type="password" id="password" placeholder="请输入密码" required>
                <button type="button" id="login-btn">立即登录</button>
            </form>
            <div class="footer">© 2025 订单管理系统 v2.0</div>
        </div>
    </body>
    </html>
    """

@app.route("/order", methods=["POST"])
def order():
    return jsonify({"success": True})

if __name__ == "__main__":
    app.run(debug=True, port=5001)