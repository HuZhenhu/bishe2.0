#coding:utf-8
__author__ = "ila"
import base64, copy, logging, os, time, xlrd, json
from django.http import JsonResponse
from django.apps import apps
import datetime
from django.db.models.aggregates import Count,Sum
from django.db.models import Case, When, IntegerField, F
from django.forms import model_to_dict
from .models import chat
from urllib.parse import unquote
import configparser
from util.codes import *
from util.CustomJSONEncoder import CustomJsonEncoder
from util.auth import Auth
from util.common import Common
import util.message as mes
from django.db import connection
import random
from django.core.mail import send_mail
from django.conf import settings
from django.shortcuts import redirect
from django.db.models import Q
from util.baidubce_api import BaiDuBce
from .models import config



rename={
        "adminid":"adminid",
        "ask":"ask",
        "reply":"reply",
        "isreply":"isreply",
        "adminTableName":"admin_table_name",
        "userTableName":"user_table_name",
        "isRead":"is_read",
        "userName":"user_name",
        "userImage":"user_image",
        "type":"type",
        "userid":"userid",
    }


def chat_default(request):

    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code,"msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")
        req_dict.update({"isdefault":"是"})
        data=chat.getbyparams(chat, chat, req_dict)
        if len(data)>0:
            msg['data']  = data[0]
        else:
            msg['data']  = {}
        return JsonResponse(msg, encoder=CustomJsonEncoder, charset='utf-8')

def chat_page(request):
    '''
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code,  "data":{"currPage":1,"totalPage":1,"total":1,"pageSize":10,"list":[]}}
        req_dict = request.session.get("req_dict")

        global chat
        #当前登录用户信息
        tablename = request.session.get("tablename")

        q = Q()

        # 根据用户角色过滤对话
        if tablename == "huanzhe":
            # 患者：只看自己的对话
            user_id = request.session.get("params", {}).get("id")
            if user_id:
                q = Q(userid=user_id)
        elif tablename == "yisheng":
            # 医生：只看自己发起的对话（userTableName='yisheng'的记录）
            user_id = request.session.get("params", {}).get("id")
            if user_id:
                q = Q(userid=user_id, userTableName='yisheng')
        # users（管理员）不过滤，可查看所有对话

        msg['data']['list'], msg['data']['currPage'], msg['data']['totalPage'], msg['data']['total'], \
        msg['data']['pageSize']  =chat.page(chat, chat, req_dict, request, q)
        if "userid" in req_dict:
            userid =req_dict.get("userid")
            chat.objects.filter(userid=userid).exclude(Q(ask__isnull=True) | Q(ask__exact='')).update(isRead=1)
        return JsonResponse(msg, encoder=CustomJsonEncoder, charset='utf-8')

def chat_autoSort(request):
    '''
    ．智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
主要信息列表（如商品列表，新闻列表）中使用，显示最近点击的或最新添加的5条记录就行
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code,  "data":{"currPage":1,"totalPage":1,"total":1,"pageSize":10,"list":[]}}
        req_dict = request.session.get("req_dict")
        if "clickNumber"  in chat.getallcolumn(chat,chat):
            req_dict['sort']='clickNumber'
        elif "browseduration"  in chat.getallcolumn(chat,chat):
            req_dict['sort']='browseduration'
        elif "clicktime"  in chat.getallcolumn(chat,chat):
            req_dict['sort']='clicktime'
        else:
            req_dict['sort']='id'
        req_dict['order']='desc'
        msg['data']['list'], msg['data']['currPage'], msg['data']['totalPage'], msg['data']['total'], \
        msg['data']['pageSize']  = chat.page(chat,chat, req_dict)

        return JsonResponse(msg, encoder=CustomJsonEncoder, charset='utf-8')

#分类列表
def chat_lists(request):
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code,  "data":[]}
        msg['data'],_,_,_,_  = chat.page(chat, chat, {})
        return JsonResponse(msg, encoder=CustomJsonEncoder, charset='utf-8')

