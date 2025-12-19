# -*- coding: utf-8 -*-
import requests
import time

# 服务器地址（替换成你的服务器WiFi IPv4，比如192.168.1.105）
SERVER_IP = "192.168.1.105"
DOWNLOAD_URL = f"http://{SERVER_IP}:8080/download_digital_goods"
LOGS_URL = f"http://{SERVER_IP}:8080/get_logs"

# 模拟100次下载（相当于100次数字商品购买）
def simulate_digital_purchases(count=100):
    print(f"开始模拟{count}次数字商品下载...")
    for i in range(count):
        try:
            response = requests.get(DOWNLOAD_URL, timeout=30)
            if response.status_code == 200:
                print(f"第{i+1}次下载成功")
            else:
                print(f"第{i+1}次下载失败，状态码：{response.status_code}")
            time.sleep(0.5)  # 每次间隔0.5秒，避免服务器压力
        except Exception as e:
            print(f"第{i+1}次下载报错：{e}")
            time.sleep(0.5)

# 执行模拟下载
if __name__ == '__main__':
    simulate_digital_purchases(100)
    # 模拟完成后，获取日志并保存到本地（后续分析用）
    logs_response = requests.get(LOGS_URL)
    if logs_response.status_code == 200:
        logs = logs_response.json()
        # 保存日志到Excel（用csv格式，无需额外安装库）
        with open("http_digital_logs.csv", "w", encoding="utf-8") as f:
            # 写入表头
            f.write("status,delay,file_size_mb,timestamp,error\n")
            for log in logs:
                error = log.get("error", "")
                f.write(f"{log['status']},{log['delay']:.3f},{log['file_size_mb']:.2f},{log['timestamp']},{error}\n")
        print("HTTP数字分发日志已保存到 http_digital_logs.csv")