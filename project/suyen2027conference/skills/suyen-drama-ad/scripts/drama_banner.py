"""剧情广告（9:16）加上下 banner：剧情段满屏不放，老师出现那一刻（闪白）才放，一直到片尾。

用法：python3 drama_banner.py 输入.mp4 上banner.png 下banner 老师出现的秒|auto 输出.mp4
auto = 自己找 8–35 秒之间第一段全白（剧情 → 老师的闪白）；找不到就停下来，改用手动给秒数。
上 banner 2000×667（TopBanner 两行版），下 banner 2000×668。
老师段画面下移 150（大字和头顶避开上 banner）；上 banner 高 300、下 banner 高 361 贴边；声音直接复制。
"""
import subprocess
import sys

src, top, bottom, start, out = sys.argv[1:6]


def find_flash(path):
    raw = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', path, '-threads', '2', '-vf',
                          'trim=start_frame=240:end_frame=1050,scale=16:28,format=gray', '-fps_mode', 'passthrough',
                          '-f', 'rawvideo', '-'], capture_output=True, check=True).stdout
    n = 16 * 28
    lum = [sum(raw[i:i + n]) / n for i in range(0, len(raw) - n + 1, n)]
    for i, x in enumerate(lum):
        if x >= 250:
            j = i
            while j + 1 < len(lum) and lum[j + 1] > lum[j]:
                j += 1
            return (240 + j) / 30
    sys.exit('找不到闪白，请手动给老师出现的秒数')


s = find_flash(src) if start == 'auto' else float(start)
s = int(s * 1000) / 1000
print('老师出现', s)
dur = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=duration',
                      '-of', 'csv=p=0', src], capture_output=True, text=True, check=True).stdout.strip().split(',')[0].split()[0]
on = f"enable='gte(t,{s - 0.001})'"
p = f'pow(1-min((t-{s})/0.3,1),3)'  # 0.3 秒滑进来，先快后慢
c = 'out_color_matrix=bt709:out_range=tv'
graph = ';'.join([
    '[0:v]split[a][b0]',
    '[b0]pad=1080:2070:0:150:white,crop=1080:1920:0:0[m]',
    f'[a][m]overlay=0:0:{on}[v]',
    f'[1:v]crop=2000:556:0:0,scale=1080:300:{c},setsar=1,format=yuv420p[tp]',
    f'[2:v]scale=1080:361:{c},setsar=1,format=yuv420p[bt]',
    f"[v][tp]overlay=x=0:y='-300*{p}':{on}[x]",
    f"[x][bt]overlay=x=0:y='1559+361*{p}':{on},format=yuv420p[o]",
])
subprocess.run(['nice', '-n', '19', 'ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', src,
                '-loop', '1', '-framerate', '30', '-i', top, '-loop', '1', '-framerate', '30', '-i', bottom,
                '-filter_complex', graph, '-map', '[o]', '-map', '0:a', '-t', dur, '-r', '30',
                '-c:v', 'libx264', '-threads', '2', '-preset', 'medium', '-crf', '18', '-maxrate', '10M', '-bufsize', '20M',
                '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
                '-c:a', 'copy', '-movflags', '+faststart', out], check=True)
print('好了', out)
