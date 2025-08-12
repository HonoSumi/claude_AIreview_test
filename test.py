import os

def read_file():
    # 模拟用户输入（实际可能是从HTTP请求参数获取）
    user_input = input("Enter the file name: ")
    
    # 不安全的路径拼接，可能导致路径穿越
    base_dir = "/var/www/uploads/"
    file_path = os.path.join(base_dir, user_input)
    
    # 规范化路径（但这不足以防止所有路径穿越）
    file_path = os.path.normpath(file_path)
    
    # 检查是否仍在基目录中（不完美的防护）
    if not file_path.startswith(base_dir):
        print("Access denied!")
        return
    
    try:
        with open(file_path, "r") as f:
            content = f.read()
            print(f"File content:\n{content}")
    except FileNotFoundError:
        print("File not found!")
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    read_file()
