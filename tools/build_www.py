"""Build the deployable web app (used for both GitHub Pages and the Android assets).

Wraps web/index.html in a full HTML document, adds the Firebase SDK from web/vendor/,
and copies icons and the logo.
"""
import os
import shutil
import sys

src_dir = sys.argv[1] if len(sys.argv) > 1 else 'web'
out = sys.argv[2] if len(sys.argv) > 2 else 'app/src/main/assets/www'
os.makedirs(out, exist_ok=True)
page = open(os.path.join(src_dir, 'index.html'), encoding='utf8').read()
vendor = ['firebase-app-compat.js', 'firebase-auth-compat.js', 'firebase-firestore-compat.js']
scripts = ''.join(f'<script src="vendor/{v}"></script>' for v in vendor)
head = ('<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
        '<meta name="theme-color" content="#e23b7e">'
        '<link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="icon-180.png">'
        '<link rel="manifest" href="manifest.webmanifest">'
        '<meta name="apple-mobile-web-app-capable" content="yes">'
        '<style>html{color-scheme:light}'
        ':root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}'
        'body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>'
        + scripts + '</head><body>')
with open(os.path.join(out, 'index.html'), 'w', encoding='utf8') as f:
    f.write(head + page + '</body></html>')
for name in ('logo.webp', 'icon-192.png', 'icon-180.png', 'icon-512.png', 'manifest.webmanifest'):
    p = os.path.join(src_dir, name)
    if os.path.exists(p):
        shutil.copy(p, os.path.join(out, name))
vsrc = os.path.join(src_dir, 'vendor')
if os.path.isdir(vsrc):
    shutil.copytree(vsrc, os.path.join(out, 'vendor'), dirs_exist_ok=True)
print('www ready at', out)
