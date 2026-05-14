import segno
from segno import helpers
import os

def create_segno_qrcode(data, filename="qrcode.png", scale=10, border=4, 
                        dark="black", light="white", output_format="png"):
    """
    使用segno库创建二维码
    
    参数:
    - data: 要编码的内容
    - filename: 输出文件名
    - scale: 缩放比例（像素大小）
    - border: 边框大小
    - dark: 深色部分颜色
    - light: 浅色部分颜色
    - output_format: 输出格式 (png, svg, pdf, eps, txt等)
    """
    
    # 创建二维码
    qrcode = segno.make(data, error='h')  # error='h' 表示高容错率
    
    # 保存二维码
    if output_format == "png":
        qrcode.save(
            filename,
            scale=scale,
            border=border,
            dark=dark,
            light=light,
        )
    elif output_format == "svg":
        qrcode.save(
            filename,
            scale=scale,
            border=border,
            dark=dark,
            light=light,
        )
    elif output_format == "txt":
        # 文本形式的二维码
        ascii_art = qrcode.terminal(compact=True)
        with open(filename, 'w') as f:
            f.write(ascii_art)
    else:
        qrcode.save(filename)
    
    print(f"二维码已保存为: {filename}")
    return qrcode

def create_wifi_qrcode(ssid, password, security="WPA", filename="wifi_qr.png"):
    """创建WiFi连接二维码"""
    wifi_qr = helpers.make_wifi(
        ssid=ssid,
        password=password,
        security=security
    )
    wifi_qr.save(filename, scale=10)
    print(f"WiFi二维码已保存为: {filename}")
    return wifi_qr

def create_contact_qrcode(name, phone, email="", url="", filename="contact_qr.png"):
    """创建联系人二维码（vCard格式）"""
    contact_qr = helpers.make_vcard(
        name=name,
        displayname=name,
        phone=phone,
        email=email,
        url=url
    )
    contact_qr.save(filename, scale=10)
    print(f"联系人二维码已保存为: {filename}")
    return contact_qr

def create_email_qrcode(to, subject="", body="", filename="email_qr.png"):
    """创建邮件二维码"""
    email_qr = helpers.make_email(
        to=to,
        subject=subject,
        body=body
    )
    email_qr.save(filename, scale=10)
    print(f"邮件二维码已保存为: {filename}")
    return email_qr

def create_geo_qrcode(lat, lng, filename="geo_qr.png"):
    """创建地理位置二维码"""
    geo_qr = helpers.make_geo(lat, lng)
    geo_qr.save(filename, scale=10)
    print(f"地理位置二维码已保存为: {filename}")
    return geo_qr

def create_colorful_qrcode(data, filename="colorful_qr.png"):
    """创建彩色二维码"""
    qr = segno.make(data, error='h')
    
    # 使用渐变色
    qr.save(
        filename,
        scale=10,
        dark=[(0, 0, 255), (255, 0, 0)],  # 蓝色到红色渐变
        light=(255, 255, 200),  # 浅黄色背景
        border=5
    )
    print(f"彩色二维码已保存为: {filename}")
    return qr

def create_animated_qrcode(data_list, filename="animated_qr.gif"):
    """创建动态二维码（多帧）"""
    # 注意：这不是真正的动画二维码，而是展示不同内容的多个二维码
    for i, data in enumerate(data_list):
        qr = segno.make(data, error='h')
        qr.save(f"frame_{i}.png", scale=8)
        print(f"已创建帧 {i}: {data[:20]}...")
    
    print("注意：要创建真正的GIF动画，需要使用图像处理库合并多个PNG文件")

def show_qrcode_terminal(data):
    """在终端显示二维码（ASCII艺术）"""
    qr = segno.make(data, error='h')
    print("\n终端二维码显示:")
    print(qr.terminal(compact=True))

def create_custom_design_qrcode(data, filename="design_qr.png"):
    """创建自定义设计的二维码"""
    qr = segno.make(data, error='q')  # 中等容错率，更适合添加设计
    
    # 创建带背景图片的二维码
    qr.save(
        filename,
        scale=10,
        dark="#FF5733",  # 橙色
        light="#DAF7A6",  # 浅绿色
        border=3,
        # 可以添加更多设计选项
    )
    print(f"设计版二维码已保存为: {filename}")
    return qr

def batch_generate_qrcodes(data_list, prefix="qr_"):
    """批量生成二维码"""
    for i, data in enumerate(data_list):
        filename = f"{prefix}{i+1}.png"
        create_segno_qrcode(data, filename)
        print(f"已生成: {filename}")

