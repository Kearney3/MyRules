# 个人规则

只编辑本目录的五个 .list 文件。推送到 main 后会触发生成，客户端刷新规则集后生效。定时任务只写入 profiles 和 rules，保留本目录的源文件。

**此仓库公开**。请勿提交订阅地址、令牌或敏感内网域名。私密例外请放在客户端本地规则中。

私有域名和局域网优先直连。随后按表格从上到下匹配，首条匹配即结束，最后才进入广告和服务规则。

| 文件 | 命中后的处理 |
|---|---|
| [allow.list](allow.list) | 直连放行，优先于自定义拒绝和广告过滤 |
| [reject.list](reject.list) | 拒绝 |
| [direct.list](direct.list) | 强制直连 |
| [proxy.list](proxy.list) | 使用「🚀 节点选择」组，即使境外模式也生效 |
| [ai.list](ai.list) | 使用「🤖 AI 服务」策略组 |

每行一条，不附加策略名。以 # 开头的行是注释。仅支持精确域名与后缀，国际化域名请先转为 Punycode。

```text
DOMAIN,login.example.org
DOMAIN-SUFFIX,example.net
```

第一条只匹配 login.example.org，第二条匹配 example.net 及所有子域名。空文件会生成一个以 .invalid 结尾的保留占位域名，避免部分客户端拒绝空规则集。不要编辑 rules/list/custom-* 或 rules/yaml/custom-*，这些文件由脚本生成。
