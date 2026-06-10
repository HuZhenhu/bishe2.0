# coding:utf-8
__author__ = "ila"

import os
from django.urls import path
from main import schema_v
from dj2 import views
from main.health_report_api import health_report_patient
# from dj2.settings import dbName as schemaName

# url规则列表
urlpatterns = [
    path('health_report/patient', health_report_patient),
]
# main app的路径
mainDir = os.path.join(os.getcwd(), "main")

# 过滤文件的列表
excludeList = [
    "schema_v.py",
]

# 循环当前目录下的py文件

view_tuple = set()
for i in os.listdir(mainDir):
    if i not in excludeList and i[-5:] == "_v.py":
        viewName = i[:-3]  # 去掉.py后缀字符串
        view_tuple.add("from main import {}".format(viewName))

# 组合成import字符串
import_str = '\n'.join(view_tuple)
# print(import_str)
exec(import_str)

urlpatterns.extend(
    [
        path(r'config/default',eval("Config_v.config_default")),
        path(r'config/page',eval("Config_v.config_page")),
        path(r'config/autoSort',eval("Config_v.config_autoSort")),
        path(r'config/autoSort2',eval("Config_v.config_autoSort2")),
        path(r'config/save',eval("Config_v.config_save")),
        path(r'config/add',eval("Config_v.config_add")),
        path(r'config/default',eval("Config_v.config_default")),
        path(r'config/update',eval("Config_v.config_update")),
        path(r'config/delete',eval("Config_v.config_delete")),
        path(r'config/importExcel',eval("Config_v.config_importExcel")),
        path(r'config/sendemail',eval("Config_v.config_sendemail")),
        path(r'config/thumbsup/<id_>',eval("Config_v.config_thumbsup")),
        path(r'config/info/<id_>',eval("Config_v.config_info")),
        path(r'config/detail/<id_>',eval("Config_v.config_detail")),
        path(r'config/vote/<id_>',eval("Config_v.config_vote")),

        path(r'config/lists',eval("Config_v.config_lists")),
        path(r'config/query',eval("Config_v.config_query")),

        path(r'config/list',eval("Config_v.config_list")),

        path(r'menu/default',eval("Menu_v.menu_default")),
        path(r'menu/page',eval("Menu_v.menu_page")),
        path(r'menu/autoSort',eval("Menu_v.menu_autoSort")),
        path(r'menu/autoSort2',eval("Menu_v.menu_autoSort2")),
        path(r'menu/save',eval("Menu_v.menu_save")),
        path(r'menu/add',eval("Menu_v.menu_add")),
        path(r'menu/default',eval("Menu_v.menu_default")),
        path(r'menu/update',eval("Menu_v.menu_update")),
        path(r'menu/delete',eval("Menu_v.menu_delete")),
        path(r'menu/importExcel',eval("Menu_v.menu_importExcel")),
        path(r'menu/sendemail',eval("Menu_v.menu_sendemail")),
        path(r'menu/thumbsup/<id_>',eval("Menu_v.menu_thumbsup")),
        path(r'menu/info/<id_>',eval("Menu_v.menu_info")),
        path(r'menu/detail/<id_>',eval("Menu_v.menu_detail")),
        path(r'menu/vote/<id_>',eval("Menu_v.menu_vote")),

        path(r'menu/lists',eval("Menu_v.menu_lists")),
        path(r'menu/query',eval("Menu_v.menu_query")),

        path(r'menu/list',eval("Menu_v.menu_list")),

        path(r'users/register',eval("Users_v.users_register")),
        path(r'users/login',eval("Users_v.users_login")),
        path(r'users/resetPass',eval("Users_v.users_resetPass")),
        path(r'users/session',eval("Users_v.users_session")),
        path(r'users/default',eval("Users_v.users_default")),
        path(r'users/page',eval("Users_v.users_page")),
        path(r'users/autoSort',eval("Users_v.users_autoSort")),
        path(r'users/autoSort2',eval("Users_v.users_autoSort2")),
        path(r'users/save',eval("Users_v.users_save")),
        path(r'users/add',eval("Users_v.users_add")),
        path(r'users/default',eval("Users_v.users_default")),
        path(r'users/update',eval("Users_v.users_update")),
        path(r'users/delete',eval("Users_v.users_delete")),
        path(r'users/importExcel',eval("Users_v.users_importExcel")),
        path(r'users/sendemail',eval("Users_v.users_sendemail")),
        path(r'users/thumbsup/<id_>',eval("Users_v.users_thumbsup")),
        path(r'users/info/<id_>',eval("Users_v.users_info")),
        path(r'users/detail/<id_>',eval("Users_v.users_detail")),
        path(r'users/vote/<id_>',eval("Users_v.users_vote")),

        path(r'users/lists',eval("Users_v.users_lists")),
        path(r'users/query',eval("Users_v.users_query")),

        path(r'users/list',eval("Users_v.users_list")),

        path(r'news/default',eval("News_v.news_default")),
        path(r'news/page',eval("News_v.news_page")),
        path(r'news/autoSort',eval("News_v.news_autoSort")),
        path(r'news/autoSort2',eval("News_v.news_autoSort2")),
        path(r'news/save',eval("News_v.news_save")),
        path(r'news/add',eval("News_v.news_add")),
        path(r'news/default',eval("News_v.news_default")),
        path(r'news/update',eval("News_v.news_update")),
        path(r'news/delete',eval("News_v.news_delete")),
        path(r'news/importExcel',eval("News_v.news_importExcel")),
        path(r'news/sendemail',eval("News_v.news_sendemail")),
        path(r'news/thumbsup/<id_>',eval("News_v.news_thumbsup")),
        path(r'news/info/<id_>',eval("News_v.news_info")),
        path(r'news/detail/<id_>',eval("News_v.news_detail")),
        path(r'news/vote/<id_>',eval("News_v.news_vote")),

        path(r'news/lists',eval("News_v.news_lists")),
        path(r'news/query',eval("News_v.news_query")),

        path(r'news/list',eval("News_v.news_list")),

        path(r'forum/default',eval("Forum_v.forum_default")),
        path(r'forum/page',eval("Forum_v.forum_page")),
        path(r'forum/autoSort',eval("Forum_v.forum_autoSort")),
        path(r'forum/autoSort2',eval("Forum_v.forum_autoSort2")),
        path(r'forum/save',eval("Forum_v.forum_save")),
        path(r'forum/add',eval("Forum_v.forum_add")),
        path(r'forum/default',eval("Forum_v.forum_default")),
        path(r'forum/update',eval("Forum_v.forum_update")),
        path(r'forum/delete',eval("Forum_v.forum_delete")),
        path(r'forum/importExcel',eval("Forum_v.forum_importExcel")),
        path(r'forum/sendemail',eval("Forum_v.forum_sendemail")),
        path(r'forum/thumbsup/<id_>',eval("Forum_v.forum_thumbsup")),
        path(r'forum/info/<id_>',eval("Forum_v.forum_info")),
        path(r'forum/detail/<id_>',eval("Forum_v.forum_detail")),
        path(r'forum/vote/<id_>',eval("Forum_v.forum_vote")),

        path(r'forum/lists',eval("Forum_v.forum_lists")),
        path(r'forum/query',eval("Forum_v.forum_query")),

        path(r'forum/flist',eval("Forum_v.forum_flist")),
        path(r'forum/list/<id_>',eval("Forum_v.forum_list_id")),
        path(r'forum/list',eval("Forum_v.forum_list")),
        path(r'forumtype/default',eval("ForumType_v.forum_type_default")),
        path(r'forumtype/page',eval("ForumType_v.forum_type_page")),
        path(r'forumtype/autoSort',eval("ForumType_v.forum_type_autoSort")),
        path(r'forumtype/autoSort2',eval("ForumType_v.forum_type_autoSort2")),
        path(r'forumtype/save',eval("ForumType_v.forum_type_save")),
        path(r'forumtype/add',eval("ForumType_v.forum_type_add")),
        path(r'forumtype/default',eval("ForumType_v.forum_type_default")),
        path(r'forumtype/update',eval("ForumType_v.forum_type_update")),
        path(r'forumtype/delete',eval("ForumType_v.forum_type_delete")),
        path(r'forumtype/importExcel',eval("ForumType_v.forum_type_importExcel")),
        path(r'forumtype/sendemail',eval("ForumType_v.forum_type_sendemail")),
        path(r'forumtype/thumbsup/<id_>',eval("ForumType_v.forum_type_thumbsup")),
        path(r'forumtype/info/<id_>',eval("ForumType_v.forum_type_info")),
        path(r'forumtype/detail/<id_>',eval("ForumType_v.forum_type_detail")),
        path(r'forumtype/vote/<id_>',eval("ForumType_v.forum_type_vote")),

        path(r'forumtype/lists',eval("ForumType_v.forum_type_lists")),
        path(r'forumtype/query',eval("ForumType_v.forum_type_query")),

        path(r'forumtype/list',eval("ForumType_v.forum_type_list")),

        path(r'forumreport/default',eval("ForumReport_v.forum_report_default")),
        path(r'forumreport/page',eval("ForumReport_v.forum_report_page")),
        path(r'forumreport/autoSort',eval("ForumReport_v.forum_report_autoSort")),
        path(r'forumreport/autoSort2',eval("ForumReport_v.forum_report_autoSort2")),
        path(r'forumreport/save',eval("ForumReport_v.forum_report_save")),
        path(r'forumreport/add',eval("ForumReport_v.forum_report_add")),
        path(r'forumreport/default',eval("ForumReport_v.forum_report_default")),
        path(r'forumreport/update',eval("ForumReport_v.forum_report_update")),
        path(r'forumreport/delete',eval("ForumReport_v.forum_report_delete")),
        path(r'forumreport/importExcel',eval("ForumReport_v.forum_report_importExcel")),
        path(r'forumreport/sendemail',eval("ForumReport_v.forum_report_sendemail")),
        path(r'forumreport/thumbsup/<id_>',eval("ForumReport_v.forum_report_thumbsup")),
        path(r'forumreport/info/<id_>',eval("ForumReport_v.forum_report_info")),
        path(r'forumreport/detail/<id_>',eval("ForumReport_v.forum_report_detail")),
        path(r'forumreport/vote/<id_>',eval("ForumReport_v.forum_report_vote")),

        path(r'forumreport/lists',eval("ForumReport_v.forum_report_lists")),
        path(r'forumreport/query',eval("ForumReport_v.forum_report_query")),

        path(r'forumreport/list',eval("ForumReport_v.forum_report_list")),

        path(r'chat/default',eval("Chat_v.chat_default")),
        path(r'chat/page',eval("Chat_v.chat_page")),
        path(r'chat/autoSort',eval("Chat_v.chat_autoSort")),
        path(r'chat/autoSort2',eval("Chat_v.chat_autoSort2")),
        path(r'chat/save',eval("Chat_v.chat_save")),
        path(r'chat/add',eval("Chat_v.chat_add")),
        path(r'chat/default',eval("Chat_v.chat_default")),
        path(r'chat/update',eval("Chat_v.chat_update")),
        path(r'chat/delete',eval("Chat_v.chat_delete")),
        path(r'chat/importExcel',eval("Chat_v.chat_importExcel")),
        path(r'chat/sendemail',eval("Chat_v.chat_sendemail")),
        path(r'chat/thumbsup/<id_>',eval("Chat_v.chat_thumbsup")),
        path(r'chat/info/<id_>',eval("Chat_v.chat_info")),
        path(r'chat/detail/<id_>',eval("Chat_v.chat_detail")),
        path(r'chat/vote/<id_>',eval("Chat_v.chat_vote")),

        path(r'chat/lists',eval("Chat_v.chat_lists")),
        path(r'chat/query',eval("Chat_v.chat_query")),

        path(r'chat/list',eval("Chat_v.chat_list")),

        path(r'chathelper/default',eval("Chathelper_v.chathelper_default")),
        path(r'chathelper/page',eval("Chathelper_v.chathelper_page")),
        path(r'chathelper/autoSort',eval("Chathelper_v.chathelper_autoSort")),
        path(r'chathelper/autoSort2',eval("Chathelper_v.chathelper_autoSort2")),
        path(r'chathelper/save',eval("Chathelper_v.chathelper_save")),
        path(r'chathelper/add',eval("Chathelper_v.chathelper_add")),
        path(r'chathelper/default',eval("Chathelper_v.chathelper_default")),
        path(r'chathelper/update',eval("Chathelper_v.chathelper_update")),
        path(r'chathelper/delete',eval("Chathelper_v.chathelper_delete")),
        path(r'chathelper/importExcel',eval("Chathelper_v.chathelper_importExcel")),
        path(r'chathelper/sendemail',eval("Chathelper_v.chathelper_sendemail")),
        path(r'chathelper/thumbsup/<id_>',eval("Chathelper_v.chathelper_thumbsup")),
        path(r'chathelper/info/<id_>',eval("Chathelper_v.chathelper_info")),
        path(r'chathelper/detail/<id_>',eval("Chathelper_v.chathelper_detail")),
        path(r'chathelper/vote/<id_>',eval("Chathelper_v.chathelper_vote")),

        path(r'chathelper/lists',eval("Chathelper_v.chathelper_lists")),
        path(r'chathelper/query',eval("Chathelper_v.chathelper_query")),

        path(r'chathelper/list',eval("Chathelper_v.chathelper_list")),

        path(r'syslog/default',eval("Syslog_v.syslog_default")),
        path(r'syslog/page',eval("Syslog_v.syslog_page")),
        path(r'syslog/autoSort',eval("Syslog_v.syslog_autoSort")),
        path(r'syslog/autoSort2',eval("Syslog_v.syslog_autoSort2")),
        path(r'syslog/save',eval("Syslog_v.syslog_save")),
        path(r'syslog/add',eval("Syslog_v.syslog_add")),
        path(r'syslog/default',eval("Syslog_v.syslog_default")),
        path(r'syslog/update',eval("Syslog_v.syslog_update")),
        path(r'syslog/delete',eval("Syslog_v.syslog_delete")),
        path(r'syslog/importExcel',eval("Syslog_v.syslog_importExcel")),
        path(r'syslog/sendemail',eval("Syslog_v.syslog_sendemail")),
        path(r'syslog/thumbsup/<id_>',eval("Syslog_v.syslog_thumbsup")),
        path(r'syslog/info/<id_>',eval("Syslog_v.syslog_info")),
        path(r'syslog/detail/<id_>',eval("Syslog_v.syslog_detail")),
        path(r'syslog/vote/<id_>',eval("Syslog_v.syslog_vote")),

        path(r'syslog/lists',eval("Syslog_v.syslog_lists")),
        path(r'syslog/query',eval("Syslog_v.syslog_query")),

        path(r'syslog/list',eval("Syslog_v.syslog_list")),

        path(r'popupremind/default',eval("PopupRemind_v.popup_remind_default")),
        path(r'popupremind/page',eval("PopupRemind_v.popup_remind_page")),
        path(r'popupremind/autoSort',eval("PopupRemind_v.popup_remind_autoSort")),
        path(r'popupremind/autoSort2',eval("PopupRemind_v.popup_remind_autoSort2")),
        path(r'popupremind/save',eval("PopupRemind_v.popup_remind_save")),
        path(r'popupremind/add',eval("PopupRemind_v.popup_remind_add")),
        path(r'popupremind/default',eval("PopupRemind_v.popup_remind_default")),
        path(r'popupremind/update',eval("PopupRemind_v.popup_remind_update")),
        path(r'popupremind/delete',eval("PopupRemind_v.popup_remind_delete")),
        path(r'popupremind/importExcel',eval("PopupRemind_v.popup_remind_importExcel")),
        path(r'popupremind/sendemail',eval("PopupRemind_v.popup_remind_sendemail")),
        path(r'popupremind/thumbsup/<id_>',eval("PopupRemind_v.popup_remind_thumbsup")),
        path(r'popupremind/info/<id_>',eval("PopupRemind_v.popup_remind_info")),
        path(r'popupremind/detail/<id_>',eval("PopupRemind_v.popup_remind_detail")),
        path(r'popupremind/vote/<id_>',eval("PopupRemind_v.popup_remind_vote")),

        path(r'popupremind/lists',eval("PopupRemind_v.popup_remind_lists")),
        path(r'popupremind/query',eval("PopupRemind_v.popup_remind_query")),

        path(r'popupremind/list',eval("PopupRemind_v.popup_remind_list")),

        path(r'sensitiveword/default',eval("SensitiveWord_v.sensitive_word_default")),
        path(r'sensitiveword/page',eval("SensitiveWord_v.sensitive_word_page")),
        path(r'sensitiveword/autoSort',eval("SensitiveWord_v.sensitive_word_autoSort")),
        path(r'sensitiveword/autoSort2',eval("SensitiveWord_v.sensitive_word_autoSort2")),
        path(r'sensitiveword/save',eval("SensitiveWord_v.sensitive_word_save")),
        path(r'sensitiveword/add',eval("SensitiveWord_v.sensitive_word_add")),
        path(r'sensitiveword/default',eval("SensitiveWord_v.sensitive_word_default")),
        path(r'sensitiveword/update',eval("SensitiveWord_v.sensitive_word_update")),
        path(r'sensitiveword/delete',eval("SensitiveWord_v.sensitive_word_delete")),
        path(r'sensitiveword/importExcel',eval("SensitiveWord_v.sensitive_word_importExcel")),
        path(r'sensitiveword/sendemail',eval("SensitiveWord_v.sensitive_word_sendemail")),
        path(r'sensitiveword/thumbsup/<id_>',eval("SensitiveWord_v.sensitive_word_thumbsup")),
        path(r'sensitiveword/info/<id_>',eval("SensitiveWord_v.sensitive_word_info")),
        path(r'sensitiveword/detail/<id_>',eval("SensitiveWord_v.sensitive_word_detail")),
        path(r'sensitiveword/vote/<id_>',eval("SensitiveWord_v.sensitive_word_vote")),

        path(r'sensitiveword/lists',eval("SensitiveWord_v.sensitive_word_lists")),
        path(r'sensitiveword/query',eval("SensitiveWord_v.sensitive_word_query")),

        path(r'sensitiveword/list',eval("SensitiveWord_v.sensitive_word_list")),

        path(r'yonghu/register',eval("Yonghu_v.yonghu_register")),
        path(r'yonghu/login',eval("Yonghu_v.yonghu_login")),
        path(r'yonghu/resetPass',eval("Yonghu_v.yonghu_resetPass")),
        path(r'yonghu/session',eval("Yonghu_v.yonghu_session")),
        path(r'yonghu/default',eval("Yonghu_v.yonghu_default")),
        path(r'yonghu/page',eval("Yonghu_v.yonghu_page")),
        path(r'yonghu/autoSort',eval("Yonghu_v.yonghu_autoSort")),
        path(r'yonghu/autoSort2',eval("Yonghu_v.yonghu_autoSort2")),
        path(r'yonghu/save',eval("Yonghu_v.yonghu_save")),
        path(r'yonghu/add',eval("Yonghu_v.yonghu_add")),
        path(r'yonghu/default',eval("Yonghu_v.yonghu_default")),
        path(r'yonghu/update',eval("Yonghu_v.yonghu_update")),
        path(r'yonghu/delete',eval("Yonghu_v.yonghu_delete")),
        path(r'yonghu/importExcel',eval("Yonghu_v.yonghu_importExcel")),
        path(r'yonghu/sendemail',eval("Yonghu_v.yonghu_sendemail")),
        path(r'yonghu/thumbsup/<id_>',eval("Yonghu_v.yonghu_thumbsup")),
        path(r'yonghu/info/<id_>',eval("Yonghu_v.yonghu_info")),
        path(r'yonghu/detail/<id_>',eval("Yonghu_v.yonghu_detail")),
        path(r'yonghu/vote/<id_>',eval("Yonghu_v.yonghu_vote")),

        path(r'yonghu/lists',eval("Yonghu_v.yonghu_lists")),
        path(r'yonghu/query',eval("Yonghu_v.yonghu_query")),

        path(r'yonghu/list',eval("Yonghu_v.yonghu_list")),

        path(r'yisheng/register',eval("Yisheng_v.yisheng_register")),
        path(r'yisheng/login',eval("Yisheng_v.yisheng_login")),
        path(r'yisheng/resetPass',eval("Yisheng_v.yisheng_resetPass")),
        path(r'yisheng/session',eval("Yisheng_v.yisheng_session")),
        path(r'yisheng/default',eval("Yisheng_v.yisheng_default")),
        path(r'yisheng/page',eval("Yisheng_v.yisheng_page")),
        path(r'yisheng/autoSort',eval("Yisheng_v.yisheng_autoSort")),
        path(r'yisheng/autoSort2',eval("Yisheng_v.yisheng_autoSort2")),
        path(r'yisheng/save',eval("Yisheng_v.yisheng_save")),
        path(r'yisheng/add',eval("Yisheng_v.yisheng_add")),
        path(r'yisheng/default',eval("Yisheng_v.yisheng_default")),
        path(r'yisheng/update',eval("Yisheng_v.yisheng_update")),
        path(r'yisheng/delete',eval("Yisheng_v.yisheng_delete")),
        path(r'yisheng/importExcel',eval("Yisheng_v.yisheng_importExcel")),
        path(r'yisheng/sendemail',eval("Yisheng_v.yisheng_sendemail")),
        path(r'yisheng/thumbsup/<id_>',eval("Yisheng_v.yisheng_thumbsup")),
        path(r'yisheng/info/<id_>',eval("Yisheng_v.yisheng_info")),
        path(r'yisheng/detail/<id_>',eval("Yisheng_v.yisheng_detail")),
        path(r'yisheng/vote/<id_>',eval("Yisheng_v.yisheng_vote")),

        path(r'yisheng/lists',eval("Yisheng_v.yisheng_lists")),
        path(r'yisheng/query',eval("Yisheng_v.yisheng_query")),

        path(r'yisheng/list',eval("Yisheng_v.yisheng_list")),

        path(r'gerenjiankangxinxi/value/<xColumnName>/<yColumnName>/<timeStatType>',
             eval("Gerenjiankangxinxi_v.gerenjiankangxinxi_value")),
        path(r'gerenjiankangxinxi/value/<xColumnName>/<yColumnName>',
             eval("Gerenjiankangxinxi_v.gerenjiankangxinxi_o_value")),
        path(r'gerenjiankangxinxi/group/<columnName>', eval("Gerenjiankangxinxi_v.gerenjiankangxinxi_group")),
        path(r'gerenjiankangxinxi/valueMul/<xColumnName>/<timeStatType>',
             eval("Gerenjiankangxinxi_v.gerenjiankangxinxi_valueMul")),
        path(r'gerenjiankangxinxi/valueMul/<xColumnName>', eval("Gerenjiankangxinxi_v.gerenjiankangxinxi_o_valueMul")),
        path(r'gerenjiankangxinxi/default',eval("Gerenjiankangxinxi_v.gerenjiankangxinxi_default")),
        path(r'gerenjiankangxinxi/page',eval("Gerenjiankangxinxi_v.gerenjiankangxinxi_page")),
        path(r'gerenjiankangxinxi/autoSort',eval("Gerenjiankangxinxi_v.gerenjiankangxinxi_autoSort")),
        path(r'gerenjiankangxinxi/autoSort2',eval("Gerenjiankangxinxi_v.gerenjiankangxinxi_autoSort2")),
        path(r'gerenjiankangxinxi/save',eval("Gerenjiankangxinxi_v.gerenjiankangxinxi_save")),
        path(r'gerenjiankangxinxi/add',eval("Gerenjiankangxinxi_v.gerenjiankangxinxi_add")),
        path(r'gerenjiankangxinxi/default',eval("Gerenjiankangxinxi_v.gerenjiankangxinxi_default")),
        path(r'gerenjiankangxinxi/update',eval("Gerenjiankangxinxi_v.gerenjiankangxinxi_update")),
        path(r'gerenjiankangxinxi/delete',eval("Gerenjiankangxinxi_v.gerenjiankangxinxi_delete")),
        path(r'gerenjiankangxinxi/importExcel',eval("Gerenjiankangxinxi_v.gerenjiankangxinxi_importExcel")),
        path(r'gerenjiankangxinxi/sendemail',eval("Gerenjiankangxinxi_v.gerenjiankangxinxi_sendemail")),
        path(r'gerenjiankangxinxi/thumbsup/<id_>',eval("Gerenjiankangxinxi_v.gerenjiankangxinxi_thumbsup")),
        path(r'gerenjiankangxinxi/info/<id_>',eval("Gerenjiankangxinxi_v.gerenjiankangxinxi_info")),
        path(r'gerenjiankangxinxi/detail/<id_>',eval("Gerenjiankangxinxi_v.gerenjiankangxinxi_detail")),
        path(r'gerenjiankangxinxi/vote/<id_>',eval("Gerenjiankangxinxi_v.gerenjiankangxinxi_vote")),

        path(r'gerenjiankangxinxi/lists',eval("Gerenjiankangxinxi_v.gerenjiankangxinxi_lists")),
        path(r'gerenjiankangxinxi/query',eval("Gerenjiankangxinxi_v.gerenjiankangxinxi_query")),
        path(r'gerenjiankangxinxi/count',eval("Gerenjiankangxinxi_v.gerenjiankangxinxi_count")),

        path(r'gerenjiankangxinxi/list',eval("Gerenjiankangxinxi_v.gerenjiankangxinxi_list")),

        path(r'jiankangshuju/value/<xColumnName>/<yColumnName>/<timeStatType>',
             eval("Jiankangshuju_v.jiankangshuju_value")),
        path(r'jiankangshuju/value/<xColumnName>/<yColumnName>',
             eval("Jiankangshuju_v.jiankangshuju_o_value")),
        path(r'jiankangshuju/group/<columnName>', eval("Jiankangshuju_v.jiankangshuju_group")),
        path(r'jiankangshuju/valueMul/<xColumnName>/<timeStatType>',
             eval("Jiankangshuju_v.jiankangshuju_valueMul")),
        path(r'jiankangshuju/valueMul/<xColumnName>', eval("Jiankangshuju_v.jiankangshuju_o_valueMul")),
        path(r'jiankangshuju/default',eval("Jiankangshuju_v.jiankangshuju_default")),
        path(r'jiankangshuju/page',eval("Jiankangshuju_v.jiankangshuju_page")),
        path(r'jiankangshuju/autoSort',eval("Jiankangshuju_v.jiankangshuju_autoSort")),
        path(r'jiankangshuju/autoSort2',eval("Jiankangshuju_v.jiankangshuju_autoSort2")),
        path(r'jiankangshuju/save',eval("Jiankangshuju_v.jiankangshuju_save")),
        path(r'jiankangshuju/add',eval("Jiankangshuju_v.jiankangshuju_add")),
        path(r'jiankangshuju/default',eval("Jiankangshuju_v.jiankangshuju_default")),
        path(r'jiankangshuju/update',eval("Jiankangshuju_v.jiankangshuju_update")),
        path(r'jiankangshuju/delete',eval("Jiankangshuju_v.jiankangshuju_delete")),
        path(r'jiankangshuju/importExcel',eval("Jiankangshuju_v.jiankangshuju_importExcel")),
        path(r'jiankangshuju/importCSV',eval("Jiankangshuju_v.jiankangshuju_importCSV")),
        path(r'jiankangshuju/sendemail',eval("Jiankangshuju_v.jiankangshuju_sendemail")),
        path(r'jiankangshuju/thumbsup/<id_>',eval("Jiankangshuju_v.jiankangshuju_thumbsup")),
        path(r'jiankangshuju/info/<id_>',eval("Jiankangshuju_v.jiankangshuju_info")),
        path(r'jiankangshuju/detail/<id_>',eval("Jiankangshuju_v.jiankangshuju_detail")),
        path(r'jiankangshuju/vote/<id_>',eval("Jiankangshuju_v.jiankangshuju_vote")),

        path(r'jiankangshuju/lists',eval("Jiankangshuju_v.jiankangshuju_lists")),
        path(r'jiankangshuju/query',eval("Jiankangshuju_v.jiankangshuju_query")),
        path(r'jiankangshuju/count',eval("Jiankangshuju_v.jiankangshuju_count")),

        path(r'jiankangshuju/list',eval("Jiankangshuju_v.jiankangshuju_list")),
                path(r'jiankangshuju/search_patients',eval("Jiankangshuju_v.jiankangshuju_search_patients")),

        path(r'jiankangbaogao/default',eval("Jiankangbaogao_v.jiankangbaogao_default")),

        path(r'jiankangbaogao/default',eval("Jiankangbaogao_v.jiankangbaogao_default")),
        path(r'jiankangbaogao/page',eval("Jiankangbaogao_v.jiankangbaogao_page")),
        path(r'jiankangbaogao/autoSort',eval("Jiankangbaogao_v.jiankangbaogao_autoSort")),
        path(r'jiankangbaogao/autoSort2',eval("Jiankangbaogao_v.jiankangbaogao_autoSort2")),
        path(r'jiankangbaogao/save',eval("Jiankangbaogao_v.jiankangbaogao_save")),
        path(r'jiankangbaogao/add',eval("Jiankangbaogao_v.jiankangbaogao_add")),
        path(r'jiankangbaogao/default',eval("Jiankangbaogao_v.jiankangbaogao_default")),
        path(r'jiankangbaogao/update',eval("Jiankangbaogao_v.jiankangbaogao_update")),
        path(r'jiankangbaogao/delete',eval("Jiankangbaogao_v.jiankangbaogao_delete")),
        path(r'jiankangbaogao/importExcel',eval("Jiankangbaogao_v.jiankangbaogao_importExcel")),
        path(r'jiankangbaogao/sendemail',eval("Jiankangbaogao_v.jiankangbaogao_sendemail")),
        path(r'jiankangbaogao/thumbsup/<id_>',eval("Jiankangbaogao_v.jiankangbaogao_thumbsup")),
        path(r'jiankangbaogao/info/<id_>',eval("Jiankangbaogao_v.jiankangbaogao_info")),
        path(r'jiankangbaogao/detail/<id_>',eval("Jiankangbaogao_v.jiankangbaogao_detail")),
        path(r'jiankangbaogao/vote/<id_>',eval("Jiankangbaogao_v.jiankangbaogao_vote")),

        path(r'jiankangbaogao/lists',eval("Jiankangbaogao_v.jiankangbaogao_lists")),
        path(r'jiankangbaogao/query',eval("Jiankangbaogao_v.jiankangbaogao_query")),

        path(r'jiankangbaogao/list',eval("Jiankangbaogao_v.jiankangbaogao_list")),

        path(r'suifangjihua/default',eval("Suifangjihua_v.suifangjihua_default")),
        path(r'suifangjihua/page',eval("Suifangjihua_v.suifangjihua_page")),
        path(r'suifangjihua/autoSort',eval("Suifangjihua_v.suifangjihua_autoSort")),
        path(r'suifangjihua/autoSort2',eval("Suifangjihua_v.suifangjihua_autoSort2")),
        path(r'suifangjihua/save',eval("Suifangjihua_v.suifangjihua_save")),
        path(r'suifangjihua/add',eval("Suifangjihua_v.suifangjihua_add")),
        path(r'suifangjihua/default',eval("Suifangjihua_v.suifangjihua_default")),
        path(r'suifangjihua/update',eval("Suifangjihua_v.suifangjihua_update")),
        path(r'suifangjihua/delete',eval("Suifangjihua_v.suifangjihua_delete")),
        path(r'suifangjihua/importExcel',eval("Suifangjihua_v.suifangjihua_importExcel")),
        path(r'suifangjihua/sendemail',eval("Suifangjihua_v.suifangjihua_sendemail")),
        path(r'suifangjihua/thumbsup/<id_>',eval("Suifangjihua_v.suifangjihua_thumbsup")),
        path(r'suifangjihua/info/<id_>',eval("Suifangjihua_v.suifangjihua_info")),
        path(r'suifangjihua/detail/<id_>',eval("Suifangjihua_v.suifangjihua_detail")),
        path(r'suifangjihua/vote/<id_>',eval("Suifangjihua_v.suifangjihua_vote")),

        path(r'suifangjihua/lists',eval("Suifangjihua_v.suifangjihua_lists")),
        path(r'suifangjihua/query',eval("Suifangjihua_v.suifangjihua_query")),

        path(r'suifangjihua/list',eval("Suifangjihua_v.suifangjihua_list")),

        path(r'tijianbaogaoshangchuan/default',eval("Tijianbaogaoshangchuan_v.tijianbaogaoshangchuan_default")),
        path(r'tijianbaogaoshangchuan/page',eval("Tijianbaogaoshangchuan_v.tijianbaogaoshangchuan_page")),
        path(r'tijianbaogaoshangchuan/autoSort',eval("Tijianbaogaoshangchuan_v.tijianbaogaoshangchuan_autoSort")),
        path(r'tijianbaogaoshangchuan/autoSort2',eval("Tijianbaogaoshangchuan_v.tijianbaogaoshangchuan_autoSort2")),
        path(r'tijianbaogaoshangchuan/save',eval("Tijianbaogaoshangchuan_v.tijianbaogaoshangchuan_save")),
        path(r'tijianbaogaoshangchuan/add',eval("Tijianbaogaoshangchuan_v.tijianbaogaoshangchuan_add")),
        path(r'tijianbaogaoshangchuan/default',eval("Tijianbaogaoshangchuan_v.tijianbaogaoshangchuan_default")),
        path(r'tijianbaogaoshangchuan/update',eval("Tijianbaogaoshangchuan_v.tijianbaogaoshangchuan_update")),
        path(r'tijianbaogaoshangchuan/delete',eval("Tijianbaogaoshangchuan_v.tijianbaogaoshangchuan_delete")),
        path(r'tijianbaogaoshangchuan/importExcel',eval("Tijianbaogaoshangchuan_v.tijianbaogaoshangchuan_importExcel")),
        path(r'tijianbaogaoshangchuan/sendemail',eval("Tijianbaogaoshangchuan_v.tijianbaogaoshangchuan_sendemail")),
        path(r'tijianbaogaoshangchuan/thumbsup/<id_>',eval("Tijianbaogaoshangchuan_v.tijianbaogaoshangchuan_thumbsup")),
        path(r'tijianbaogaoshangchuan/info/<id_>',eval("Tijianbaogaoshangchuan_v.tijianbaogaoshangchuan_info")),
        path(r'tijianbaogaoshangchuan/detail/<id_>',eval("Tijianbaogaoshangchuan_v.tijianbaogaoshangchuan_detail")),
        path(r'tijianbaogaoshangchuan/vote/<id_>',eval("Tijianbaogaoshangchuan_v.tijianbaogaoshangchuan_vote")),

        path(r'tijianbaogaoshangchuan/lists',eval("Tijianbaogaoshangchuan_v.tijianbaogaoshangchuan_lists")),
        path(r'tijianbaogaoshangchuan/query',eval("Tijianbaogaoshangchuan_v.tijianbaogaoshangchuan_query")),

        path(r'tijianbaogaoshangchuan/list',eval("Tijianbaogaoshangchuan_v.tijianbaogaoshangchuan_list")),

])

