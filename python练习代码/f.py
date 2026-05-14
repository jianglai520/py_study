import os
import requests
from bs4 import BeautifulSoup

def download_images(url, save_folder="images"):
    """
    下载指定网页中的所有图片
    :param url: 目标网页地址
    :param save_folder: 图片保存路径（默认创建images文件夹）
    """
    # 创建保存目录
    os.makedirs(save_folder, exist_ok=True)
    
    # 发送网络请求
    response = requests.get(url)
    response.raise_for_status()  # 检查请求是否成功
    
    # 解析HTML内容
    soup = BeautifulSoup(response.text, 'html.parser')
    img_tags = soup.find_all('img')  # 查找所有<img>标签
    
    # 遍历并下载图片
    for i, img in enumerate(img_tags):
        img_url = img.get('src')
        if not img_url:
            continue
        
        # 补全相对路径的URL
        if img_url.startswith('//'):
            img_url = 'https:' + img_url
        elif img_url.startswith('/'):
            img_url = url + img_url
        
        try:
            # 下载图片
            img_data = requests.get(img_url, timeout=10).content
            # 生成保存路径
            filename = f"image_{i+1}.jpg"
            save_path = os.path.join(save_folder, filename)
            # 保存文件
            with open(save_path, 'wb') as f:
                f.write(img_data)
            print(f"已下载: {filename}")
        except Exception as e:
            print(f"下载失败: {img_url} - 错误: {str(e)}")

if __name__ == "__main__":
    # 示例：下载必应首页图片（替换成任何网页地址）
    download_images("https://cn.bing.com")