def chat_query(request):
    '''
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        try:
            query_result = chat.objects.filter(**request.session.get("req_dict")).values()
            msg['data'] = query_result[0]
        except Exception as e:

            msg['code'] = crud_error_code
            msg['msg'] = f"发生错误：{e}"
        return JsonResponse(msg, encoder=CustomJsonEncoder, charset='utf-8')

def chat_list(request):
    '''
    前台分页
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code,  "data":{"currPage":1,"totalPage":1,"total":1,"pageSize":10,"list":[]}}
        req_dict = request.session.get("req_dict")
        if req_dict.__contains__('vipread'):
            del req_dict['vipread']

        #获取全部列名
        columns=  chat.getallcolumn( chat, chat)
        #表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
        try:
            __foreEndList__=chat.__foreEndList__
        except:
            __foreEndList__=None

        #forrEndListAuth
        try:
            __foreEndListAuth__=chat.__foreEndListAuth__
        except:
            __foreEndListAuth__=None


        #authSeparate
        try:
            __authSeparate__=chat.__authSeparate__
        except:
            __authSeparate__=None

        if __foreEndListAuth__ =="是" and __authSeparate__=="是":
            tablename=request.session.get("tablename")
            if tablename!="users":
                try:
                    req_dict['userid']=request.session.get("params").get("id")
                except:
                    pass

        tablename = request.session.get("tablename")
        if tablename == "users" and req_dict.get("userid") != None:#判断是否存在userid列名
            del req_dict["userid"]
        else:
            __isAdmin__ = None

            allModels = apps.get_app_config('main').get_models()
            for m in allModels:
                if m.__tablename__==tablename:

                    try:
                        __isAdmin__ = m.__isAdmin__
                    except:
                        __isAdmin__ = None
                    break

            if __isAdmin__ == "是":
                if req_dict.get("userid"):
                    # del req_dict["userid"]
                    pass
            else:
                #非管理员权限的表,判断当前表字段名是否有userid
                if "userid" in columns:
                    try:
                        pass
                    except:
                            pass
        #当列属性authTable有值(某个用户表)[该列的列名必须和该用户表的登陆字段名一致]，则对应的表有个隐藏属性authTable为”是”，那么该用户查看该表信息时，只能查看自己的
        try:
            __authTables__=chat.__authTables__
        except:
            __authTables__=None

        if __authTables__!=None and  __authTables__!={} and __foreEndListAuth__=="是":
            for authColumn,authTable in __authTables__.items():
                if authTable==tablename:
                    try:
                        del req_dict['userid']
                    except:
                        pass
                    params = request.session.get("params")
                    req_dict[authColumn]=params.get(authColumn)
                    username=params.get(authColumn)
                    break
        
        if chat.__tablename__[:7]=="discuss":
            try:
                del req_dict['userid']
            except:
                pass


        q = Q()
        # 有传isRead且userid不是当前的
        if "isRead" not in req_dict and "userid" in req_dict:
            chat.objects.filter(userid=req_dict.get("userid")).exclude(Q(reply__isnull=True) | Q(reply__exact='')).update(isRead=1)
        msg['data']['list'], msg['data']['currPage'], msg['data']['totalPage'], msg['data']['total'], \
        msg['data']['pageSize']  = chat.page(chat, chat, req_dict, request, q)

        return JsonResponse(msg, encoder=CustomJsonEncoder, charset='utf-8')

