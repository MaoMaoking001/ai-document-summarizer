import pymupdf
import os


# 暂时设置最大PDF页数
MAX_PAGES = 200


def extract_text_from_pdf(pdf_path):
    """
    从PDF文件中提取文字，并进行基础异常检查。
    """

    # 1. 检查文件是否存在
    if not os.path.exists(pdf_path):
        raise FileNotFoundError("找不到PDF文件，请检查文件路径。")

    # 2. 检查文件大小
    if os.path.getsize(pdf_path) == 0:
        raise ValueError("PDF文件为空，请选择有效文件。")

    doc = None

    try:
        # 3. 打开PDF
        doc = pymupdf.open(pdf_path)

        # 4. 检查是否为PDF
        if not doc.is_pdf:
            raise ValueError("上传的文件不是有效的PDF文件。")

        # 5. 检查页数
        if len(doc) == 0:
            raise ValueError("PDF没有任何页面。")

        if len(doc) > MAX_PAGES:
            raise ValueError(
                f"PDF页数过多（{len(doc)}页），"
                f"目前最多支持{MAX_PAGES}页。"
            )

        all_text = []
        total_chars = 0

        # 6. 提取每页文字
        for page_number, page in enumerate(doc):

            text = page.get_text()

            if text.strip():
                all_text.append(text)
                total_chars += len(text.strip())

        full_text = "\n".join(all_text)

        # 7. 检查提取结果
        if not full_text.strip():
            raise ValueError(
                "没有提取到文字。"
                "该PDF可能是扫描件或图片型PDF，"
                "目前暂不支持OCR识别。"
            )

        print(f"PDF共{len(doc)}页。")
        print(f"成功提取约{total_chars}个字符。")

        return full_text

    except Exception as e:

        if isinstance(e, (ValueError, FileNotFoundError)):
            raise

        raise RuntimeError(
            f"PDF读取失败，请检查文件是否损坏或受密码保护。原始错误：{e}"
        )

    finally:

        # 8. 无论成功还是失败，都关闭PDF
        if doc is not None:
            doc.close()


if __name__ == "__main__":

    pdf_path = input("请输入PDF文件路径：").strip().strip('"')

    try:

        result = extract_text_from_pdf(pdf_path)

        print("\n===== PDF文字提取成功 =====")

        print(result[:2000])

        print("\n===== 提取完成 =====")

        print(f"总字符数：{len(result)}")

    except Exception as e:

        print(f"发生错误：{e}")