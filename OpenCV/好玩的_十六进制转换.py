def str_to_hex(text):
    # 将字符串编码为字节（默认 UTF-8），再转为十六进制
    hex_result = text.encode('utf-8').hex()
    return hex_result

# 获取用户输入
user_input = input("请输入要转换的内容：")

# 转换并输出
hex_output = str_to_hex(user_input)
print(f"十六进制结果：{hex_output}")