def chat_save(request):
    '''
    后台新增
    '''
    request.funname = __name__+"."+chat_save.__name__
    request.operation = "新增AI客服"
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")
        if 'clicktime' in req_dict.keys():
            del req_dict['clicktime']
        tablename=request.session.get("tablename")
        __isAdmin__ = None
        allModels = apps.get_app_config('main').get_models()
        for m in allModels:
            if m.__tablename__==tablename:

                try:
                    __isAdmin__ = m.__isAdmin__
                except:
                    __isAdmin__ = None
                break

        if "isreply" in  chat.getallcolumn(chat, chat):
            req_dict["isreply"]=1
        if request.session.get("tablename")=="users" or __isAdmin__=='是':
            req_dict["adminid"]=request.session.get("params").get("id")
        if request.session.get("tablename")!="users" and __isAdmin__!='是':
            params = request.session.get("params")
            if params:
                req_dict["userid"]=params.get("id")
        #获取全部列名
        columns=  chat.getallcolumn( chat, chat)
        if tablename!='users' and req_dict.get("userid")!=None and 'userid' in columns  and __isAdmin__!='是':
            params=request.session.get("params")
            req_dict['userid']=params.get('id')

        if req_dict.get("ask")!=None:
            userid_=req_dict.get("userid")
            userid=copy.deepcopy(userid_)
            chat.objects.filter(userid=userid).update(isreply=0)
        if 'addtime' in req_dict.keys():
            del req_dict['addtime']

        req_dict['addtime'] = datetime.datetime.now()

        idOrErr= chat().createbyreq(chat, req_dict,"否")
        if idOrErr is Exception:
            msg['code'] = crud_error_code
            msg['msg'] = idOrErr
        else:
            msg['data'] = model_to_dict(idOrErr) if hasattr(idOrErr, '__dict__') else {}
            if req_dict.get("ask")==None:
                userid_=req_dict.get("userid")
                userid=copy.deepcopy(userid_)
                chat.objects.filter(userid=userid).update(isreply=0)
                print(" 后端更新当前用户的所有记录的isreply为0")

        return JsonResponse(msg, encoder=CustomJsonEncoder, charset='utf-8')

        error= chat.createbyreq(chat,chat, req_dict,"否")
        if error is Exception or (type(error) is str and "Exception" in error):
            msg['code'] = crud_error_code
            msg['msg'] = error
        else:
            if req_dict.get("ask")==None:
                userid_=req_dict.get("userid")
                userid=copy.deepcopy(userid_)
                chat.objects.filter(userid=userid).update(isreply=0)
                print(" 后端更新当前用户的所有记录的isreply为0")

        return JsonResponse(msg, encoder=CustomJsonEncoder, charset='utf-8')


def chat_add(request):
    '''
    前台新增
    '''
    request.funname = __name__+"."+chat_add.__name__
    request.operation = "新增AI客服"
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")

        #获取全部列名
        columns=  chat.getallcolumn( chat, chat)
        if "isreply" in  columns:
            req_dict["isreply"]=1
        if request.session.get("tablename")=="users" and request.session.get("params")!=None:
            req_dict["adminid"]=request.session.get("params").get("id")
        if request.session.get("tablename")!="users" and request.session.get("params")!=None:
            req_dict["userid"]=request.session.get("params").get("id")
        try:
            __authSeparate__=chat.__authSeparate__
        except:
            __authSeparate__=None

        if __authSeparate__=="是":
            tablename=request.session.get("tablename")
            if tablename!="users" and 'userid' in columns:
                try:
                    req_dict['userid']=request.session.get("params").get("id")
                except:
                    pass

        try:
            __foreEndListAuth__=chat.__foreEndListAuth__
        except:
            __foreEndListAuth__=None

        if __foreEndListAuth__ and __foreEndListAuth__!="否":
            tablename=request.session.get("tablename")
            if tablename!="users":
                req_dict['userid']=request.session.get("params").get("id")

        userid_=req_dict.get("userid")
        userid=copy.deepcopy(userid_)
        chat.objects.filter(userid=userid).update(isreply=0)

        req_dict['addtime'] = datetime.datetime.now()

        result = chat().createbyreq(chat, req_dict,"否")
        if result is Exception or (type(result) is str and "Exception" in result):
            msg['code'] = crud_error_code
            msg['msg'] = result
        else:
            msg['data'] = model_to_dict(result) if hasattr(result, '__dict__') else {}
        return JsonResponse(msg, encoder=CustomJsonEncoder, charset='utf-8')

