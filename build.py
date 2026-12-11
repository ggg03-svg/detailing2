# Собирает один самодостаточный index.html из src.html + картинок анимации
import base64, os
A = 'assets/'
s = open('src.html').read()
mime = {'.jpg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp'}
for name, f in [('garage', 'garage.jpg'), ('clean', 'clean.jpg'), ('filmcar', 'filmcar.jpg'),
                ('final', 'final.jpg'), ('region2', 'region2.png')]:
    key = '__IMG_%s__' % name
    assert key in s, key
    data = base64.b64encode(open(A + f, 'rb').read()).decode()
    s = s.replace(key, 'data:%s;base64,%s' % (mime[f[f.rfind('.'):]], data), 1)
for name,f in [('logo','logo.png'),('range','range.jpg'),('defender','defender.jpg'),('gwagen','gwagen.jpg')]:
    key='__IMG_%s__'%name; assert key in s,key
    s=s.replace(key,'data:'+('image/png' if f.endswith('png') else 'image/jpeg')+';base64,'+base64.b64encode(open('photos/'+f,'rb').read()).decode())
assert '__IMG_' not in s
out = 'index.html'
open(out, 'w').write(s)
print(out, os.path.getsize(out))
