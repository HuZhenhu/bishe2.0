# coding:utf-8
__author__ = "ila"

import copy, re, time
import logging as log
from django.db import models
import datetime
from django.forms.models import model_to_dict
from django.core.paginator import Paginator
from django.db.models import ProtectedError
from threadlocals.threadlocals import get_current_request
from django.db.models import Sum, Max, Min, Avg,Count
from django.db.models import Q



# model基础类
class BaseModel(models.Model):
    class Meta:
        abstract = True

    def __Retrieve(self, model):

        datas = model.objects.all()

        return self.to_list(datas, datas)

    def retrieve(self, model):
        datas=self.__Retrieve(model, model)
        for i in datas:
            addtime=i.get("addtime")
            if addtime:
                addtime=str(addtime)[:19].replace("T"," ")
                i["addtime"]=addtime
        return datas

    def __Page(self, model, params, request, q):
        '''
        刷表专用
        http://ip:port/Cl378510265/${tableName}/page
        page 当前页
        pagesize 每页记录的长度
        sort 排序字段,写死在这,如果刷表出错，立马崩溃
        order 升序（默认asc）或者降序（desc）
        :param req_dict:
        :return:
        '''
        start_time = end_time  = None
        between_str=''
        time_field = ''
        paramss=copy.deepcopy(params)
        for k,v in paramss.items():
            if k.endswith('_start') or k.endswith('Start'):
                start_time=copy.deepcopy(v)
                if k.endswith('_start'):
                    time_field = k[:-6]  # 去掉 _start
                else:
                    time_field = k[:-5]  # 去掉 Start
                del params[k]
            if k.endswith('_end') or k.endswith('End'):
                end_time=copy.deepcopy(v)
                del params[k]
        if start_time and end_time and time_field:
            between_str = '.filter({}__range= ["{}", "{}"])'.format(time_field, start_time, end_time)

        # 获取排序字段和顺序
        sort = copy.deepcopy(params.get('sort'))
        order = copy.deepcopy(params.get('order'))
        page = copy.deepcopy(params.get('page')) if params.get('page') != None else 1
        limit = copy.deepcopy(params.get('limit')) if params.get('limit') != None else 999999999

        # 如果sort为空，尝试使用模型的__sort__属性
        if sort is None:
            try:
                sort = model.__sort__
            except:
                sort = 'id'  # 默认排序字段

        try:
            del params['sort']
        except:
            pass

        try:
            del params['order']
        except:
            pass

        try:
            del params['page']
        except:
            pass

        try:
            del params['limit']
        except:
            pass

        # 手工实现模糊搜索orz
        fuzzy_key, fuzzy_val,contain_str = None, None,''
        print(params)
        condition = {}
        for k, v in params.items():
            if "%" in str(v):
                fuzzy_key = copy.deepcopy(k)
                fuzzy_val = copy.deepcopy(v)
                if fuzzy_key != None:
                    # del params[fuzzy_key]
                    valList = fuzzy_val.split('%,%')
                    fuzzy_val = fuzzy_val.replace("%", "")
                    length = len(valList)
                    if length >= 2:
                        filterStr = ''
                        for i, v in enumerate(valList):
                            if i == length - 1:
                                filterStr += 'Q({}__icontains="{}")'.format(fuzzy_key, v.replace("%", ""))
                            else:
                                filterStr += 'Q({}__icontains="{}")|'.format(fuzzy_key, v.replace("%", ""))
                        contain_str += '.filter({})'.format(filterStr)
                    else:
                        contain_str += '.filter({}__icontains="{}")'.format(fuzzy_key, fuzzy_val)
            else:
                # 跳过空字符串值，避免IntegerField等类型报错
                if v == '' or v is None:
                    continue
                condition[copy.deepcopy(k)] = copy.deepcopy(v)
        order_by_str=''
        if sort != None:
            order_sort_list = [None] * len(sort.split(","))
            for index, value in enumerate(sort.split(",")):
                for field in model._meta.get_fields():
                    if field.db_column == value:
                        value = field.name
                        break
                if order != None and order.split(",")[index] == 'desc':
                    order_sort_list[index] = "'-{}'".format(value)
                else:
                    order_sort_list[index] = "'{}'".format(value)
            order_sort_str = ",".join(order_sort_list)
            order_by_str = '.order_by({})'.format(order_sort_str)

        datas = eval(
            '''model.objects.filter(**condition).filter(q){}{}{}.all()'''.format(contain_str, between_str, order_by_str))

        p = Paginator(datas, int(limit))
        try:
            p2 = p.page(int(page))
            page_datas = list(p2.object_list)
        except:
            page_datas = []
        pages = p.num_pages

        try:
            from django.forms import model_to_dict
            newData = []
            for d in page_datas:
                item = model_to_dict(d)
                for field in model._meta.fields:
                    if 'DateTimeField' in field.get_internal_type():
                        val = getattr(d, field.name, None)
                        if val:
                            item[field.name] = str(val)[:19].replace('T', ' ')
                newData.append(item)
        except Exception as e:
            print(Exception, ":", e)
            newData = []

        total = p.count


        # __authTables__
        if params.get("tablename") == 'users':
            return newData, p.page, pages, p.count, p.per_page
        newDataa = []
        if hasattr(self, "__authTables__") and self.__authTables__ != {} and request != {} and request.session.get("tablename") != 'users':
            par_keys = params.keys()
            authtables_keys = self.__authTables__.keys()
            list1 = list(set(par_keys).intersection(set(authtables_keys)))
            if len(list1) > 0 and False:
                for i in newData:
                    if i.get(list1[0]) == params.get(list1[0]):
                        newDataa.append(i)
            else:
                newDataa = newData
        else:
            newDataa = newData

        filed_list=[]
        from django.apps import apps
        modelobj = apps.get_model('main', model.__doc__)
        for field in modelobj._meta.fields:
            if  'DateTimeField' in type(field).__name__ :
                filed_list.append(field.name)

        for index,i in enumerate(newData):
            for k,v in i.items():
                if  k in filed_list :
                    newData[index][k]=str(v)[:19]

        return newDataa, page, pages, total, limit

    def page(self, model, params, request={}, q=Q()):
        return self.__Page(self, model, params, request, q)

    def __GetByColumn(self, model, columnName, new_params):
        # data1= model.query.options(load_only(column)).all()
        datas = model.objects.values(columnName).filter(**new_params).all()
        data_set = set()
        for i in datas:
            data_set.add(i.get(columnName))
        return list(data_set)

    def getbyColumn(self, model, columnName, new_params):
        '''
        获取某表的某个字段的内容列表，去重
        :param model:
        :param column:
        :return:
        '''
        return self.__GetByColumn(self, model, columnName, new_params)

    def getbyparams(self, model, params):
        '''
        根据参数获取数据列表
        :param model:
        :param params:
        :return:
        '''
        from django.forms import model_to_dict
        datas = model.objects.filter(**params).all()
        result = []
        for d in datas:
            item = model_to_dict(d)
            # 格式化 addtime 字段
            if hasattr(d, 'addtime') and d.addtime:
                item['addtime'] = str(d.addtime)[:19].replace('T', ' ')
            # 处理其他 DateTimeField
            for field in model._meta.fields:
                if 'DateTimeField' in field.get_internal_type():
                    val = getattr(d, field.name, None)
                    if val:
                        item[field.name] = str(val)[:19].replace('T', ' ')
            result.append(item)
        return result

    def __CreateByReq(self, model, params,authPeople):
        '''
        根据请求参数创建对应模型记录的公共方法
        :param model:
        :param params:
        :return:
        '''

        column_list = []
        for col in model._meta.fields:
            if str(col.get_internal_type()).lower() == "bigintegerfield":
                column_list.append(col.name)
        for k, v in params.items():
            if k in column_list:
                try:
                    params[k] = int(v)
                except:
                    params[k] = 0

        column_list = []
        for col in model._meta.fields:
            if str(col.get_internal_type()).lower() == "integerfield":
                column_list.append(col.name)
        for k, v in params.items():
            if k in column_list :
                try:
                    params[k] = int(v)
                except:
                    params[k] = 0

        column_list = []
        for col in model._meta.fields:
            if str(col.get_internal_type()).lower() == "floatfield":
                column_list.append(col.name)
        for k, v in params.items():
            if k in column_list:
                try:
                    params[k] = float(v)
                except:
                    params[k] = 0.0

        data = model.objects.create(**params)
        return data

    def createbyreq(self, model, params, authPeople=''):
        '''
        根据请求参数创建对应模型记录的公共方法
        :param model:
        :param params:
        :return:
        '''
        # 修复：当作为类方法调用时（如 Model.createbyreq(Model, req_dict, "否")），
        # self 会绑定第一个参数，导致参数错位。这里做兼容处理。
        if isinstance(model, dict):
            # 参数错位：self=model类, model=req_dict, params=authPeople
            # 需要修正
            params, authPeople = model, params
            model = self
        data = self.__CreateByReq(model, params, authPeople)
        return data

    def __GetBySql(self, sql):
        from django.db import connection
        with connection.cursor() as cursor:
            cursor.execute(sql)
            fields = [col[0] for col in cursor.description]
            rows = cursor.fetchall()
        return fields, rows

    def getbysql(self, sql):
        '''
        根据sql获取数据
        :param sql:
        :return:
        '''
        fields, rows = self.__GetBySql(self, sql)
        if len(rows) > 0:
            result = []
            for row in rows:
                result.append(dict(zip(fields, row)))
            return result
        else:
            return []

    def to_list(self, datas, raw_datas):
        '''
        格式化数据的公共方法
        :param datas:
        :param raw_datas:
        :return:
        '''
        result = []
        for i in range(len(datas)):
            result.append(self.format(datas[i], raw_datas[i]))
        return result

    def format(self, data, raw_data):
        '''
        格式化一条数据的公共方法
        :param data:
        :param raw_data:
        :return:
        '''
        from django.apps import apps
        try:
            model_name = self.__class__.__name__.replace('_v', '')
            model = apps.get_model('main', model_name)
            for field in model._meta.fields:
                if 'TimeField' in field.get_internal_type():
                    date_str = str(data.get(field.name))
                    if date_str and date_str != 'None':
                        if '.' in date_str:
                            date_str = date_str.split('.')[0]
                        date_str = date_str.replace('T', ' ')
                        data[field.name] = date_str
        except:
            pass
        return data

    def getallcolumn(model, params):
        '''
        获取某个模型的所有字段
        :param model:
        :param params:
        :return:
        '''
        columns = []
        for field in model._meta.fields:
            columns.append(field.db_column)
        return columns

    def getbyid(self, model, id):
        '''
        根据id获取数据
        :param model:
        :param id:
        :return:
        '''
        try:
            data = model.objects.get(pk=id)
            return self.to_list([data], [data])
        except:
            return []

    def updatebyparams(self, model, params):
        '''
        根据参数更新数据
        :param model:
        :param params:
        :return:
        '''
        try:
            id = params.pop('id')
            model.objects.filter(pk=id).update(**params)
            return None
        except Exception as e:
            return str(e)

    def deleteByParams(self, model, params):
        '''
        根据参数删除数据
        :param model:
        :param params:
        :return:
        '''
        try:
            model.objects.filter(**params).delete()
            return None
        except Exception as e:
            return str(e)

    def deletes(self, model, ids):
        '''
        批量删除数据
        :param model:
        :param ids: ID列表、逗号分隔的ID字符串、或单个ID
        :return:
        '''
        try:
            if isinstance(ids, str):
                ids = [i.strip() for i in ids.split(',') if i.strip()]
            elif isinstance(ids, (int, float)):
                ids = [ids]
            elif not isinstance(ids, list):
                ids = [ids]
            model.objects.filter(pk__in=ids).delete()
            return None
        except Exception as e:
            return str(e)

    def deletebyid(self, model, id):
        '''
        根据id删除数据
        :param model:
        :param id:
        :return:
        '''
        try:
            model.objects.get(pk=id).delete()
            return None
        except Exception as e:
            return str(e)
