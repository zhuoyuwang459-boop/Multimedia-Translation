import json
import tempfile
from funasr import AutoModel

def audio_to_json(wav_path: str) -> str:
    """
    使用 FunASR 将音频识别为文本，保存为临时JSON文件
    """
    model = AutoModel(
        model="paraformer-zh",
        vad_model="fsmn-vad",
        punc_model="ct-punc",
        device="cpu"
    )
    res = model.generate(input=wav_path, batch_size_s=300)
    text = res[0]["text"]

    tmp_json_file = tempfile.NamedTemporaryFile(delete=False, suffix=".json")
    json_data = {"content": text}
    with open(tmp_json_file.name, "w", encoding="utf-8") as f:
        json.dump(json_data, f, ensure_ascii=False, indent=2)
    return tmp_json_file.name
