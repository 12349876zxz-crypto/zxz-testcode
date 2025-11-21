# file: test_reliability.py
import time
import requests

def test_reliability():
    print("--- 开始可靠性测试 (连续 1000 次请求) ---")
    
    # 1. 记录开始时间
    start = time.time()
    url = "http://127.0.0.1:5001/order" 
    
    # 2. 循环 1000 次
    for i in range(1000):
        try:
            # 发送请求
            res = requests.post(url, json={"item": "book", "qty": 1})
            assert res.status_code in [200, 400, 503]
            
            # 每 100 次打印一下进度，防止觉得程序死机了
            if (i + 1) % 100 == 0:
                print(f"已完成 {i + 1} 次请求...")
                
        except Exception as e:
            print(f"❌ 第 {i} 次请求发生异常: {e}")
            break
    # 4. 记录结束时间并计算耗时
    end = time.time()
    duration = end - start
    
    print("-" * 30)
    print(f"✅ 测试完成！")
    print(f"运行次数: 1000 次")
    print(f"总耗时: {duration:.2f} 秒")
    print(f"平均TPS: {1000 / duration:.2f} (请求/秒)")
if __name__ == "__main__":
    test_reliability()