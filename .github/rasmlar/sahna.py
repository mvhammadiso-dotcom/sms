import time
from telefon import *

PKG = begin('uz.mros.messages', 'ilova.apk')
print('rol:', sh('cmd', 'role', 'add-role-holder', '--user', '0', 'android.app.role.SMS', 'uz.mros.messages'))
print('asosiy SMS:', sh('cmd', 'role', 'get-role-holders', '--user', '0', 'android.app.role.SMS'))
for who in ('com.android.shell', 'root'):
    sh('cmd', 'appops', 'set', who, 'WRITE_SMS', 'allow')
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
insert('content://sms/inbox', address='BANK', body='Tasdiqlash kodi 482913. Uni hech kimga aytmang.', date=now - 50 * 60000, read=1)
soni = sh('content', 'query', '--uri', 'content://sms', '--projection', '_id').count('_id=')
print('yozilgan xabarlar:', soni)
if soni < len(M):
    # tizim yozishga ruxsat bermasa, to'g'ridan-to'g'ri emulator bazasiga yoziladi
    q = lambda s: "'" + str(s).replace("'", "''") + "'"
    db = '/data/user_de/0/com.android.providers.telephony/databases/mmssms.db'
    sql = ['DELETE FROM sms;']
    for who, typ, body, ago in M + [(None, 1, 'Tasdiqlash kodi 482913. Uni hech kimga aytmang.', 50)]:
        addr = 'BANK' if who is None else people[who][1]
        d = now - ago * 60000
        sql += [f"INSERT INTO canonical_addresses(address) SELECT {q(addr)} WHERE NOT EXISTS(SELECT 1 FROM canonical_addresses WHERE address={q(addr)});",
                f"INSERT INTO threads(date,recipient_ids,message_count,snippet,read) SELECT {d},(SELECT _id FROM canonical_addresses WHERE address={q(addr)}),1,{q(body)},1 "
                f"WHERE NOT EXISTS(SELECT 1 FROM threads WHERE recipient_ids=(SELECT CAST(_id AS TEXT) FROM canonical_addresses WHERE address={q(addr)}));",
                f"INSERT INTO sms(thread_id,address,date,read,seen,type,body) SELECT (SELECT _id FROM threads WHERE recipient_ids=(SELECT CAST(_id AS TEXT) FROM canonical_addresses WHERE address={q(addr)})),"
                f"{q(addr)},{d},{0 if who == 0 and ago == 4 else 1},1,{typ},{q(body)};"]
    open('/tmp/sms.sql', 'w').write('\n'.join(sql))
    adb('push', '/tmp/sms.sql', '/data/local/tmp/sms.sql', check=True)
    print(adb('shell', f'sqlite3 {db} < /data/local/tmp/sms.sql'))
    print('bazadan:', sh('content', 'query', '--uri', 'content://sms', '--projection', '_id').count('_id='))
start(wait=8)
tap('Davom etish', tries=2, wait=4)
tap('Davom etish', tries=1, wait=3)
if tap('Asosiy qilish', tries=1, wait=4):
    tap('Xabarlar', tries=2, wait=2)
    tap('Set as default', 'OK', tries=2, wait=4)
shot('01-suhbatlar')
tap('Dilnoza', wait=4, must=True)
shot('02-suhbat')
back()
sh('am', 'force-stop', PKG)
start(wait=6)
tap('Tahrirlash', wait=2)
tap('Sozlamalar', wait=4)
shot('03-sozlamalar')
if scroll_to('Kamchilik yozish', n=20):
    shot('04-yangilanishlar')
    tap('Kamchilik yozish', wait=3)
    shot('05-kamchilik-yozish')
dark(True)
sh('am', 'force-stop', PKG)
start(wait=12)
shot('06-qora-rejim')
