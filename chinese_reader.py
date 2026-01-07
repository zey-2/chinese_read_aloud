"""
Chinese Essay Text-to-Speech Reader
Reads Chinese text from a file and plays it aloud using Microsoft Edge TTS
"""

import asyncio
import edge_tts
import pygame
import os
import sys


async def text_to_speech(text, output_file="output.mp3", voice="zh-CN-XiaoxiaoNeural", rate="+0%"):
    """
    Convert Chinese text to speech and save as MP3
    
    Args:
        text: Chinese text to convert
        output_file: Output MP3 filename
        voice: Voice to use (default: zh-CN-XiaoxiaoNeural - female)
        rate: Speech rate adjustment (e.g., "+20%" for faster, "-20%" for slower)
    """
    print(f"正在生成语音... (Generating speech...)")
    communicate = edge_tts.Communicate(text, voice, rate=rate)
    await communicate.save(output_file)
    print(f"语音已保存到: {output_file}")


def play_audio(audio_file):
    """
    Play the audio file using pygame
    
    Args:
        audio_file: Path to the audio file
    """
    print(f"正在播放... (Playing...)")
    pygame.mixer.init()
    pygame.mixer.music.load(audio_file)
    pygame.mixer.music.play()
    
    # Wait for playback to finish
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    
    pygame.mixer.quit()
    print("播放完成 (Playback finished)")


async def read_chinese_essay(text_file, voice="zh-CN-XiaoxiaoNeural", rate="+0%", keep_audio=False):
    """
    Read Chinese essay from file and play it aloud
    
    Args:
        text_file: Path to the text file containing Chinese text
        voice: Voice to use
        rate: Speech rate adjustment
        keep_audio: Whether to keep the generated audio file after playing
    """
    # Check if file exists
    if not os.path.exists(text_file):
        print(f"错误: 文件不存在 - {text_file}")
        print(f"Error: File not found - {text_file}")
        return
    
    # Read the text file
    try:
        with open(text_file, 'r', encoding='utf-8') as f:
            text = f.read().strip()
        
        if not text:
            print("错误: 文件为空 (Error: File is empty)")
            return
        
        print(f"已读取文本 ({len(text)} 个字符)")
        print(f"Text loaded ({len(text)} characters)")
        print("-" * 50)
        
    except Exception as e:
        print(f"读取文件时出错: {e}")
        print(f"Error reading file: {e}")
        return
    
    # Generate speech
    output_file = "chinese_speech.mp3"
    await text_to_speech(text, output_file, voice, rate)
    
    # Play audio
    play_audio(output_file)
    
    # Clean up audio file if not keeping it
    if not keep_audio:
        try:
            os.remove(output_file)
            print(f"已清理临时文件 (Cleaned up temporary file)")
        except:
            pass


def main():
    """Main function with command-line interface"""
    if len(sys.argv) < 2:
        print("使用方法 (Usage):")
        print("  python chinese_reader.py <文本文件路径> [语速]")
        print("  python chinese_reader.py <text_file_path> [rate]")
        print()
        print("示例 (Examples):")
        print("  python chinese_reader.py essay.txt")
        print("  python chinese_reader.py essay.txt +20%  # 快20%")
        print("  python chinese_reader.py essay.txt -20%  # 慢20%")
        print()
        print("可用的女声 (Available female voices):")
        print("  zh-CN-XiaoxiaoNeural  (默认, 大陆女声)")
        print("  zh-CN-XiaoyiNeural    (大陆女声)")
        print("  zh-TW-HsiaoChenNeural (台湾女声)")
        sys.exit(1)
    
    text_file = sys.argv[1]
    rate = sys.argv[2] if len(sys.argv) > 2 else "+0%"
    
    # Run the async function
    asyncio.run(read_chinese_essay(text_file, rate=rate))


if __name__ == "__main__":
    main()
