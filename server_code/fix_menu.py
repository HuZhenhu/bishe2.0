# -*- coding: utf-8 -*-
"""
修复菜单配置脚本
"""
import os
import sys
import django

# 设置Django环境
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dj2.settings')
django.setup()

import json
from main.models import menu

def fix_menu_tableName():
    """修复菜单的tableName字段"""
    # 获取当前菜单
    menu_list = menu.objects.filter(id=1)
    if not menu_list.exists():
        print("菜单不存在")
        return

    current_menu = menu_list.first()
    try:
        menu_json = json.loads(current_menu.menujson)
    except:
        print("菜单JSON解析失败")
        return

    print("当前菜单结构:")
    print(json.dumps(menu_json, indent=2, ensure_ascii=False))

    # 检查是否需要修复
    if isinstance(menu_json, list) and len(menu_json) > 0:
        item = menu_json[0]
        if 'tableName' not in item or item.get('tableName') is None:
            # 根据roleName设置正确的tableName
            role_name = item.get('roleName', '')
            if '医生' in role_name:
                item['tableName'] = 'yisheng'
                item['pathName'] = 'yisheng'
            elif '用户' in role_name or '客户' in role_name:
                item['tableName'] = 'yonghu'
                item['pathName'] = 'yonghu'
            else:
                item['tableName'] = 'users'
                item['pathName'] = 'users'

            print("\n修复后的菜单结构:")
            print(json.dumps(menu_json, indent=2, ensure_ascii=False))

            # 更新数据库
            current_menu.menujson = json.dumps(menu_json, ensure_ascii=False)
            current_menu.save()
            print("\n菜单已更新!")
        else:
            print(f"菜单已有tableName: {item.get('tableName')}")
    else:
        print("菜单格式不正确")

if __name__ == '__main__':
    fix_menu_tableName()