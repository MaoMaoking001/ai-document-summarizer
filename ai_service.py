import requests
import os

# 每个文本块最多约6000个字符
CHUNK_SIZE = 6000


def split_text(text, chunk_size=CHUNK_SIZE):
    """将长文本切分成多个文本块"""

    text = text.strip()

    if not text:
        return []

    chunks = []
    current_chunk = ""

    paragraphs = text.split("\n")

    for paragraph in paragraphs:

        paragraph = paragraph.strip()

        if not paragraph:
            continue

        # 如果单个段落太长，就按字符长度切分
        if len(paragraph) > chunk_size:

            if current_chunk:
                chunks.append(current_chunk)
                current_chunk = ""

            for i in range(0, len(paragraph), chunk_size):
                chunks.append(paragraph[i:i + chunk_size])

            continue

        # 如果加入新段落后超过限制，就先保存当前块
        if len(current_chunk) + len(paragraph) > chunk_size:

            if current_chunk:
                chunks.append(current_chunk)

            current_chunk = paragraph

        else:

            current_chunk += "\n" + paragraph

    if current_chunk:
        chunks.append(current_chunk)

    return chunks

def call_ai(prompt):
    """根据运行环境选择云端智谱 API 或本地 Ollama"""

    import time
    start_time = time.time()

    # 尝试读取 Streamlit Secrets 中的 API Key
    api_key = os.getenv("ZHIPU_API_KEY")

    try:
        import streamlit as st
        if not api_key:
            api_key = st.secrets.get("ZHIPU_API_KEY")
    except Exception:
        pass

    # 有 API Key 时使用智谱云端模型
    if api_key:

        url = "https://open.bigmodel.cn/api/paas/v4/chat/completions"

        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }

        data = {
            "model": "glm-4.7-flash",
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "stream": False
        }

        response = requests.post(
            url,
            headers=headers,
            json=data,
            timeout=180
        )

    if response.status_code != 200:
        try:
         error_detail = response.json()
        except ValueError:
            error_detail = response.text

        raise RuntimeError(
        f"智谱 API 返回错误，状态码：{response.status_code}，详情：{error_detail}"
    )
    
        return response.json()["choices"][0]["message"]["content"]


    # 没有 API Key 时使用本地 Ollama
    else:

        url = "http://localhost:11434/api/generate"

        data = {
            "model": "qwen3:8b",
            "prompt": prompt,
            "stream": False
        }

        response = requests.post(
            url,
            json=data,
            timeout=600
        )

        response.raise_for_status()

        result = response.json()

        print(f"Ollama 调用耗时：{time.time() - start_time:.2f}秒")

        return result["response"]


def summarize_text(text,progress_callback=None):
    """总结完整文档，支持长文本分块处理"""

    chunks = split_text(text)

    if not chunks:
        raise ValueError("PDF中没有提取到有效文字。")

    print(f"文档已切分为 {len(chunks)} 个文本块。")

    # 只有一个文本块时，直接总结
    if len(chunks) == 1:
        if progress_callback:
            progress_callback("正在总结文档...")
        prompt = f"""
你是一名专业的文档总结助手。

请根据下面的文档内容生成总结。

输出格式：

一、内容摘要

二、核心知识点

三、重点概念及解释

要求：
1. 忠实于原文，不要编造信息。
2. 保留重要信息。
3. 使用简洁、清晰的中文。

文档内容：

{chunks[0]}
"""

        return call_ai(prompt)

    # 多个文本块时，分别总结
    summaries = []

    for index, chunk in enumerate(chunks):
        if progress_callback:
            progress_callback(f"正在总结第 {index + 1}/{len(chunks)} 块...")
        
        print(f"正在总结第 {index + 1}/{len(chunks)} 块...")

        prompt = f"""
你是一名专业的文档总结助手。

下面是某份文档的第 {index + 1} 部分内容。

请提取这一部分的重要信息，包括：
1. 主要内容
2. 核心知识点
3. 重要概念及解释

要求：
1. 忠实于原文，不要编造。
2. 保留重要知识点和必要解释。
3. 删除重复表述。
4. 控制总结长度，尽量不超过原文长度的30%。
5. 使用简洁、清晰的中文。

文档内容：

{chunk}
"""

        summary = call_ai(prompt)

        summaries.append(summary)

    # 汇总所有分块的总结
    print("所有文本块已完成，正在生成最终总结...")

    combined_text = "\n\n".join(summaries)

    final_prompt = f"""
你是一名专业的文档总结助手。

下面是同一份文档不同部分的阶段性总结。

请整合这些内容，生成一份完整、连贯的文档总结。

输出格式：

一、内容摘要

二、核心知识点

三、重点概念及解释

要求：
1. 忠实于已有总结，不要编造信息。
2. 合并重复内容。
3. 保留重要知识点。
4. 不要遗漏重要概念。
5. 使用简洁、清晰的中文。

阶段性总结：

{combined_text}
"""

    return call_ai(final_prompt)


if __name__ == "__main__":

    test_text = """
    人工智能是计算机科学的重要分支。
    机器学习是人工智能的一个重要方向。
    深度学习通过多层神经网络学习数据特征。
    自然语言处理主要研究计算机与人类语言之间的交互。
    """

    test_text = test_text * 200

    result = summarize_text(test_text)

    print("\n========== 最终总结 ==========\n")

    print(result)