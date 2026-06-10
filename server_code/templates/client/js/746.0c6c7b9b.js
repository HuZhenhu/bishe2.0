"use strict";
(self["webpackChunkvue3_nf0"] = self["webpackChunkvue3_nf0"] || []).push([[746],{

/***/ 1746:
/***/ (function(__unused_webpack_module, __webpack_exports__, __webpack_require__) {

// ESM COMPAT FLAG
__webpack_require__.r(__webpack_exports__);

// EXPORTS
__webpack_require__.d(__webpack_exports__, {
  "default": function() { return /* binding */ login; }
});

// EXTERNAL MODULE: ../../../../../project/back/8082/generator/node_modules_front/5/node_modules/@vue/runtime-core/dist/runtime-core.esm-bundler.js
var runtime_core_esm_bundler = __webpack_require__(3234);
// EXTERNAL MODULE: ../../../../../project/back/8082/generator/node_modules_front/5/node_modules/@vue/shared/dist/shared.esm-bundler.js
var shared_esm_bundler = __webpack_require__(2472);
// EXTERNAL MODULE: ../../../../../project/back/8082/generator/node_modules_front/5/node_modules/@vue/runtime-dom/dist/runtime-dom.esm-bundler.js
var runtime_dom_esm_bundler = __webpack_require__(7907);
// EXTERNAL MODULE: ../../../../../project/back/8082/generator/node_modules_front/5/node_modules/@vue/reactivity/dist/reactivity.esm-bundler.js
var reactivity_esm_bundler = __webpack_require__(168);
// EXTERNAL MODULE: ../../../../../project/back/8082/generator/node_modules_front/5/node_modules/vuex/dist/vuex.esm-bundler.js + 5 modules
var vuex_esm_bundler = __webpack_require__(4526);
// EXTERNAL MODULE: ./src/utils/menu.js
var menu = __webpack_require__(1522);
;// CONCATENATED MODULE: ../../../../../project/back/8082/generator/node_modules_front/5/node_modules/thread-loader/dist/cjs.js!../../../../../project/back/8082/generator/node_modules_front/5/node_modules/babel-loader/lib/index.js??clonedRuleSet-40.use[1]!../../../../../project/back/8082/generator/node_modules_front/5/node_modules/vue-loader/dist/index.js??ruleSet[0].use[0]!./src/views/pages/login.vue?vue&type=script&setup=true&lang=js

const _hoisted_1 = {
  class: "login_view"
};
const _hoisted_2 = {
  class: "box"
};
const _hoisted_3 = {
  class: "form",
  style: {
    "z-index": "1"
  }
};
const _hoisted_4 = {
  class: "projectName"
};
const _hoisted_5 = {
  class: "form-inner"
};
const _hoisted_6 = {
  key: 0,
  class: "form-item userName"
};
const _hoisted_7 = {
  key: 1,
  class: "form-item password"
};
const _hoisted_8 = {
  key: 2,
  class: "form-item code"
};
const _hoisted_9 = {
  key: 3,
  class: "remember_view"
};
const _hoisted_10 = {
  key: 4,
  class: "form-item roles"
};
const _hoisted_11 = ["onClick"];
const _hoisted_12 = {
  class: "forget-row"
};
const _hoisted_13 = {
  class: "register-row"
};



/* harmony default export */ var loginvue_type_script_setup_true_lang_js = ({
  __name: 'login',
  setup(__props) {
    const store = (0,vuex_esm_bundler/* useStore */.oR)();
    const projectName = (0,reactivity_esm_bundler/* ref */.iH)(`基于Python的医疗健康数据分析系统的设计与实现`);
    const userList = (0,reactivity_esm_bundler/* ref */.iH)([]);
    const menus = (0,reactivity_esm_bundler/* ref */.iH)([]);
    const loginForm = (0,reactivity_esm_bundler/* ref */.iH)({
      role: '',
      username: '',
      password: ''
    });
    const tableName = (0,reactivity_esm_bundler/* ref */.iH)('');
    const loginType = (0,reactivity_esm_bundler/* ref */.iH)(1);
    //是否记住密码
    const rememberPassword = (0,reactivity_esm_bundler/* ref */.iH)(false);
    const context = (0,runtime_core_esm_bundler/* getCurrentInstance */.FN)()?.appContext.config.globalProperties;
    //图形验证码
    const codes = (0,reactivity_esm_bundler/* ref */.iH)([{
      num: 1,
      color: '#000',
      rotate: '10deg',
      size: '16px'
    }, {
      num: 2,
      color: '#000',
      rotate: '10deg',
      size: '16px'
    }, {
      num: 3,
      color: '#000',
      rotate: '10deg',
      size: '16px'
    }, {
      num: 4,
      color: '#000',
      rotate: '10deg',
      size: '16px'
    }]);

    //获取验证码
    const getRandCode = (len = 4) => {
      randomString(len);
    };
    const randomString = (len = 4) => {
      let chars = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z", "A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z", "0", "1", "2", "3", "4", "5", "6", "7", "8", "9"];
      let colors = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "a", "b", "c", "d", "e", "f"];
      let sizes = ['14', '15', '16', '17', '18'];

      // let output = [];
      for (let i = 0; i < len; i++) {
        // 随机验证码
        let key = Math.floor(Math.random() * chars.length);
        codes.value[i].num = chars[key];
        // 随机验证码颜色
        let code = '#';
        for (let j = 0; j < 6; j++) {
          let key = Math.floor(Math.random() * colors.length);
          code += colors[key];
        }
        codes.value[i].color = code;
        // 随机验证码方向
        let rotate = Math.floor(Math.random() * 60);
        let plus = Math.floor(Math.random() * 2);
        if (plus == 1) rotate = '-' + rotate;
        codes.value[i].rotate = 'rotate(' + rotate + 'deg)';
        // 随机验证码字体大小
        let size = Math.floor(Math.random() * sizes.length);
        codes.value[i].size = sizes[size] + 'px';
      }
    };
    //注册
    const handleRegister = tableName => {
      context?.$router.push(`/${tableName}Register`);
    };
    //登录用户tab切换
    const tabClick = role => {
      loginForm.value.role = role;
    };
    const handleLogin = () => {
      if (!loginForm.value.username) {
        context?.$toolUtil.message('请输入用户名', 'error');
        return;
      }
      if (!loginForm.value.password) {
        context?.$toolUtil.message('请输入密码', 'error');
        return;
      }
      if (userList.value.length > 1) {
        if (!loginForm.value.role) {
          context?.$toolUtil.message('请选择角色', 'error');
          verifySlider.reset();
          return;
        }
        for (let i = 0; i < menus.value.length; i++) {
          if (menus.value[i].roleName == loginForm.value.role) {
            tableName.value = menus.value[i].pathName || menus.value[i].tableName;
          }
        }
      } else {
        tableName.value = userList.value[0].pathName || userList.value[0].tableName;
        loginForm.value.role = userList.value[0].roleName;
      }
      let code = '';
      for (let i in codes.value) {
        code += codes.value[i].num;
      }
      if (!loginForm.value.code) {
        context?.$toolUtil.message('请输入验证码', 'error');
        return;
      }
      if (loginForm.value.code.toLowerCase() != code.toLowerCase()) {
        context?.$toolUtil.message('验证码输入有误', 'error');
        getRandCode();
        return;
      }
      login();
    };
    const login = () => {
      context?.$http({
        url: `${tableName.value}/login?username=${loginForm.value.username}&password=${loginForm.value.password}`,
        method: 'post'
      }).then(res => {
        //是否保存当前账号密码至缓存
        if (rememberPassword.value) {
          let loginForm1 = JSON.parse(JSON.stringify(loginForm.value));
          delete loginForm1.code;
          context?.$toolUtil.storageSet("frontLoginForm", JSON.stringify(loginForm1));
        } else {
          context?.$toolUtil.storageRemove("frontLoginForm");
        }
        context?.$toolUtil.storageSet("frontToken", res.data.token);
        context?.$toolUtil.storageSet("frontRole", loginForm.value.role);
        context?.$toolUtil.storageSet("frontSessionTable", tableName.value);
        store.dispatch('user/getSession');
        let path = context?.$toolUtil.storageGet('toPath');
        if (path && path != '/login') {
          context?.$router.replace(path);
          context?.$toolUtil.storageRemove('toPath');
          return;
        }
        context?.$router.replace(`/index/${tableName.value}Center`);
      }, err => {});
    };
    //获取菜单
    const getMenu = async () => {
      let arr = menu/* default.list */.Z.list();
      if (!arr) {
        let res = await context?.$http.get("menu/list");
        context?.$toolUtil.storageSet("menus", res.data.data.list[0].menujson);
        arr = JSON.parse(res.data.data.list[0].menujson);
      }
      menus.value = arr;
      for (let i = 0; i < menus.value.length; i++) {
        if (menus.value[i].hasFrontLogin == '是') {
          userList.value.push(menus.value[i]);
        }
      }
    };
    //初始化
    const init = async () => {
      await getMenu();
      //获取缓存是否有保存的账号密码
      let form = context?.$toolUtil.storageGet('frontLoginForm');
      if (form) {
        loginForm.value = JSON.parse(form);
        rememberPassword.value = false;
      } else {
        loginForm.value.role = userList.value[0].roleName;
      }
      getRandCode();
    };
    (0,runtime_core_esm_bundler/* onMounted */.bv)(() => {
      init();
    });
    return (_ctx, _cache) => {
      const _component_el_input = (0,runtime_core_esm_bundler/* resolveComponent */.up)("el-input");
      const _component_el_checkbox = (0,runtime_core_esm_bundler/* resolveComponent */.up)("el-checkbox");
      const _component_el_button = (0,runtime_core_esm_bundler/* resolveComponent */.up)("el-button");
      return (0,runtime_core_esm_bundler/* openBlock */.wg)(), (0,runtime_core_esm_bundler/* createElementBlock */.iD)("div", _hoisted_1, [(0,runtime_core_esm_bundler/* createElementVNode */._)("div", _hoisted_2, [(0,runtime_core_esm_bundler/* createElementVNode */._)("div", _hoisted_3, [_cache[11] || (_cache[11] = (0,runtime_core_esm_bundler/* createElementVNode */._)("div", {
        class: "logo"
      }, null, -1)), _cache[12] || (_cache[12] = (0,runtime_core_esm_bundler/* createElementVNode */._)("div", {
        class: "tip"
      }, "Welcome", -1)), (0,runtime_core_esm_bundler/* createElementVNode */._)("div", _hoisted_4, (0,shared_esm_bundler/* toDisplayString */.zw)(projectName.value), 1), (0,runtime_core_esm_bundler/* createElementVNode */._)("div", _hoisted_5, [loginType.value == 1 ? ((0,runtime_core_esm_bundler/* openBlock */.wg)(), (0,runtime_core_esm_bundler/* createElementBlock */.iD)("div", _hoisted_6, [_cache[6] || (_cache[6] = (0,runtime_core_esm_bundler/* createElementVNode */._)("div", {
        class: "label"
      }, " 账号： ", -1)), (0,runtime_core_esm_bundler/* createVNode */.Wm)(_component_el_input, {
        class: "item-input",
        modelValue: loginForm.value.username,
        "onUpdate:modelValue": _cache[0] || (_cache[0] = $event => loginForm.value.username = $event),
        placeholder: "请输入账号",
        name: "username"
      }, null, 8, ["modelValue"])])) : (0,runtime_core_esm_bundler/* createCommentVNode */.kq)("", true), loginType.value == 1 ? ((0,runtime_core_esm_bundler/* openBlock */.wg)(), (0,runtime_core_esm_bundler/* createElementBlock */.iD)("div", _hoisted_7, [_cache[7] || (_cache[7] = (0,runtime_core_esm_bundler/* createElementVNode */._)("div", {
        class: "label"
      }, " 密码： ", -1)), (0,runtime_core_esm_bundler/* createVNode */.Wm)(_component_el_input, {
        class: "item-input",
        modelValue: loginForm.value.password,
        "onUpdate:modelValue": _cache[1] || (_cache[1] = $event => loginForm.value.password = $event),
        type: "password",
        "show-password": "",
        placeholder: "请输入密码"
      }, null, 8, ["modelValue"])])) : (0,runtime_core_esm_bundler/* createCommentVNode */.kq)("", true), loginType.value == 1 ? ((0,runtime_core_esm_bundler/* openBlock */.wg)(), (0,runtime_core_esm_bundler/* createElementBlock */.iD)("div", _hoisted_8, [_cache[8] || (_cache[8] = (0,runtime_core_esm_bundler/* createElementVNode */._)("div", {
        class: "label"
      }, " 验证码： ", -1)), (0,runtime_core_esm_bundler/* createVNode */.Wm)(_component_el_input, {
        class: "item-input",
        placeholder: "请输入验证码",
        type: "text",
        modelValue: loginForm.value.code,
        "onUpdate:modelValue": _cache[2] || (_cache[2] = $event => loginForm.value.code = $event),
        onKeydown: (0,runtime_dom_esm_bundler/* withKeys */.D2)(handleLogin, ["enter", "native"])
      }, null, 8, ["modelValue"]), (0,runtime_core_esm_bundler/* createElementVNode */._)("div", {
        class: "code-info",
        onClick: _cache[3] || (_cache[3] = $event => getRandCode(4))
      }, [((0,runtime_core_esm_bundler/* openBlock */.wg)(true), (0,runtime_core_esm_bundler/* createElementBlock */.iD)(runtime_core_esm_bundler/* Fragment */.HY, null, (0,runtime_core_esm_bundler/* renderList */.Ko)(codes.value, (item, index) => {
        return (0,runtime_core_esm_bundler/* openBlock */.wg)(), (0,runtime_core_esm_bundler/* createElementBlock */.iD)("span", {
          style: (0,shared_esm_bundler/* normalizeStyle */.j5)({
            color: item.color,
            transform: item.rotate,
            fontSize: item.size,
            padding: '0 3px',
            display: 'inline-block'
          }),
          key: index
        }, (0,shared_esm_bundler/* toDisplayString */.zw)(item.num), 5);
      }), 128))])])) : (0,runtime_core_esm_bundler/* createCommentVNode */.kq)("", true), loginType.value == 1 ? ((0,runtime_core_esm_bundler/* openBlock */.wg)(), (0,runtime_core_esm_bundler/* createElementBlock */.iD)("div", _hoisted_9, [(0,runtime_core_esm_bundler/* createVNode */.Wm)(_component_el_checkbox, {
        modelValue: rememberPassword.value,
        "onUpdate:modelValue": _cache[4] || (_cache[4] = $event => rememberPassword.value = $event),
        label: "记住密码",
        size: "large",
        "true-label": true,
        "false-label": false
      }, null, 8, ["modelValue"])])) : (0,runtime_core_esm_bundler/* createCommentVNode */.kq)("", true), userList.value.length > 1 ? ((0,runtime_core_esm_bundler/* openBlock */.wg)(), (0,runtime_core_esm_bundler/* createElementBlock */.iD)("div", _hoisted_10, [((0,runtime_core_esm_bundler/* openBlock */.wg)(true), (0,runtime_core_esm_bundler/* createElementBlock */.iD)(runtime_core_esm_bundler/* Fragment */.HY, null, (0,runtime_core_esm_bundler/* renderList */.Ko)(userList.value, (item, index) => {
        return (0,runtime_core_esm_bundler/* openBlock */.wg)(), (0,runtime_core_esm_bundler/* createElementBlock */.iD)("div", {
          class: (0,shared_esm_bundler/* normalizeClass */.C_)(["role", loginForm.value.role == item.roleName ? 'tabActive' : '']),
          style: (0,shared_esm_bundler/* normalizeStyle */.j5)({
            'width': 'calc(100% / ' + userList.value.length + ')'
          }),
          key: index,
          onClick: $event => tabClick(item.roleName)
        }, (0,shared_esm_bundler/* toDisplayString */.zw)(item.roleName), 15, _hoisted_11);
      }), 128))])) : (0,runtime_core_esm_bundler/* createCommentVNode */.kq)("", true), loginType.value == 1 ? ((0,runtime_core_esm_bundler/* openBlock */.wg)(), (0,runtime_core_esm_bundler/* createBlock */.j4)(_component_el_button, {
        key: 5,
        class: "login",
        onClick: handleLogin
      }, {
        default: (0,runtime_core_esm_bundler/* withCtx */.w5)(() => _cache[9] || (_cache[9] = [(0,runtime_core_esm_bundler/* createTextVNode */.Uk)("登录", -1)])),
        _: 1,
        __: [9]
      })) : (0,runtime_core_esm_bundler/* createCommentVNode */.kq)("", true), (0,runtime_core_esm_bundler/* createElementVNode */._)("div", _hoisted_12, [(0,runtime_core_esm_bundler/* createElementVNode */._)("div", _hoisted_13, [(0,runtime_core_esm_bundler/* createVNode */.Wm)(_component_el_button, {
        class: "register",
        onClick: _cache[5] || (_cache[5] = $event => handleRegister('yonghu'))
      }, {
        default: (0,runtime_core_esm_bundler/* withCtx */.w5)(() => _cache[10] || (_cache[10] = [(0,runtime_core_esm_bundler/* createTextVNode */.Uk)("注册用户", -1)])),
        _: 1,
        __: [10]
      })])])])])])]);
    };
  }
});
;// CONCATENATED MODULE: ./src/views/pages/login.vue?vue&type=script&setup=true&lang=js
 
;// CONCATENATED MODULE: ../../../../../project/back/8082/generator/node_modules_front/5/node_modules/mini-css-extract-plugin/dist/loader.js??clonedRuleSet-22.use[0]!../../../../../project/back/8082/generator/node_modules_front/5/node_modules/css-loader/dist/cjs.js??clonedRuleSet-22.use[1]!../../../../../project/back/8082/generator/node_modules_front/5/node_modules/vue-loader/dist/stylePostLoader.js!../../../../../project/back/8082/generator/node_modules_front/5/node_modules/postcss-loader/dist/cjs.js??clonedRuleSet-22.use[2]!../../../../../project/back/8082/generator/node_modules_front/5/node_modules/sass-loader/dist/cjs.js??clonedRuleSet-22.use[3]!../../../../../project/back/8082/generator/node_modules_front/5/node_modules/vue-loader/dist/index.js??ruleSet[0].use[0]!./src/views/pages/login.vue?vue&type=style&index=0&id=8ed04fda&lang=scss
// extracted by mini-css-extract-plugin

;// CONCATENATED MODULE: ./src/views/pages/login.vue?vue&type=style&index=0&id=8ed04fda&lang=scss

;// CONCATENATED MODULE: ./src/views/pages/login.vue



;

const __exports__ = loginvue_type_script_setup_true_lang_js;

/* harmony default export */ var login = (__exports__);

/***/ })

}]);
//# sourceMappingURL=746.0c6c7b9b.js.map