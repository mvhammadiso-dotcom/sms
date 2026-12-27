import time
from telefon import *

begin('uz.mros.messages', 'ilova.apk')
sh('cmd', 'role', 'add-role-holder', 'android.app.role.SMS', PKG)
people = [('Dilnoza', '+998901110001'), ('Jasur', '+998901110002'), ('Ona', '+998901110003'), ('Bekzod', '+998901110004')]
for name, num in people:
    insert('content://com.android.contacts/raw_contacts', aggregation_mode=2)
    rid = int(re.findall(r'_id=(\d+)', sh('content', 'query', '--uri', 'content://com.android.contacts/raw_contacts', '--projection', '_id'))[-1])
    insert('content://com.android.contacts/data', raw_contact_id=rid, mimetype='vnd.android.cursor.item/name', data1=name)
    insert('content://com.android.contacts/data', raw_contact_id=rid, mimetype='vnd.android.cursor.item/phone_v2', data1=num, data2=2)
now = int(time.time() * 1000)
M = [(3, 1, 'Rasmlar uchun rahmat!', 300), (1, 1, 'Ertaga soat 10 da uchrashamizmi?', 190), (1, 2, 'Ha, kelishdik', 185),
     (2, 1, 'Uyga qachon kelasan?', 95), (2, 2, 'Bir soatda yetib boraman', 90), (2, 1, 'Yaxshi, ovqat tayyor bo‘ladi', 88),
     (0, 1, 'Salom! Dam olish kuni toqqa chiqamizmi?', 30), (0, 2, 'Zo‘r fikr! Qayerga?', 27), (0, 1, 'Chimyonga. Soat 8 da yo‘lga chiqamiz', 22),
     (0, 2, 'Men choy va non olib boraman', 15), (0, 1, 'Ajoyib, unda ertaga ko‘rishamiz', 4)]
for who, typ, body, ago in M:
    insert('content://sms', address=people[who][1], body=body, date=now - ago * 60000, type=typ, read=0 if who == 0 and ago == 4 else 1)
insert('content://sms/inbox', address='BANK', body='Tasdiqlash kodi: 482913. Uni hech kimga aytmang.', date=now - 50 * 60000, read=1)
start(wait=8)
tap('Davom etish', tries=2, wait=4)
tap('Davom etish', tries=1, wait=3)
shot('01-suhbatlar')
tap('Dilnoza', wait=4, must=True)
shot('02-suhbat')
back()
sh('am', 'force-stop', PKG)
start(wait=6)
tap('Tahrirlash', wait=2)
tap('Sozlamalar', wait=4)
shot('03-sozlamalar')
if scroll_to('Kamchilik yozish'):
    shot('04-yangilanishlar')
    tap('Kamchilik yozish', wait=3)
    shot('05-kamchilik-yozish')
dark(True)
sh('am', 'force-stop', PKG)
start(wait=6)
shot('06-qora-rejim')
