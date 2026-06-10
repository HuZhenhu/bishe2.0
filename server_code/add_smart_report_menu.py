# -*- coding: utf-8 -*-
"""
添加智能报告到医生菜单 - 使用pymysql直接连接
"""
import pymysql
import json

conn = pymysql.connect(host='127.0.0.1', user='root', passwd='123456', db='cl378510265', port=3306, charset='utf8mb4')
cursor = conn.cursor()

# 获取当前菜单
cursor.execute('SELECT menujson FROM menu WHERE id = 1')
result = cursor.fetchone()

if not result:
    print("菜单不存在")
    cursor.close()
    conn.close()
    exit()

menu_json = json.loads(result[0])

# 遍历菜单找到医生的backMenu
for role_menu in menu_json:
    role_name = role_menu.get('roleName', '')
    if '医生' in role_name:
        print(f"找到医生菜单: {role_name}")
        back_menu = role_menu.get('backMenu', [])

        # 遍历backMenu找到"健康报告管理"
        for back_item in back_menu:
            if back_item.get('menu') == '健康报告管理':
                print(f"找到健康报告管理菜单")
                children = back_item.get('child', [])

                # 检查是否已经存在smartReport
                has_smart_report = any(
                    child.get('classname') == 'smartReport'
                    for child in children
                )

                if has_smart_report:
                    print("智能报告菜单已存在")
                else:
                    # 添加智能报告菜单项
                    smart_report_entry = {
                        "allButtons": ["查看", "生成", "分析"],
                        "appFrontIcon": "cuIcon-discover",
                        "buttons": ["查看", "生成", "分析"],
                        "classname": "smartReport",
                        "menu": "智能报告",
                        "menuJump": "列表",
                        "tableName": "jiankangbaogao"
                    }
                    children.append(smart_report_entry)
                    print(f"添加智能报告菜单项")

                back_item['child'] = children
                break

        role_menu['backMenu'] = back_menu
        break

# 更新数据库
updated_json = json.dumps(menu_json, ensure_ascii=False)
cursor.execute('UPDATE menu SET menujson = %s WHERE id = 1', (updated_json,))
conn.commit()
print("\n菜单已更新!")
print("请刷新页面或重新登录使更改生效")

cursor.close()
conn.close()