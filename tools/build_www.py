"""Copy the web app into the Android assets folder as a full HTML document."""
import os
import shutil
import sys

src_dir = sys.argv[1] if len(sys.argv) > 1 else 'web'
out = 'app/src/main/assets/www'
os.makedirs(out, exist_ok=True)
page = open(os.path.join(src_dir, 'index.html'), encoding='utf8').read()
head = ('<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
        '<style>html{color-scheme:light}'
        ':root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}'
        'body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style></head><body>')
with open(os.path.join(out, 'index.html'), 'w', encoding='utf8') as f:
    f.write(head + page + '</body></html>')
for name in ('logo.webp', 'icon-192.png', 'icon-180.png'):
    shutil.copy(os.path.join(src_dir, name), os.path.join(out, name))
print('www ready')
