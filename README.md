 AI文档总结助手

一个基于 Python、Streamlit 和本地大语言模型构建的 PDF 文档智能总结工具。

用户上传 PDF 文档后，程序自动提取文本，调用本地 Qwen3 模型进行分块总结，并生成结构化的总结报告。

一、项目简介

本项目旨在帮助用户快速阅读和理解 PDF 文档，减少手动整理资料的时间。

项目采用本地 AI 模型进行推理，不需要购买第三方大模型 API。

二、主要功能

- PDF 文件上传
- PDF 文本自动提取
- 长文本自动分块
- 调用本地 Qwen3 模型生成总结
- 多个文本块分别总结并整合
- 总结进度实时显示
- 总结结果网页展示
- TXT 总结报告下载
- 基础文件异常处理
- 临时 PDF 文件自动清理

三、技术栈

技术| 用途
Python| 后端开发
Streamlit| 网页界面
Ollama| 本地大模型运行环境
Qwen3 8B| 文档总结
PyMuPDF| PDF 文本提取
Requests| HTTP 请求

四、项目结构

ai-document-summarizer/
│
├── app.py
├── main.py
├── ai_service.py
├── pdf_reader.py
│
├── requirements.txt
├── .gitignore
├── README.md
│
└── uploads/

五、运行环境

- Windows 10/11
- Python 3.10 或更高版本
- Ollama
- Qwen3 8B 模型

注意：本地运行大模型需要一定的硬件资源，实际运行速度取决于电脑配置。

六、安装与运行

1. 克隆项目

git clone 你的GitHub仓库地址

2. 进入项目目录

cd ai-document-summarizer

3. 安装Python依赖

pip install -r requirements.txt

4. 安装Ollama

前往 Ollama 官网下载安装：

https://ollama.com/

5. 下载Qwen3模型

在终端运行：

ollama run qwen3:8b

等待模型下载完成。

6. 启动网页

在项目目录中运行：

streamlit run app.py

浏览器访问：

http://localhost:8501

七、使用流程

1. 打开网页。
2. 上传需要总结的PDF文件。
3. 点击「开始智能总结」。
4. 等待AI完成文档分析。
5. 查看总结结果。
6. 下载TXT总结报告。

八、目前存在的限制

- 目前只支持PDF格式。
- 暂不支持扫描图片型PDF的OCR识别。
- 目前最多支持200页PDF。
- 总结速度受本地模型和硬件性能影响。
- 目前主要面向本地单机使用，尚未实现正式的云端部署和多用户管理。

九、后续优化方向

- 增加OCR文字识别。
- 支持Word等更多文档格式。
- 优化长文档总结速度。
- 增加更多总结模式。
- 优化网页交互和视觉体验。
- 探索在线部署和多用户使用。

十、项目说明

本项目是一个个人学习与实践项目，主要用于学习 Python、AI模型调用、PDF处理、Streamlit网页开发和软件项目管理。