# -*- coding: utf-8 -*-
"""
修复医生frontMenu：添加随访计划（suifangjihua），让医生能在前端看到并新增随访计划
"""
import os, sys, json

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dj2.settings')
import django
django.setup()

from main.models import menu

menu_list = menu.objects.filter(id=1)
if not menu_list.exists():
    print("菜单不存在")
    sys.exit(1)

current_menu = menu_list.first()
menu_json = json.loads(current_menu.menujson)

# 找到医生角色，在frontMenu中添加随访计划
for role in menu_json:
    if role.get('roleName') == '医生':
        frontMenu = role.get('frontMenu', [])

        # 检查是否已存在
        already_has = False
        for fm in frontMenu:
            if fm.get('child'):
                for child in fm['child']:
                    if child.get('tableName') == 'suifangjihua':
                        already_has = True
                        print("医生frontMenu已存在suifangjihua，跳过")
                        break

        if not already_has:
            # 在frontMenu中添加随访计划
            frontMenu.insert(0, {
                "fontClass": "icon-common31",
                "menu": "健康管理",
                "unicode": "&#xee48;",
                "child": [{
                    "appFrontIcon": "cuIcon-discover",
                    "buttons": ["新增", "查看", "修改", "删除"],
                    "classname": "suifangjihua",
                    "menu": "随访计划",
                    "menuJump": "列表",
                    "tableName": "suifangjihua"
                }]
            })
            role['frontMenu'] = frontMenu
            print("已添加suifangjihua到医生frontMenu")

# 保存
current_menu.menujson = json.dumps(menu_json, ensure_ascii=False)
current_menu.save()
print("菜单更新成功！")

# 验证
verify = menu.objects.get(id=1)
verify_json = json.loads(verify.menujson)
for role in verify_json:
    if role.get('roleName') == '医生':
        print("\n医生frontMenu验证:")
        for fm in role.get('frontMenu', []):
            menu_name = fm.get('menu', '')
            children = [c.get('tableName','?') for c in fm.get('child', [])]
            print(f"  {menu_name}: {children}")