# 智能报告生成接口
urlpatterns.extend(
    [
        path(r'smartreport/generate', eval("SmartReport_v.smart_report_generate")),
        path(r'smartreport/analyze', eval("SmartReport_v.smart_report_analyze")),
        path(r'smartreport/download', eval("SmartReport_v.smart_report_download")),
        path(r'smartreport/templates', eval("SmartReport_v.smart_report_templates")),
        path(r'smartreport/batch', eval("SmartReport_v.smart_report_batch_generate")),
        path(r'smartreport/batch_generate', eval("SmartReport_v.smart_report_batch_generate")),
        path(r'smartreport/statistics', eval("SmartReport_v.smart_report_statistics")),
        path(r'smartreport/generate_comparison', eval("SmartReport_v.smart_report_generate_comparison")),
    ]
)

# 健康可视化接口
urlpatterns.extend(
    [
        path(r'health_visualization/patient_metrics', eval("HealthVisualization_v.health_visualization_patient_metrics")),
        path(r'health_visualization/patient_trends', eval("HealthVisualization_v.health_visualization_patient_trends")),
        path(r'health_visualization/comparison', eval("HealthVisualization_v.health_visualization_comparison")),
    ]
)

# 系统提醒增强接口
urlpatterns.extend(
    [
        path(r'system_remind/generate_health_anomaly', eval("SystemRemind_v.system_remind_generate_health_anomaly")),
        path(r'system_remind/generate_report_task', eval("SystemRemind_v.system_remind_generate_report_task")),
        path(r'system_remind/generate_analysis_task', eval("SystemRemind_v.system_remind_generate_analysis_task")),
        path(r'system_remind/generate_daily_summary', eval("SystemRemind_v.system_remind_generate_daily_summary")),
        path(r'system_remind/mark_all_read', eval("SystemRemind_v.system_remind_mark_all_read")),
        path(r'system_remind/stats', eval("SystemRemind_v.system_remind_stats")),
    ]
)

