import streamlit as st
import os
import uuid

from pdf_reader import extract_text_from_pdf
from ai_service import summarize_text


# 页面配置
st.set_page_config(
    page_title="AI文档总结工具",
    page_icon="📄",
    layout="centered"
)

# 页面CSS样式
st.markdown("""
<style>

/* 页面主体 */
.main .block-container {
    max-width: 850px;
    padding-top: 3rem;
    padding-bottom: 3rem;
}

/* 主标题 */
h1 {
    text-align: center;
    font-size: 2.3rem;
    font-weight: 700;
}

/* 普通介绍文字 */
.intro-text {
    text-align: center;
    color: #777777;
    font-size: 16px;
    margin-bottom: 30px;
}

/* 上传区域 */
[data-testid="stFileUploader"] {
    border-radius: 12px;
}

/* 按钮 */
.stButton > button {
    width: 100%;
    border-radius: 8px;
    height: 45px;
    font-weight: 600;
}

/* 分隔线 */
hr {
    margin-top: 30px;
    margin-bottom: 30px;
}

</style>
""", unsafe_allow_html=True)

st.title("📄 AI文档总结助手")

st.markdown(
    '<p class="intro-text">'
    '上传PDF文档，让AI帮你提炼摘要、核心知识点和重要概念。'
    '</p>',
    unsafe_allow_html=True
)

st.markdown("""
<div style="
    background-color: rgba(128,128,128,0.08);
    padding: 18px;
    border-radius: 12px;
    margin-top: 20px;
">
    <h4>💡 使用方法</h4>
    <p>① 上传需要总结的PDF文件</p>
    <p>② 点击「开始智能总结」</p>
    <p>③ 等待AI完成文档分析</p>
    <p>④ 查看并下载总结报告</p>
</div>
""", unsafe_allow_html=True)

st.write("")

st.divider()


# 上传文件
uploaded_file = st.file_uploader(
    "请选择PDF文件",
    type=["pdf"],
    help="目前支持最多200页的文字型PDF，暂不支持扫描件。"
)


# 开始总结
if uploaded_file is not None:

    st.success("PDF文件上传成功！")

    # 获取文件信息
    file_size_mb = uploaded_file.size / (1024 * 1024)

    # 展示文件信息
    st.markdown("### 📋 文件信息")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("文件格式", "PDF")

    with col2:
        st.metric("文件大小", f"{file_size_mb:.2f} MB")

    with col3:
        st.metric("文件状态", "已上传")

    st.caption(f"文件名称：{uploaded_file.name}")

    st.divider()

    st.success(f"已上传：{uploaded_file.name}")

    if st.button("开始智能总结"):

        pdf_path = None

        try:

            # 保存临时PDF
            with st.spinner("正在读取PDF..."):

                os.makedirs("uploads", exist_ok=True)

                # 生成随机文件名
                unique_name = f"{uuid.uuid4().hex}.pdf"

                pdf_path = os.path.join(
                    "uploads",
                    unique_name
                )

                with open(pdf_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())

                # 提取PDF文字
                text = extract_text_from_pdf(pdf_path)

            st.success("PDF读取成功！")

            st.info(f"共提取 {len(text)} 个字符。")

            # 显示总结进度
            progress_placeholder = st.empty()

            def update_progress(message):
                progress_placeholder.info(message)

            # AI总结
            summary = summarize_text(
                text,
                progress_callback=update_progress
            )

            progress_placeholder.success("总结完成！")

            # 展示总结
            st.divider()

            st.header("📚 文档总结结果")

            st.markdown(summary)

            st.divider()

            st.success("文档总结已完成，可以下载保存。")

           
            # 下载总结
            st.download_button(
                label="📥 下载总结报告",
                data=summary,
                file_name="AI文档总结报告.txt",
                mime="text/plain",
                use_container_width=True
            )

        except Exception as e:

            st.error(f"处理失败：{e}")

        finally:

            # 自动删除临时PDF
            if pdf_path and os.path.exists(pdf_path):

                try:
                    os.remove(pdf_path)
                    print("临时PDF已清理。")

                except OSError as e:
                    print(f"临时文件清理失败：{e}")

st.divider()

with st.expander("📌 使用须知与功能限制"):

    st.markdown("""
    **目前支持：**
    - PDF格式文档
    - 最多200页
    - 可提取文字的PDF
    - 中文文档总结

    **目前暂不支持：**
    - 扫描图片型PDF的文字识别（OCR）
    - Word、Excel等其他文件格式
    - 在线云端处理

    **隐私说明：**
    - AI模型在本地电脑运行。
    - 上传的PDF会在处理结束后尝试自动删除。
    - 总结结果可以下载到本地保存。
    """)