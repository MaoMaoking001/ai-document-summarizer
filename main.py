from pdf_reader import extract_text_from_pdf
from ai_service import summarize_text


def main():

    print("===== AI文档总结工具 =====")

    pdf_path = input("请输入PDF文件路径：").strip().strip('"')

    try:

        # 第一步：提取PDF文字
        print("\n正在读取PDF...")

        text = extract_text_from_pdf(pdf_path)

        print("PDF读取成功！")

        print(f"提取文字数量：{len(text)}")

        # 第二步：调用AI总结
        print("\n正在调用AI模型，请稍候...")

        summary = summarize_text(text)

        # 第三步：显示总结结果
        print("\n===== AI总结结果 =====")

        print(summary)

        # 第四步：保存总结结果
        with open(
            "summary.txt",
            "w",
            encoding="utf-8"
        ) as file:

            file.write(summary)

        print("\n总结已保存到 summary.txt")

    except Exception as e:

        print(f"\n程序运行出错：{e}")


if __name__ == "__main__":

    main()