# 健康分析接口
urlpatterns.extend(
    [
        path(r'health_analytics/anomalies', eval("HealthAnalytics_v.health_analytics_anomalies")),
        path(r'health_analytics/smart_analysis', eval("HealthAnalytics_v.health_analytics_smart_analysis")),
    ]
)

# 统一分析API接口
urlpatterns.extend(
    [
        # 服务状态
        path(r'api/analytics/v1/status', eval("analytics_api_v.analytics_status")),

        # 兼容性API（保持向后兼容）
        path(r'api/analytics/v1/anomalies', eval("analytics_api_v.analytics_anomalies")),
        path(r'api/analytics/v1/smart-analysis', eval("analytics_api_v.analytics_smart_analysis")),

        # 新增分析API
        path(r'api/analytics/v1/trends', eval("analytics_api_v.analytics_trends")),
        path(r'api/analytics/v1/risks', eval("analytics_api_v.analytics_risks")),
        path(r'api/analytics/v1/clusters', eval("analytics_api_v.analytics_clusters")),
        path(r'api/analytics/v1/statistics', eval("analytics_api_v.analytics_statistics")),
        path(r'api/analytics/v1/reports', eval("analytics_api_v.analytics_reports")),
        path(r'api/analytics/v1/cache', eval("analytics_api_v.analytics_cache")),
    ]
)

