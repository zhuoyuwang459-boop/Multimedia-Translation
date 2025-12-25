import os
import tempfile
from pydub import AudioSegment

# 配置 FFmpeg 路径
AudioSegment.converter = os.path.join(os.getcwd(), "ffmpeg.exe")
AudioSegment.ffprobe = os.path.join(os.getcwd(), "ffprobe.exe")

SUPPORTED_FORMATS = ["mp3", "m4a", "flac", "ogg", "wav", "aac", "wma", "mp4"]

def convert_to_16k_wav(input_path: str) -> str:
    """
    将任意支持音频格式转换为16kHz单声道WAV，返回临时文件路径
    """
    ext = input_path.split(".")[-1].lower()
    if ext not in SUPPORTED_FORMATS:
        raise ValueError(f"不支持的音频格式: {input_path}")

    audio = AudioSegment.from_file(input_path)
    audio = audio.set_frame_rate(16000).set_channels(1).set_sample_width(2)

    tmp_wav_file = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
    audio.export(tmp_wav_file.name, format="wav")
    return tmp_wav_file.name
