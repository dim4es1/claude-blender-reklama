"""Перевірити готовий ролик: python check_video.py rolik_zvuk.mp4"""
import json, subprocess, sys
f = sys.argv[1]
r = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-show_entries',
    'stream=codec_type,width,height,nb_read_frames:format=duration', '-of', 'json', f],
    capture_output=True, text=True).stdout)
v = [s for s in r['streams'] if s['codec_type'] == 'video']; a = [s for s in r['streams'] if s['codec_type'] == 'audio']
print(f"тривалість {float(r['format']['duration']):.2f} с")
if v: print(f"відео {v[0]['width']}x{v[0]['height']}, кадрів {v[0].get('nb_read_frames')}")
print('звук є' if a else 'ЗВУКУ НЕМАЄ')