def chat_thumbsup(request,id_):
    '''
     点赞：表属性thumbsUp[是/否]，刷表新增thumbsupnum赞和crazilynum踩字段，
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")
        id_=int(id_)
        type_=int(req_dict.get("type",0))
        rets=chat.getbyid(chat,chat,id_)

        update_dict={
        "id":id_,
        }
        if type_==1:#赞
            update_dict["thumbsupNumber"]=int(rets[0].get('thumbsupNumber'))+1
        elif type_==2:#踩
            update_dict["crazilyNumber"]=int(rets[0].get('crazilyNumber'))+1
        error = chat.updatebyparams(chat,chat, update_dict)
        if error!=None:
            msg['code'] = crud_error_code
            msg['msg'] = error
        return JsonResponse(msg, encoder=CustomJsonEncoder, charset='utf-8')


def chat_info(request,id_):
    '''
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        try:
            obj = chat.objects.get(pk=id_)
            data_dict = model_to_dict(obj)
            for field in chat._meta.fields:
                if 'DateTimeField' in field.get_internal_type():
                    val = getattr(obj, field.name, None)
                    if val:
                        data_dict[field.name] = str(val)[:19].replace('T', ' ')
            msg['data'] = data_dict
        except:
            pass
        return JsonResponse(msg, encoder=CustomJsonEncoder, charset='utf-8')

def chat_detail(request,id_):
    '''
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}

        data =chat.getbyid(chat,chat, int(id_))
        if len(data)>0:
            msg['data']=data[0]
            if msg['data'].__contains__("addtime") and isinstance(msg['data']['addtime'], datetime.datetime):
                msg['data']['addtime'] = msg['data']['addtime'].strftime("%Y-%m-%d %H:%M:%S")

            if msg['data'].__contains__("reversetime"):
                if isinstance(msg['data']['reversetime'], datetime.datetime):
                    msg['data']['reversetime'] = msg['data']['reversetime'].strftime("%Y-%m-%d %H:%M:%S")
                else:
                    if msg['data']['reversetime'] != None:
                        reversetime = datetime.datetime.strptime(msg['data']['reversetime'], '%Y-%m-%d %H:%M:%S')
                        msg['data']['reversetime'] = reversetime.strftime("%Y-%m-%d %H:%M:%S")

        #浏览点击次数
        try:
            __browseClick__= chat.__browseClick__
        except:
            __browseClick__=None

        if __browseClick__=="是"   and  "clickNumber"  in chat.getallcolumn(chat,chat):
            try:
                clickNumber=int(data[0].get("clickNumber",0))+1
            except:
                clickNumber=0+1
            click_dict={"id":int(id_),"clickNumber":clickNumber,"clicktime":datetime.datetime.now()}

            ret=chat.updatebyparams(chat,chat,click_dict)
            if ret!=None:
                msg['code'] = crud_error_code
                msg['msg'] = ret
        return JsonResponse(msg, encoder=CustomJsonEncoder, charset='utf-8')


def chat_update(request):
    '''
    '''
    request.funname = __name__+"."+chat_update.__name__
    request.operation = "更新AI客服"
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")

        if req_dict.get("mima") and "mima" not in chat.getallcolumn(chat,chat) :
            del req_dict["mima"]
        try:
            del req_dict["clickNumber"]
        except:
            pass


        error = chat.updatebyparams(chat, chat, req_dict)
        if error!=None:
            msg['code'] = crud_error_code
            msg['msg'] = error

        return JsonResponse(msg, encoder=CustomJsonEncoder, charset='utf-8')


def chat_delete(request):
    '''
    批量删除
    '''
    request.funname = __name__+"."+chat_delete.__name__
    request.operation = "删除AI客服"
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")

        error=chat.deletes(chat,
            chat,
             req_dict.get("ids")
        )
        if error!=None:
            msg['code'] = crud_error_code
            msg['msg'] = error
        return JsonResponse(msg, encoder=CustomJsonEncoder, charset='utf-8')


def chat_vote(request,id_):
    '''
    浏览点击次数（表属性[browseClick:是/否]，点击字段（clickNumber），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1）