# AI助手接口
urlpatterns.extend(
    [
        path(r'aiassistant/generate', eval("AIAssistant_v.ai_assistant_generate_recommendations")),
        path(r'aiassistant/save', eval("AIAssistant_v.ai_assistant_save_modifications")),
        path(r'aiassistant/quick', eval("AIAssistant_v.ai_assistant_quick_analyze")),
        path(r'aiassistant/history', eval("AIAssistant_v.ai_assistant_get_history")),
        path(r'aiassistant/test', eval("AIAssistant_v.ai_assistant_test")),
    ]
)

# 医生工作台接口
urlpatterns.extend(
    [
        path(r'doctor_dashboard/summary', eval("DoctorDashboard_v.doctor_dashboard_summary")),
        path(r'doctor_dashboard/alerts', eval("DoctorDashboard_v.doctor_dashboard_alerts")),
        path(r'doctor_dashboard/focus_patients', eval("DoctorDashboard_v.doctor_dashboard_focus_patients")),
        path(r'doctor_dashboard/risk_trends', eval("DoctorDashboard_v.doctor_dashboard_risk_trends")),
        path(r'doctor_dashboard/risk_distribution', eval("DoctorDashboard_v.doctor_dashboard_risk_distribution")),
        path(r'doctor_dashboard/top_indicators', eval("DoctorDashboard_v.doctor_dashboard_top_indicators")),
        # 性能优化版本接口
        path(r'doctor_dashboard/summary_fast', eval("DoctorDashboard_v.doctor_dashboard_summary_fast")),
        path(r'doctor_dashboard/alerts_fast', eval("DoctorDashboard_v.doctor_dashboard_alerts_fast")),
        path(r'doctor_dashboard/focus_patients_fast', eval("DoctorDashboard_v.doctor_dashboard_focus_patients_fast")),
    ]
)

