import os
import json
import tempfile
from dotenv import load_dotenv
from openai import OpenAI

# 项目根目录
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
env_path = os.path.join(PROJECT_ROOT, "key", "config.env")
load_dotenv(env_path)

DEEPSEEK_API_KEY = os.environ.get("DEEPSEEK_API_KEY")
if not DEEPSEEK_API_KEY:
    raise ValueError("❌ DEEPSEEK_API_KEY 未设置，请检查 key/config.env")

client = OpenAI(
    api_key=DEEPSEEK_API_KEY,
    base_url="https://api.deepseek.com"
)

def json_to_md(json_path: str, user_prompt: str = "", theme: str = "会议记录") -> str:
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    content = data.get("content", "")

    hard_requirements = (
        "请返回干净的 Markdown，支持标题、段落、列表、表格，"
        "删除逻辑不通或前后明显矛盾的内容，"
        "不要生成额外解释或废话。"
    )

    prompt_text = f"{user_prompt}\n会议主题: {theme}\n内容:\n{content}\n{hard_requirements}"

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": "You are a helpful assistant"},
            {"role": "user", "content": prompt_text},
        ],
        stream=False
    )

    md_content = response.choices[0].message.content
    if not md_content:
        raise ValueError("API 没有返回 Markdown 内容")

    tmp_md_file = tempfile.NamedTemporaryFile(delete=False, suffix=".md")
    with open(tmp_md_file.name, "w", encoding="utf-8") as f:
        f.write(md_content)

    return tmp_md_file.name
