# ==========================
# 第一部分：导入工具箱
# ==========================
import os
import glob

# 【详细解释】
# 1. import os:
#    - OS 是 "Operating System" (操作系统) 的缩写。
#    - Python 本身只是一门语言，它不知道怎么去操作你的电脑硬盘。
#    - 引入 os 模块，就像给 Python 配了一把“万能钥匙”，让它可以访问文件夹、删除文件、查看路径。
#
# 2. import glob:
#    - glob 是一个专门用来“模糊查找”文件的工具。
#    - 比如你想找硬盘里所有的“临时文件”，你不知道具体叫什么名字，但你知道它们后缀是 .tmp。
#    - glob 可以帮你把所有 .tmp 文件一次性“抓”出来，而不用一个一个去猜名字。


# ==========================
# 第二部分：定义核心功能函数
# ==========================
def clean_folder(folder_path, extensions):
    """
    这是一个我们自己定义的“功能包”（函数）。
    它的任务是：去一个地方，找特定的垃圾，然后把它们扔掉。

    参数说明：
    - folder_path: 要去哪个盘或者哪个文件夹（比如 "D:\\"）
    - extensions: 想要清理的文件后缀列表（比如 [".tmp", ".log"]）
    """

    # 初始化一个计数器，用来记录一共删了多少个文件
    count = 0

    # --- 1. 开始扫描（os.walk） ---
    # os.walk 会像树根一样，遍历指定路径下的所有文件夹和子文件夹
    for root, dirs, files in os.walk(folder_path):
        # --- 2. 遍历当前文件夹里的每一个文件 ---
        for file in files:
            # --- 3. 获取文件后缀名 ---
            # os.path.splitext(file) 会把文件名拆分成 ('名字', '.后缀')
            # 例如：('readme', '.txt')
            # 我们取 [-1] 就是取最后一个部分，也就是后缀
            ext = os.path.splitext(file)[
                -1
            ].lower()  # .lower() 把后缀转成小写，避免漏掉 .TMP

            # --- 4. 判断是不是我们要找的“垃圾” ---
            # 如果这个文件的后缀在我们定义的垃圾列表里
            if ext in extensions:
                try:
                    # --- 5. 拼接完整路径 ---
                    # root 是当前所在的文件夹路径，file 是文件名
                    # os.path.join 把它们拼起来变成完整的文件地址
                    file_path = os.path.join(root, file)

                    # --- 6. 执行删除 ---
                    # os.remove 就是执行“删除”动作
                    os.remove(file_path)

                    # --- 7. 计数 +1 ---
                    count += 1
                    # 打印出刚才删了什么，让你看个明白
                    print(f"已删除: {file_path}")

                except PermissionError:
                    # 【异常处理】
                    # 有些文件正在被电脑使用（比如系统文件、正在打开的文档），是删不掉的。
                    # 如果报错“权限不足”，程序不会崩溃，而是跳过这个文件继续运行。
                    print(f"跳过(正在使用): {file_path}")
                except Exception as e:
                    # 捕获其他未知错误
                    print(f"错误: {file_path} - {e}")

    # 函数执行完后，返回总共删了多少个文件
    return count


# ==========================
# 第三部分：主程序入口（人机交互）
# ==========================
if __name__ == "__main__":
    # --- 1. 打印欢迎语 ---
    print("=== 🧹 简易硬盘清理工具 v1.0 ===")
    print(
        "注意：本工具仅清理临时文件（.tmp, .log, .cache），请勿用于系统盘根目录（C:\\），以免误删系统文件。\n"
    )

    # --- 2. 获取用户输入 ---
    # input() 会暂停程序，等待你输入内容
    target_drive = input("请输入要清理的盘符路径 (例如 D:\\ 或 E:\\): ")

    # --- 3. 简单的路径检查 ---
    # 如果用户输入的是 "D:"，我们自动加上 "\"
    if target_drive.endswith(":"):
        target_drive += "\\"

    # --- 4. 定义“垃圾文件”的特征 ---
    # 这里列出了常见的临时文件后缀
    # 你可以根据需要修改这个列表，比如加上 ".bak" (备份文件)
    junk_extensions = [".tmp", ".log", ".cache", ".dmp", ".bak"]

    # --- 5. 再次确认（防止手滑）---
    print(f"\n即将扫描路径: {target_drive}")
    print(f"即将清理的文件类型: {junk_extensions}")

    # 等待用户输入 y 或 n
    confirm = input("确认执行清理吗？(输入 y 确认): ")

    # --- 6. 逻辑判断 ---
    # 如果用户输入的是 y 或者 Y
    if confirm.lower() == "y":
        print("\n开始清理，请稍候...")

        # 调用我们上面写好的 clean_folder 函数
        # 把路径和后缀列表传进去
        deleted_count = clean_folder(target_drive, junk_extensions)

        # 打印最终结果
        print(f"\n清理完成！共清理了 {deleted_count} 个文件。")
    else:
        print("操作已取消，程序退出。")
