# Chinese Essay Text-to-Speech Reader

A Python program to read aloud Chinese essays using Microsoft Edge's neural text-to-speech technology.

## Features

- 🎵 High-quality female Chinese voice (zh-CN-XiaoxiaoNeural)
- 📖 Read Chinese text from `.txt` files
- 🎚️ Adjustable speech rate (faster/slower)
- 🔊 Automatic audio playback
- 🆓 Completely free (no API key required)

## Requirements

- Python 3.11+
- edge-tts
- pygame

## Installation

```bash
pip install edge-tts pygame
```

## Usage

### Basic Usage

```bash
python chinese_reader.py sample_essay.txt
```

### Adjust Speech Rate

Faster (20% faster):
```bash
python chinese_reader.py sample_essay.txt +20%
```

Slower (20% slower):
```bash
python chinese_reader.py sample_essay.txt -20%
```

### Normal speed:
```bash
python chinese_reader.py sample_essay.txt +0%
```

## Input Format

- Create a `.txt` file with UTF-8 encoding
- Type or paste your Chinese essay
- Save the file
- Run the program with the file path

## Example

A sample essay file (`sample_essay.txt`) is included. Try it:

```bash
python chinese_reader.py sample_essay.txt
```

## Voice Options

The default voice is `zh-CN-XiaoxiaoNeural` (Mainland China, female). You can modify the script to use other voices:

- `zh-CN-XiaoyiNeural` - Female, Mainland China
- `zh-TW-HsiaoChenNeural` - Female, Taiwan
- `zh-HK-HiuMaanNeural` - Female, Hong Kong (Cantonese)

## How It Works

1. Reads Chinese text from your file
2. Converts text to speech using Microsoft Edge TTS
3. Generates an MP3 file
4. Plays the audio automatically
5. Cleans up temporary files

## Notes

- Requires internet connection
- Supports both Simplified and Traditional Chinese
- Audio quality is excellent (neural voices)