# 患者详情分析接口
urlpatterns.extend(
    [
        path(r'patient_analysis/diagnosis', eval("PatientAnalysis_v.patient_analysis_diagnosis")),
        path(r'patient_analysis/bp_trend', eval("PatientAnalysis_v.patient_analysis_bp_trend")),
        path(r'patient_analysis/bs_trend', eval("PatientAnalysis_v.patient_analysis_bs_trend")),
        path(r'patient_analysis/weight_trend', eval("PatientAnalysis_v.patient_analysis_weight_trend")),
        path(r'patient_analysis/indicators', eval("PatientAnalysis_v.patient_analysis_indicators")),
        path(r'patient_analysis/ai_recommendations', eval("PatientAnalysis_v.patient_analysis_ai_recommendations")),
        path(r'patient_analysis/all', eval("PatientAnalysis_v.patient_analysis_all")),
        # 深度分析接口
        path(r'patient_analysis/bp_variability', eval("PatientAnalysis_v.patient_analysis_bp_variability")),
        path(r'patient_analysis/cv_radar', eval("PatientAnalysis_v.patient_analysis_cv_radar")),
        path(r'patient_analysis/complication_matrix', eval("PatientAnalysis_v.patient_analysis_complication_matrix")),
        path(r'patient_analysis/treatment_tracking', eval("PatientAnalysis_v.patient_analysis_treatment_tracking")),
        path(r'patient_analysis/correlation', eval("PatientAnalysis_v.patient_analysis_correlation")),
    ]
)

