# 系统与工具清单

## 攻击机（macOS, Apple Silicon）

| 组件 | 版本/说明 |
|---|---|
| 操作系统 | macOS 26 (Apple Silicon) |
| Python | 3.13.10（项目 venv） |
| ssh2-python | 源码编译（libssh2 1.11.1 via Homebrew，rpath 修复） |
| requests / pyftpdlib | XMiR-Patcher 依赖 |
| curl / dig / nc | 网络探测 |
| Homebrew 工具 | cmake、squashfs (unsquashfs)、libssh2、openssl@3 |
| HTTP 服务 | `python3 -m http.server 8123` 提供固件与信标 |

### 网络布局

```
上游网络 192.168.18.0/24
   ├─ Mac en0: 192.168.18.163
   └─ (Xiaomi 4C WAN 侧)
Xiaomi 4C LAN 192.168.31.0/24
   ├─ 路由器: 192.168.31.1
   └─ Mac en7: 192.168.31.235 ← 所有回连/下载必须使用此地址
```

> 教训：路由器主动回连若指向 WAN 侧地址（18.x）会被其自身防火墙丢弃；
> 所有信标与 URL 升级必须使用 LAN 侧地址。

## 目标设备

| 项 | 值 |
|---|---|
| 型号 | Xiaomi Mi Router 4C (R4CM) |
| SoC | MediaTek MT7628AN (mipsel, 580MHz) |
| RAM | 64MB |
| Flash | 16MB SPI NOR — Eon EN25QH128 (id 1c7018) |
| 原固件 | MiWiFi 2.14.502 → 降级 2.14.80 |
| 分区 | mtd0 ALL / mtd1 Bootloader / mtd7 OS1 (12.4MB) / mtd8 rootfs … |

## 固件来源

| 固件 | 来源 | MD5 |
|---|---|---|
| 2.14.502 (ebc4e) | 官方 CDN | 0ac64c5efb88ed9a98c1b62b92febc4e |
| 2.14.80 (cb838) | 官方 CDN | 34a3a7f1bdb395d97310a2fa48ccb838 |
| 2.14.500 (0ab4e) | web.archive.org | 85be3d185ab21559a44d94111380ab4e |
| 3.0.23 INT (c6fa8) | github.com/bakabtw/miwifi_r4cm_firmware | aa2ea1db85b8c7e5b2bac125b78c6fa8 |
| OpenWrt 24.10.8 | downloads.openwrt.org / 清华镜像 | sha256 9faf0e32…afbe7 |

## 逆向工具链

| 工具 | 用途 |
|---|---|
| unsquashfs | 解包 rootfs |
| Jinzear | 破解 Fate/Z 加密 Lua（小米自研字节码） |
| strings / dd | 二进制分析与分区提取 |

## 漏洞与通道

| 名称 | 位置 | 作用 |
|---|---|---|
| c_upload 任意解包 | `/api/misystem/c_upload` | 2021 版固件：tar 解包到 /tmp 根 |
| speedtest 命令注入 | `/tmp/speedtest_urls.xml` + `/api/xqnetdetect/netspeed` | XML 中的 URL 进入 `os.execute` |
| upgrade_rom URL 通道 | `/api/xqsystem/upgrade_rom` | 路由器自下载固件，无版本校验 |
| CVE-2023-26315 | `/api/xqdatacenter/request` | 授权后隧道注入（本机型 API 表缩减，629 不可用） |
