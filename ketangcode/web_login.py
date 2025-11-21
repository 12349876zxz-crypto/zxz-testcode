# file: web_login.py
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/login", methods=["GET", "POST"])
def login():
    # GET 请求：返回带样式的美化 HTML 页面
    if request.method == "GET":
        return """
        <!DOCTYPE html>
        <html lang="zh-CN">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Web登录功能测试</title>
            <style>
                /* 页面整体背景样式 */
                body {
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                    background: linear-gradient(120deg, #a1c4fd 0%, #c2e9fb 100%);
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    height: 100vh;
                    margin: 0;
                }

                /* 登录卡片样式 */
                .login-card {
                    background-color: white;
                    padding: 40px;
                    border-radius: 12px;
                    box-shadow: 0 8px 20px rgba(0,0,0,0.1);
                    width: 100%;
                    max-width: 360px;
                    text-align: center;
                }

                h2 {
                    color: #333;
                    margin-bottom: 25px;
                    font-weight: 600;
                }

                /* 输入框组 */
                .input-group {
                    margin-bottom: 15px;
                    text-align: left;
                }

                label {
                    display: block;
                    font-size: 14px;
                    color: #666;
                    margin-bottom: 5px;
                }

                /* 关键点：这里的 ID (username, password) 必须和测试脚本一致 */
                input {
                    width: 100%;
                    padding: 10px;
                    border: 1px solid #ddd;
                    border-radius: 6px;
                    box-sizing: border-box;
                    outline: none;
                    transition: border 0.3s;
                }

                input:focus {
                    border-color: #4facfe;
                }

                /* 登录按钮样式 */
                button {
                    width: 100%;
                    padding: 12px;
                    background-color: #4facfe;
                    background-image: linear-gradient(to right, #4facfe 0%, #00f2fe 100%);
                    color: white;
                    border: none;
                    border-radius: 6px;
                    font-size: 16px;
                    cursor: pointer;
                    margin-top: 10px;
                    font-weight: bold;
                }

                button:hover {
                    opacity: 0.9;
                }

                /* 消息提示区域 */
                #message {
                    margin-top: 20px;
                    font-size: 14px;
                    min-height: 20px;
                }
            </style>
        </head>
        <body>
            <div class="login-card">
                <h2>系统登录</h2>
                
                <div class="input-group">
                    <label>账号</label>
                    <input type="text" id="username" placeholder="请输入用户名">
                </div>

                <div class="input-group">
                    <label>密码</label>
                    <input type="password" id="password" placeholder="请输入密码">
                </div>

                <button id="login-btn" onclick="submitLogin()">立即登录</button>
                
                <p id="message"></p>
            </div>

            <script>
                function submitLogin() {
                    const u = document.getElementById('username').value;
                    const p = document.getElementById('password').value;
                    const msg = document.getElementById('message');

                    // 前端简单反馈
                    msg.innerText = "正在验证...";
                    msg.style.color = "#666";

                    fetch('/login', {
                        method: 'POST',
                        headers: {'Content-Type': 'application/json'},
                        body: JSON.stringify({username: u, password: p})
                    })
                    .then(response => response.json())
                    .then(data => {
                        msg.innerText = data.msg;
                        if (data.msg === "登录成功") {
                            msg.style.color = "green";
                        } else {
                            msg.style.color = "red";
                        }
                    });
                }
            </script>
        </body>
        </html>
        """
    
    # POST 请求：后端逻辑验证
    if request.method == "POST":
        data = request.json
        u = data.get("username")
        p = data.get("password")
        
        # 虽然作业报告里不提账号密码，但代码里必须有逻辑，否则永远报错
        # 默认正确账号: admin / 123456
        if u == "admin" and p == "123456":
            return jsonify({"msg": "登录成功"})
        elif not u or not p:
            return jsonify({"msg": "用户名或密码不能为空"})
        else:
            return jsonify({"msg": "用户名或密码错误"})

if __name__ == "__main__":
    # 使用 5002 端口，防止冲突
    app.run(debug=True, port=5002)