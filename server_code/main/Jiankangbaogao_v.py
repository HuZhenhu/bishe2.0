#coding:utf-8
__author__ = "ila"
import base64, copy, logging, os, time, xlrd, json
from django.http import JsonResponse
from django.apps import apps
import datetime
from django.db.models.aggregates import Count,Sum
from django.db.models import Case, When, IntegerField, F
from django.forms import model_to_dict
from .models import jiankangbaogao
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
        "baogaobianhao":"baogaobianhao",
        "yonghuzhanghao":"yonghuzhanghao",
        "yonghuxingming":"yonghuxingming",
        "nianling":"nianling",
        "baogaofujian":"baogaofujian",
        "zhanghao":"zhanghao",
        "fengxiandengji":"fengxiandengji",
        "jiankangjianyi":"jiankangjianyi",
        "fabushijian":"fabushijian",
    }


def jiankangbaogao_default(request):

    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code,"msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")
        req_dict.update({"isdefault":"是"})
        data=jiankangbaogao.getbyparams(jiankangbaogao, jiankangbaogao, req_dict)
        if len(data)>0:
            msg['data']  = data[0]
        else:
            msg['data']  = {}
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def jiankangbaogao_page(request):
    '''
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code,  "data":{"currPage":1,"totalPage":1,"total":1,"pageSize":10,"list":[]}}
        req_dict = request.session.get("req_dict")

        global jiankangbaogao
        #当前登录用户信息
        tablename = request.session.get("tablename")

        from .models import yonghu
        if tablename == 'yonghu':
            req_dict['yonghuzhanghao'] = request.session.get("params").get(yonghu.__loginUserColumn__)
        from .models import yisheng
        if tablename == 'yisheng':
            req_dict['zhanghao'] = request.session.get("params").get(yisheng.__loginUserColumn__)
        q = Q()
        # 处理发布时间日期范围筛选
        if req_dict.get('fabushijian') and ',' in str(req_dict.get('fabushijian')):
            fabushijian_str = str(req_dict['fabushijian'])
            fabushijian_range = fabushijian_str.split(',')
            if len(fabushijian_range) == 2:
                start_date = fabushijian_range[0]
                end_date = fabushijian_range[1]
                q = Q(fabushijian__gte=start_date, fabushijian__lte=end_date + ' 23:59:59')
                if 'fabushijian' in req_dict:
                    del req_dict['fabushijian']

        msg['data']['list'], msg['data']['currPage'], msg['data']['totalPage'], msg['data']['total'], \
        msg['data']['pageSize']  =jiankangbaogao.page(jiankangbaogao, jiankangbaogao, req_dict, request, q)
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def jiankangbaogao_autoSort(request):
    '''
    ．智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
主要信息列表（如商品列表，新闻列表）中使用，显示最近点击的或最新添加的5条记录就行
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code,  "data":{"currPage":1,"totalPage":1,"total":1,"pageSize":10,"list":[]}}
        req_dict = request.session.get("req_dict")
        if "clickNumber"  in jiankangbaogao.getallcolumn(jiankangbaogao,jiankangbaogao):
            req_dict['sort']='clickNumber'
        elif "browseduration"  in jiankangbaogao.getallcolumn(jiankangbaogao,jiankangbaogao):
            req_dict['sort']='browseduration'
        elif "clicktime"  in jiankangbaogao.getallcolumn(jiankangbaogao,jiankangbaogao):
            req_dict['sort']='clicktime'
        else:
            req_dict['sort']='id'
        req_dict['order']='desc'
        msg['data']['list'], msg['data']['currPage'], msg['data']['totalPage'], msg['data']['total'], \
        msg['data']['pageSize']  = jiankangbaogao.page(jiankangbaogao,jiankangbaogao, req_dict)

        return JsonResponse(msg, encoder=CustomJsonEncoder)

#分类列表
def jiankangbaogao_lists(request):
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code,  "data":[]}
        msg['data'],_,_,_,_  = jiankangbaogao.page(jiankangbaogao, jiankangbaogao, {})
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def jiankangbaogao_query(request):
    '''
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        try:
            query_result = jiankangbaogao.objects.filter(**request.session.get("req_dict")).values()
            msg['data'] = query_result[0]
        except Exception as e:

            msg['code'] = crud_error_code
            msg['msg'] = f"发生错误：{e}"
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def jiankangbaogao_list(request):
    '''
    前台分页
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code,  "data":{"currPage":1,"totalPage":1,"total":1,"pageSize":10,"list":[]}}
        req_dict = request.session.get("req_dict")
        if req_dict.__contains__('vipread'):
            del req_dict['vipread']

        #获取全部列名
        columns=  jiankangbaogao.getallcolumn( jiankangbaogao, jiankangbaogao)
        #表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
        try:
            __foreEndList__=jiankangbaogao.__foreEndList__
        except:
            __foreEndList__=None

        #forrEndListAuth
        try:
            __foreEndListAuth__=jiankangbaogao.__foreEndListAuth__
        except:
            __foreEndListAuth__=None


        #authSeparate
        try:
            __authSeparate__=jiankangbaogao.__authSeparate__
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
            __authTables__=jiankangbaogao.__authTables__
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
        
        if jiankangbaogao.__tablename__[:7]=="discuss":
            try:
                del req_dict['userid']
            except:
                pass

        q = Q()
        # 处理发布时间日期范围筛选
        if req_dict.get('fabushijian') and ',' in str(req_dict.get('fabushijian')):
            fabushijian_str = str(req_dict['fabushijian'])
            fabushijian_range = fabushijian_str.split(',')
            if len(fabushijian_range) == 2:
                start_date = fabushijian_range[0]
                end_date = fabushijian_range[1]
                q = Q(fabushijian__gte=start_date, fabushijian__lte=end_date + ' 23:59:59')
                if 'fabushijian' in req_dict:
                    del req_dict['fabushijian']

        msg['data']['list'], msg['data']['currPage'], msg['data']['totalPage'], msg['data']['total'], \
        msg['data']['pageSize']  = jiankangbaogao.page(jiankangbaogao, jiankangbaogao, req_dict, request, q)

        return JsonResponse(msg, encoder=CustomJsonEncoder)

