#!/usr/bin/env python3
"""Put the VSL embed into the video slot of the landing page (01) and the referral page (04).

Usage:  python3 tools/set-video.py YOUTUBE_VIDEO_ID
The slot is the <div class="video" id="video"> block. Everything inside it is replaced by one YouTube iframe
(16:9, plays inline on phones, no autoplay). Run it again with a new id to swap the video.
"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = ['01-giveaway-ghl.html', '04-referral-ghl.html']
def main():
    if len(sys.argv) != 2 or not re.fullmatch(r'[A-Za-z0-9_-]{11}', sys.argv[1]):
        sys.exit('Give one YouTube video id (11 characters), e.g. python3 tools/set-video.py dQw4w9WgXcQ')
    vid = sys.argv[1]
    frame = ('<iframe src="https://www.youtube.com/embed/%s?playsinline=1&amp;rel=0" title="Camron\'s video" '
             'allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; fullscreen" '
             'referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>') % vid
    block = ('<div class="video" id="video">\n'
             '      <!-- VSL embed (YouTube). To swap the video run: python3 tools/set-video.py NEW_ID. Keep it 16:9. Never autoplay with sound (iOS blocks it). -->\n'
             '      %s\n'
             '    </div>') % frame
    for name in PAGES:
        p = os.path.join(ROOT, 'funnel', name)
        s = open(p, encoding='utf-8').read()
        new, n = re.subn(r'<div class="video" id="video">.*?</div>', lambda m: block, s, count=1, flags=re.S)
        if n != 1:
            sys.exit('%s: video slot not found' % name)
        open(p, 'w', encoding='utf-8').write(new)
        print('%s: video set to %s' % (name, vid))
if __name__ == '__main__':
    main()
