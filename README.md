# lib-wecom

企业微信自建应用通信库，只做**无业务状态的通用能力**，是 Python 侧企微通信的唯一上游：

- `WeComClient`：access_token 缓存、消息发送（文本 / markdown / 图文卡片 / 图片 / 图文 news）、
  临时素材与图文图片上传（`upload_media` / `upload_img`）、通讯录只读查询
- `WXBizMsgCrypt`：回调 URL 验证、消息加解密、签名、XML 组装与解析

不含绑定表、异议处理、消息模板等任何业务内容，供多个项目复用。

## 安装

```bash
pip install "lib-wecom @ git+https://github.com/pyss56/lib-wecom.git@v0.2.0"
```

HA 集成等离线/受限环境推荐内嵌（vendored）：

```bash
python scripts/vendor.py <目标集成目录>   # 复制 wecom/ 并输出版本与 commit
```

或直接把 `wecom/` 目录拷贝到项目中。

## 用法

### 发送消息（推荐显式传参，多应用互不干扰）

```python
from wecom import WeComClient

client = WeComClient(
    corp_id="<CORP_ID>",
    corp_secret="<CORP_SECRET>",
    agent_id="<AGENT_ID>",
    to_user="@all",
    api_base_url="",  # 留空直连 qyapi.weixin.qq.com；可填代理地址规避 IP 白名单
)
client.send_text("你好")
client.send_markdown("**标题**")
client.send_news([{"title": "标题", "url": "https://...", "picurl": "https://..."}])
```

不传参时自动从环境变量读取 `WECOM_CORP_ID` / `WECOM_CORP_SECRET` /
`WECOM_AGENT_ID` / `WECOM_TO_USER` / `WECOM_API_BASE_URL`。

### 图片上传（图文封面）

```python
image_url = client.upload_img(png_bytes, "trend.png")  # media/uploadimg，返回可外链 URL
media_id = client.upload_media(png_bytes, "chart.png") # media/upload，返回临时素材 media_id
```

### 通讯录只读

```python
client.department_list()                       # 部门列表
client.user_simplelist(department_id=1)        # 部门成员简略列表
client.user_get("userid")                      # 成员详情
client.user_getuserid_by_mobile("138...")      # 手机号查 userid（需通讯录同步权限）
client.user_getuserid_by_email("a@b.com")      # 邮箱查 userid（需通讯录同步权限）
client.tag_list() / client.tag_get(tagid)      # 标签与标签成员
client.get_userid_by_oauth_code("CODE")        # OAuth code 换 userid
```

自建应用仅能读取其可见范围内的部门/成员；全量通讯录读写需通讯录同步 secret。
手机号/邮箱等敏感字段请最小化存储。

### 回调加解密

```python
from wecom import WXBizMsgCrypt, parse_xml, build_reply_xml, build_encrypted_reply_xml

crypt = WXBizMsgCrypt(token, encoding_aes_key, corp_id)
plain = crypt.verify_url(msg_signature, timestamp, nonce, echostr)
```

## 版本

见 [Releases](https://github.com/pyss56/lib-wecom/releases)。当前版本见 `wecom/__init__.py` 的 `__version__`。