统计商品或新闻的点击次数；提供新闻的投票功能
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code}


        data= chat.getbyid(chat, chat, int(id_))
        for i in data:
            votenum=i.get('votenum')
            if votenum!=None:
                params={"id":int(id_),"votenum":votenum+1}
                error=chat.updatebyparams(chat,chat,params)
                if error!=None:
                    msg['code'] = crud_error_code
                    msg['msg'] = error
        return JsonResponse(msg, encoder=CustomJsonEncoder, charset='utf-8')

def chat_importExcel(request):
    request.funname = __name__+"."+chat_importExcel.__name__
    request.operation = "导入AI客服"
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": "成功", "data": {}}

        excel_file = request.FILES.get("file", "")
        if excel_file.size > 100 * 1024 * 1024:  # 限制为 100MB
            msg['code'] = 400
            msg["msg"] = '文件大小不能超过100MB'
            return JsonResponse(msg, encoder=CustomJsonEncoder, charset='utf-8')
        file_type = excel_file.name.split('.')[1]
        
        if file_type in ['xlsx', 'xls']:
            data = xlrd.open_workbook(filename=None, file_contents=excel_file.read())
            table = data.sheets()[0]
            rows = table.nrows
            
            try:
                for row in range(1, rows):
                    row_values = table.row_values(row)
                    req_dict = {}
                    chat().createbyreq(chat, req_dict,"否")
                    
            except:
                pass
                
        else:
            msg.code = 500
            msg.msg = "文件类型错误"
                
        return JsonResponse(msg, encoder=CustomJsonEncoder, charset='utf-8')

def chat_sendemail(request):
    if request.method in ["POST", "GET"]:
        req_dict = request.session.get("req_dict")

        code = random.sample(['0', '1', '2', '3', '4', '5', '6', '7', '8', '9'], 4)
        to = []
        to.append(req_dict['email'])

        send_mail('用户注册', '您的注册验证码是【'+''.join(code)+'】，请不要把验证码泄漏给其他人，如非本人请勿操作。', 'yclw9@qq.com', to, fail_silently = False)

        cursor = connection.cursor()
        cursor.execute("insert into emailregistercode(email,role,code) values('"+req_dict['email']+"','用户','"+''.join(code)+"')")

        msg = {
            "msg": "发送成功",
            "code": 0
        }

        return JsonResponse(msg, encoder=CustomJsonEncoder, charset='utf-8')


# 推荐算法接口
def chat_autoSort2(request):
    
    if request.method in ["POST", "GET"]:
        req_dict = request.session.get("req_dict")
        cursor = connection.cursor()
        leixing = set()
        token = request.META.get('HTTP_TOKEN')
        decode_str = eval(base64.b64decode(token).decode("utf8"))
        user_id = decode_str['params']["id"]
        try:
            cursor.execute("select inteltype from storeup where userid = %d"%(user_id)+" and tablename = 'chat' order by addtime desc")
            rows = cursor.fetchall()
            for row in rows:
                for item in row:
                    if item != None:
                        leixing.add(item)
        except:
            leixing = set()
        
        L = []
        cursor.execute("select * from chat where $intelRecomColumn in ('%s"%("','").join(leixing)+"') union all select * from chat where $intelRecomColumn not in('%s"%("','").join(leixing)+"')")
        desc = cursor.description
        data_dict = [dict(zip([col[0] for col in desc], row)) for row in cursor.fetchall()] 
        for online_dict in data_dict:
            for key in online_dict:
                if 'datetime.datetime' in str(type(online_dict[key])):
                    online_dict[key] = online_dict[key].strftime(
                        "%Y-%m-%d %H:%M:%S")
                else:
                    pass
            L.append(online_dict)


        return JsonResponse({"code": 0, "msg": '',  "data":{"currPage":1,"totalPage":1,"total":1,"pageSize":5,"list": L[0:int(req_dict["limit"])]}}, charset='utf-8')

def option_chat(request):
    '''
    chat聊天模块的参数查询
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code,  "msg": mes.normal_code,'data': []}

        msg['data'] = chat.getbyColumn (
            chat,
            chat,
             "userid"
        )
        return JsonResponse(msg, encoder=CustomJsonEncoder, charset='utf-8')












