# -*- coding: utf-8 -*-
import MySQLdb
import json

conn = MySQLdb.connect(host='127.0.0.1', user='root', passwd='123456', db='cl378510265', port=3306, charset='utf8mb4')
cursor = conn.cursor()
cursor.execute('SELECT menujson FROM menu LIMIT 1')
result = cursor.fetchone()
if result:
    menus = json.loads(result[0])
    for m in menus:
        if m.get('roleName') == '医生':
            for back_menu in m.get('backMenu', []):
                for child in back_menu.get('child', []):
                    if child.get('tableName') == 'board':
                        child['classname'] = 'doctorDashboard'
                        child['tableName'] = 'doctorDashboard'
                        print('Fixed board -> doctorDashboard for doctors')
    cursor.execute('UPDATE menu SET menujson = %s WHERE id = 1', (json.dumps(menus, ensure_ascii=False),))
    conn.commit()
    print('Menu updated')
cursor.close()
conn.close()