def main():
    """主函数"""
    print("=" * 50)
    print("Segno 二维码生成器")
    print("=" * 50)
    
    print("\n请选择要创建的二维码类型:")
    print("1. 普通文本/URL二维码")
    print("2. WiFi连接二维码")
    print("3. 联系人二维码")
    print("4. 邮件二维码")
    print("5. 地理位置二维码")
    print("6. 彩色二维码")
    print("7. 终端显示二维码")
    print("8. 批量生成二维码")
    
    choice = input("\n请输入选择 (1-8): ").strip()
    
    if choice == "1":
        data = input("请输入要编码的内容: ").strip()
        if not data:
            data = "https://github.com/heuer/segno"
        filename = input("文件名 (默认: qrcode.png): ").strip() or "qrcode.png"
        create_segno_qrcode(data, filename)
        
    elif choice == "2":
        ssid = input("请输入WiFi名称 (SSID): ").strip()
        password = input("请输入WiFi密码: ").strip()
        security = input("加密方式 (WPA/WEP/无, 默认: WPA): ").strip() or "WPA"
        create_wifi_qrcode(ssid, password, security)
        
    elif choice == "3":
        name = input("请输入姓名: ").strip()
        phone = input("请输入电话: ").strip()
        email = input("请输入邮箱 (可选): ").strip()
        url = input("请输入网址 (可选): ").strip()
        create_contact_qrcode(name, phone, email, url)
        
    elif choice == "4":
        to = input("请输入收件人邮箱: ").strip()
        subject = input("请输入邮件主题 (可选): ").strip()
        body = input("请输入邮件内容 (可选): ").strip()
        create_email_qrcode(to, subject, body)
        
    elif choice == "5":
        lat = input("请输入纬度 (如: 31.2304): ").strip()
        lng = input("请输入经度 (如: 121.4737): ").strip()
        create_geo_qrcode(lat, lng)
        
    elif choice == "6":
        data = input("请输入要编码的内容: ").strip()
        create_colorful_qrcode(data)
        
    elif choice == "7":
        data = input("请输入要显示的内容: ").strip()
        show_qrcode_terminal(data)
        
    elif choice == "8":
        print("请输入多个内容（输入空行结束）:")
        data_list = []
        while True:
            data = input(f"内容 {len(data_list)+1}: ").strip()
            if not data:
                break
            data_list.append(data)
        if data_list:
            batch_generate_qrcodes(data_list)
        else:
            print("未输入任何内容")
    else:
        print("无效选择，创建默认二维码")
        create_segno_qrcode("Hello Segno!", "default_qr.png")

def show_install_instructions():
    """显示安装说明"""
    print("\n" + "=" * 50)
    print("安装和使用说明")
    print("=" * 50)
    print("\n1. 安装 segno 库:")
    print("   pip install segno")
    print("\n2. 如需生成PNG图片，还需要安装Pillow:")
    print("   pip install segno[pil]")
    print("\n3. 支持的输出格式:")
    print("   - PNG (需要Pillow)")
    print("   - SVG")
    print("   - PDF")
    print("   - EPS")
    print("   - TXT (ASCII艺术)")
    print("   - 终端显示")
    print("\n4. 基本用法示例:")
    print("   import segno")
    print("   qr = segno.make('Hello World')")
    print("   qr.save('hello.png')")
    print("\n5. 高级功能:")
    print("   - WiFi二维码")
    print("   - 联系人二维码 (vCard)")
    print("   - 邮件二维码")
    print("   - 地理位置二维码")
    print("   - 彩色和渐变二维码")
    print("   - 自定义设计")

if __name__ == "__main__":
    # 显示安装说明
    show_install_instructions()
    print("\n" + "=" * 50)
    
    # 运行主程序
    try:
        import segno
        main()
    except ImportError:
        print("\n错误: 未找到 segno 库")
        print("请先运行: pip install segno[pil]")
        
    # 示例：创建各种类型的二维码
    print("\n" + "=" * 50)
    print("快速示例:")
    print("=" * 50)
    
    # 简单示例
    qr = segno.make("https://github.com/heuer/segno")
    qr.save("example_qr.png", scale=5)
    print("✓ 已创建示例二维码: example_qr.png")
    
    # 终端显示
    print("\n终端二维码示例:")
    print(qr.terminal(compact=False))