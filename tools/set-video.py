#!/usr/bin/env python3
"""Swap the VSL (YouTube) on every page that embeds it.

Usage:  python3 tools/set-video.py NEW_YOUTUBE_ID
It replaces the video id inside every youtube.com/embed/ link on the pages below and leaves the rest of each
iframe alone (the landing and referral pages carry extra player settings for the sound-first autoplay).
Then run tools/make-live.py, paste each page from live/ and publish it.
"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = ['01-giveaway-ghl.html', '02-thankyou-ghl.html', '04-referral-ghl.html', 'lifetime/apply.html']
def main():
    if len(sys.argv) != 2 or not re.fullmatch(r'[A-Za-z0-9_-]{11}', sys.argv[1]):
        sys.exit('Give one YouTube video id (11 characters), e.g. python3 tools/set-video.py dQw4w9WgXcQ')
    vid = sys.argv[1]
    for name in PAGES:
        p = os.path.join(ROOT, 'funnel', name)
        s = open(p, encoding='utf-8').read()
        new, n = re.subn(r'(youtube(?:-nocookie)?\.com/embed/)[A-Za-z0-9_-]{11}', lambda m: m.group(1) + vid, s)
        if n < 1:
            sys.exit('%s: no YouTube embed found' % name)
        open(p, 'w', encoding='utf-8').write(new)
        print('%s: video set to %s (%d embed)' % (name, vid, n))
if __name__ == '__main__':
    main()