urlpatterns.extend(
    [
        path(r'baidu/askai', schema_v.schemaName_askai),
        path(r'encrypt/md5', schema_v.schemaName_encrypt),
        path(r'cal/<str:tableName>/<str:columnName>', schema_v.schemaName_cal),
        path(r'file/download', schema_v.schemaName_file_download),
        path(r'file/upload', schema_v.schemaName_file_upload),
        path(r'file/encrypt', schema_v.schemaName_file_encrypt),
        path(r'file/decrypt', schema_v.schemaName_file_decrypt),
        path(r'file/<fileName>', schema_v.schemaName_upload),
        path(r'file/<tableName>/<fileName>', schema_v.schemaName_upload_forecast),
        path(r'follow/<tableName>/<columnName>/<level>/<parent>', schema_v.schemaName_follow_level),
        path(r'follow/<tableName>/<columnName>', schema_v.schemaName_follow),
        path(r'location', schema_v.schemaName_location),
        path(r'matchFace', schema_v.schemaName_matchface),
        path(r'option/<tableName>/<columnName>', schema_v.schemaName_option),
        path(r'remind/<tableName>/<columnName>/<type>', schema_v.schemaName_remind_tablename_columnname_type),
        # 前台提醒接口（通用接口，不需要登陆）
        path(r'<tableName>/remind/<columnName>/<type>', schema_v.schemaName_tablename_remind_columnname_type),
        # 后台提醒接口 (每个表的单独接口，需登录)
        path(r'sh/<tableName>', schema_v.schemaName_sh),
        path(r'group/<tableName>/<columnName>', schema_v.schemaName_group_quyu),
        path(r'value/<tableName>/<xColumnName>/<yColumnName>', schema_v.schemaName_value_quyu),
        path(r'value/<tableName>/<xColumnName>/<yColumnName>/<timeStatType>', schema_v.schemaName_value_riqitj),
        path(r'spider/<tableName>', schema_v.schemaName_spider),
        path(r'mysqldump', schema_v.schemaName_mysqldump),
    ]
)

