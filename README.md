# lib-wecom

企业微信自建应用通信库，只做**无业务状态的通用能力**：

- `WeComClient`：access_token 缓存、发送文本 / markdown / 图文卡片 / 图片、上传临时素材
- `WXBizMsgCrypt`：回调 URL 验证、消息加解密、签名、XML 组装与解析

不含绑定表、异议处理、消息模板等任何业务内容，供多个项目复用。

## 安装

```bash
pip install "lib-wecom @ git+https://github.com/pyss56/lib-wecom.git@v0.1.0"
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
```

不传参时自动从环境变量读取 `WECOM_CORP_ID` / `WECOM_CORP_SECRET` /
`WECOM_AGENT_ID` / `WECOM_TO_USER` / `WECOM_API_BASE_URL`。

### 回调加解密

```python
from wecom import WXBizMsgCrypt, parse_xml, build_reply_xml, build_encrypted_reply_xml

crypt = WXBizMsgCrypt(token, encoding_aes_key, corp_id)
plain = crypt.verify_url(msg_signature, timestamp, nonce, echostr)
```

## 版本

见 [Releases](https://github.com/pyss56/lib-wecom/releases)。
