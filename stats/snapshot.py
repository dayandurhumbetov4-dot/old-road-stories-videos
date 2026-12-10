#!/usr/bin/env python3
"""Gündəlik kanal statistikası: abunəçi + son 50 videonun baxışı -> stats/*.csv"""
import csv, json, os, statistics, subprocess, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
today = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d')

def channel(handle):
    r = subprocess.run(['yt-dlp', '-J', '--flat-playlist', '--playlist-end', '50',
                        f'https://www.youtube.com/{handle}/videos'], capture_output=True, text=True, timeout=300)
    if r.returncode or not r.stdout.strip():
        raise RuntimeError((r.stderr.strip().splitlines() or ['xəta'])[-1])
    return json.loads(r.stdout)

def append(name, header, rows):
    path = os.path.join(HERE, name); new = not os.path.exists(path)
    with open(path, 'a', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        if new: w.writerow(header)
        w.writerows(rows)

handles = [l.strip() for l in open(os.path.join(HERE, 'channels.txt'), encoding='utf-8') if l.strip() and not l.startswith('#')]
ch_rows, vid_rows, failed = [], [], []
for h in handles:
    try:
        d = channel(h)
    except Exception as e:
        failed.append(f'{h}: {e}'); continue
    es = [e for e in d.get('entries', []) if e.get('view_count') is not None]
    views = [e['view_count'] for e in es]
    ch_rows.append([today, h, d.get('channel'), d.get('channel_follower_count'), len(es), sum(views),
                    int(statistics.median(views)) if views else 0])
    vid_rows += [[today, h, e['id'], e.get('title'), e['view_count'], e.get('duration')] for e in es]

append('channels.csv', ['date', 'handle', 'channel', 'subscribers', 'videos_tracked', 'views_last50', 'median_views'], ch_rows)
append('videos.csv', ['date', 'handle', 'video_id', 'title', 'views', 'duration_s'], vid_rows)
print(f'{today}: {len(ch_rows)} kanal yazıldı, {len(vid_rows)} video')
for f in failed: print('ALINMADI', f)
