# -*- coding: utf-8 -*-
from flask import Flask, send_file, jsonify
import os
import time

app = Flask(__name__)
# 数字商品路径（替换成你的文件路径，比如Windows：C:/Users/XXX/Desktop/digital_product/ebook_test.pdf）
PRODUCT_PATH = r"C:/Users/你的用户名/Desktop/digital_product/ebook_test.pdf"

# 记录每次请求的日志（用于后续统计指标）
request_logs = []

# 数字商品下载接口（模拟网购数字商品下单后下载）
@app.route('/download_digital_goods', methods=['GET'])
def download_digital():
    start_time = time.time()  # 记录请求开始时间
    try:
        # 发送数字商品文件（as_attachment=True表示下载）
        response = send_file(
            PRODUCT_PATH,
            as_attachment=True,
            download_name="我的数字电子书.pdf"
        )
        # 记录请求成功日志（耗时、状态、文件大小）
        end_time = time.time()
        delay = end_time - start_time  # 分发延迟（秒）
        file_size = os.path.getsize(PRODUCT_PATH) / 1024 / 1024  # 文件大小（MB）
        request_logs.append({
            "status": "success",
            "delay": delay,
            "file_size_mb": file_size,
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
        })
        return response
    except Exception as e:
        # 记录请求失败日志
        end_time = time.time()
        request_logs.append({
            "status": "fail",
            "delay": end_time - start_time,
            "error": str(e),
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
        })
        return jsonify({"error": "下载失败"}), 500

# 查看日志接口（方便后续导出数据）
@app.route('/get_logs', methods=['GET'])
def get_logs():
    return jsonify(request_logs)

if __name__ == '__main__':
    # host='0.0.0.0'允许局域网访问，port=8080（和之前一致）
    app.run(host='0.0.0.0', port=8080, debug=True)