import os
import tempfile
import shutil
from model.turn_module import convert_to_16k_wav
from model.asr_module import audio_to_json
from model.doc_module import json_to_md

def process_audio_pipeline(
        input_audio_path: str,
        theme: str = "会议记录",
        user_prompt: str = "",
        clean_temp: bool = True,
        output_md_name: str = "meeting.md"
) -> str:
    """
    完整流水线：音频 -> 16k WAV -> JSON -> Markdown

    参数：
    - input_audio_path: 用户上传音频路径
    - theme: 会议主题
    - user_prompt: 用户自定义提示或要求（可为空）
    - clean_temp: 是否删除临时文件夹（默认 True）
    - output_md_name: 最终Markdown文件名（保存到当前目录）

    返回：
    - 最终 Markdown 文件路径（当前目录下）
    """
    temp_dir = tempfile.mkdtemp(prefix="audio_pipeline_")
    print(f"🔹 临时文件夹: {temp_dir}")

    try:
        # Step 1: 转换音频
        print("🔹 Step 1: 转换音频为16kHz单声道WAV...")
        wav_path = convert_to_16k_wav(input_audio_path)
        temp_wav_path = os.path.join(temp_dir, os.path.basename(wav_path))
        os.rename(wav_path, temp_wav_path)

        # Step 2: ASR生成JSON
        print("🔹 Step 2: 语音识别生成JSON...")
        json_path = audio_to_json(temp_wav_path)
        temp_json_path = os.path.join(temp_dir, os.path.basename(json_path))
        os.rename(json_path, temp_json_path)

        # Step 3: JSON生成Markdown
        print("🔹 Step 3: 调用DeepSeek生成Markdown...")
        md_path = json_to_md(temp_json_path, user_prompt=user_prompt, theme=theme)
        temp_md_path = os.path.join(temp_dir, os.path.basename(md_path))
        os.rename(md_path, temp_md_path)

        # Step 4: 复制Markdown到当前目录
        final_md_path = os.path.join(os.getcwd(), output_md_name)
        shutil.copy(temp_md_path, final_md_path)
        print(f"✅ Markdown文件已保存到当前目录: {final_md_path}")

        # 如果需要删除临时文件夹
        if clean_temp:
            shutil.rmtree(temp_dir)
            print("🧹 临时文件夹已清理")

        # 返回最终Markdown路径
        return final_md_path

    except Exception as e:
        if os.path.exists(temp_dir):
            shutil.rmtree(temp_dir)
        raise e


# --------------------------
# 测试调用
# --------------------------
if __name__ == "__main__":
    audio_file = "test.m4a"
    theme = "产品项目周会"
    user_prompt = "请按照部门汇报顺序整理，并强调任务分工与工期安排。"
    final_md = process_audio_pipeline(
        audio_file,
        theme=theme,
        user_prompt=user_prompt,
        output_md_name="最终会议记录.md"
    )
    print("最终Markdown路径:", final_md)