def jiankangbaogao_save(request):
    '''
    后台新增
    '''
    request.funname = __name__+"."+jiankangbaogao_save.__name__
    request.operation = "新增健康报告"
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

        #获取全部列名
        columns=  jiankangbaogao.getallcolumn( jiankangbaogao, jiankangbaogao)
        if tablename!='users' and req_dict.get("userid")!=None and 'userid' in columns  and __isAdmin__!='是':
            params=request.session.get("params")
            req_dict['userid']=params.get('id')

        if 'addtime' in req_dict.keys():
            del req_dict['addtime']

        idOrErr= jiankangbaogao.createbyreq(jiankangbaogao,jiankangbaogao, req_dict,"否")
        if idOrErr is Exception:
            msg['code'] = crud_error_code
            msg['msg'] = idOrErr
        else:
            msg['data'] = idOrErr

        return JsonResponse(msg, encoder=CustomJsonEncoder)

        error= jiankangbaogao.createbyreq(jiankangbaogao,jiankangbaogao, req_dict,"否")
        if error is Exception or (type(error) is str and "Exception" in error):
            msg['code'] = crud_error_code
            msg['msg'] = error

        return JsonResponse(msg, encoder=CustomJsonEncoder)


def jiankangbaogao_add(request):
    '''
    前台新增
    '''
    request.funname = __name__+"."+jiankangbaogao_add.__name__
    request.operation = "新增健康报告"
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")

        #获取全部列名
        columns=  jiankangbaogao.getallcolumn( jiankangbaogao, jiankangbaogao)
        try:
            __authSeparate__=jiankangbaogao.__authSeparate__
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
            __foreEndListAuth__=jiankangbaogao.__foreEndListAuth__
        except:
            __foreEndListAuth__=None

        if __foreEndListAuth__ and __foreEndListAuth__!="否":
            tablename=request.session.get("tablename")
            if tablename!="users":
                req_dict['userid']=request.session.get("params").get("id")

        error= jiankangbaogao.createbyreq(jiankangbaogao,jiankangbaogao, req_dict,"否")
        if error is Exception or (type(error) is str and "Exception" in error):
            msg['code'] = crud_error_code
            msg['msg'] = error
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def jiankangbaogao_thumbsup(request,id_):
    '''
     点赞：表属性thumbsUp[是/否]，刷表新增thumbsupnum赞和crazilynum踩字段，
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")
        id_=int(id_)
        type_=int(req_dict.get("type",0))
        rets=jiankangbaogao.getbyid(jiankangbaogao,jiankangbaogao,id_)

        update_dict={
        "id":id_,
        }
        if type_==1:#赞
            update_dict["thumbsupNumber"]=int(rets[0].get('thumbsupNumber'))+1
        elif type_==2:#踩
            update_dict["crazilyNumber"]=int(rets[0].get('crazilyNumber'))+1
        error = jiankangbaogao.updatebyparams(jiankangbaogao,jiankangbaogao, update_dict)
        if error!=None:
            msg['code'] = crud_error_code
            msg['msg'] = error
        return JsonResponse(msg, encoder=CustomJsonEncoder)


def jiankangbaogao_info(request,id_):
    '''
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        try:
            obj = jiankangbaogao.objects.get(pk=id_)
            data_dict = model_to_dict(obj)
            for field in jiankangbaogao._meta.fields:
                if 'DateTimeField' in field.get_internal_type():
                    val = getattr(obj, field.name, None)
                    if val:
                        data_dict[field.name] = str(val)[:19].replace('T', ' ')
            msg['data'] = data_dict
        except:
            pass
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def jiankangbaogao_detail(request,id_):
    '''
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        try:
            data = jiankangbaogao.objects.get(pk=int(id_))
            data_dict = {
                "id": data.id,
                "addtime": data.addtime.strftime("%Y-%m-%d %H:%M:%S") if data.addtime else "",
                "baogaobianhao": data.baogaobianhao if data.baogaobianhao else "",
                "yonghuzhanghao": data.yonghuzhanghao if data.yonghuzhanghao else "",
                "yonghuxingming": data.yonghuxingming if data.yonghuxingming else "",
                "nianling": data.nianling if data.nianling else "",
                "baogaofujian": data.baogaofujian if data.baogaofujian else "",
                "zhanghao": data.zhanghao if data.zhanghao else "",
                "fengxiandengji": data.fengxiandengji if data.fengxiandengji else "",
                "jiankangjianyi": data.jiankangjianyi if data.jiankangjianyi else "",
                "fabushijian": data.fabushijian.strftime("%Y-%m-%d %H:%M:%S") if data.fabushijian else "",
            }
            msg['data'] = data_dict
        except jiankangbaogao.DoesNotExist:
            pass
        except Exception as e:
            msg['code'] = crud_error_code
            msg['msg'] = str(e)
        return JsonResponse(msg, encoder=CustomJsonEncoder)


def jiankangbaogao_update(request):
    '''
    '''
    request.funname = __name__+"."+jiankangbaogao_update.__name__
    request.operation = "更新健康报告"
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")

        if req_dict.get("mima") and "mima" not in jiankangbaogao.getallcolumn(jiankangbaogao,jiankangbaogao) :
            del req_dict["mima"]
        try:
            del req_dict["clickNumber"]
        except:
            pass


        error = jiankangbaogao.updatebyparams(jiankangbaogao, jiankangbaogao, req_dict)
        if error!=None:
            msg['code'] = crud_error_code
            msg['msg'] = error

        return JsonResponse(msg, encoder=CustomJsonEncoder)


def jiankangbaogao_delete(request):
    '''
    批量删除
    '''
    request.funname = __name__+"."+jiankangbaogao_delete.__name__
    request.operation = "删除健康报告"
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")

        error=jiankangbaogao.deletes(jiankangbaogao,
            jiankangbaogao,
             req_dict.get("ids")
        )
        if error!=None:
            msg['code'] = crud_error_code
            msg['msg'] = error
        return JsonResponse(msg, encoder=CustomJsonEncoder)


def jiankangbaogao_vote(request,id_):
    '''
    浏览点击次数（表属性[browseClick:是/否]，点击字段（clickNumber），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1）
统计商品或新闻的点击次数；提供新闻的投票功能
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code}


        data= jiankangbaogao.getbyid(jiankangbaogao, jiankangbaogao, int(id_))
        for i in data:
            votenum=i.get('votenum')
            if votenum!=None:
                params={"id":int(id_),"votenum":votenum+1}
                error=jiankangbaogao.updatebyparams(jiankangbaogao,jiankangbaogao,params)
                if error!=None:
                    msg['code'] = crud_error_code
                    msg['msg'] = error
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def jiankangbaogao_importExcel(request):
    request.funname = __name__+"."+jiankangbaogao_importExcel.__name__
    request.operation = "导入健康报告"
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": "成功", "data": {}}

        excel_file = request.FILES.get("file", "")
        if excel_file.size > 100 * 1024 * 1024:  # 限制为 100MB
            msg['code'] = 400
            msg["msg"] = '文件大小不能超过100MB'
            return JsonResponse(msg, encoder=CustomJsonEncoder)
        file_type = excel_file.name.split('.')[1]
        
        if file_type in ['xlsx', 'xls']:
            data = xlrd.open_workbook(filename=None, file_contents=excel_file.read())
            table = data.sheets()[0]
            rows = table.nrows
            
            try:
                for row in range(1, rows):
                    row_values = table.row_values(row)
                    req_dict = {}
                    jiankangbaogao.createbyreq(jiankangbaogao, jiankangbaogao, req_dict,"否")
                    
            except:
                pass
                
        else:
            msg.code = 500
            msg.msg = "文件类型错误"
                
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def jiankangbaogao_sendemail(request):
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

        return JsonResponse(msg, encoder=CustomJsonEncoder)


# 推荐算法接口
def jiankangbaogao_autoSort2(request):
    
    if request.method in ["POST", "GET"]:
        req_dict = request.session.get("req_dict")
        cursor = connection.cursor()
        leixing = set()
        token = request.META.get('HTTP_TOKEN')
        decode_str = eval(base64.b64decode(token).decode("utf8"))
        user_id = decode_str['params']["id"]
        try:
            cursor.execute("select inteltype from storeup where userid = %d"%(user_id)+" and tablename = 'jiankangbaogao' order by addtime desc")
            rows = cursor.fetchall()
            for row in rows:
                for item in row:
                    if item != None:
                        leixing.add(item)
        except:
            leixing = set()
        
        L = []
        cursor.execute("select * from jiankangbaogao where $intelRecomColumn in ('%s"%("','").join(leixing)+"') union all select * from jiankangbaogao where $intelRecomColumn not in('%s"%("','").join(leixing)+"')")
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


        return JsonResponse({"code": 0, "msg": '',  "data":{"currPage":1,"totalPage":1,"total":1,"pageSize":5,"list": L[0:int(req_dict["limit"])]}})












