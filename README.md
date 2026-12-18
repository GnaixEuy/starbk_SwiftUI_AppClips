<div align="center">

# 仿某巴克 轻 App

用 SwiftUI 写的咖啡点单轻应用练习项目：浏览饮品、选杯型和配奶、下单、在侧边栏查看未支付订单并支付。

![Swift](https://img.shields.io/badge/Swift-5-F05138?logo=swift&logoColor=white)
![SwiftUI](https://img.shields.io/badge/UI-SwiftUI-0A84FF?logo=swift&logoColor=white)
![iOS](https://img.shields.io/badge/iOS-15.2%2B-000000?logo=apple&logoColor=white)
![macOS](https://img.shields.io/badge/macOS-12.1%2B-000000?logo=apple&logoColor=white)
![Purpose](https://img.shields.io/badge/用途-学习练习-00704A)

<img src="docs/screenshots/preview.png" alt="首页、杯型选择、未支付订单、支付" width="100%">

</div>

> [!NOTE]
> 这是跟着教学视频做的个人练习，不是任何品牌的官方应用，仅供学习交流，严禁用于商业用途。参考来源见文末[致谢](#致谢与声明)。

## 目录

- [功能](#功能)
- [截图](#截图)
- [多语言](#多语言)
- [技术栈](#技术栈)
- [运行项目](#运行项目)
- [后端接口](#后端接口)
- [项目结构](#项目结构)
- [已知问题](#已知问题)
- [致谢与声明](#致谢与声明)

## 功能

- **饮品浏览**：热茶、星冰乐、热咖啡、冰咖啡四个分类，共 16 款饮品，横向滑动切换卡片。
- **饮品详情**：上拉底部面板展开选项，杯型分中杯、大杯、特大杯；支持配奶的饮品还会出现配奶选项。
- **下单**：点「添加到购物袋」创建订单，底部弹出「已下单，等待支付」提示，购物袋角标随之加一。
- **订单侧边栏**：点左侧绿色弧形把手展开，列出所有未支付订单，可删除或进入支付。
- **支付**：选择 Apple Pay、微信或支付宝（只是界面演示，不接真实支付），支付后播放成功动画并提示「已支付，配送中！」。
- **多语言**：简体中文、繁体中文、英文、日文、韩文、泰文、维吾尔文，跟随系统语言切换，维吾尔文自动从右往左排版。

## 截图

以下截图由 iPhone 18 Pro 模拟器（iOS 27.3）实拍，数据来自仓库内的 [模拟后端](#后端接口)。

| 首页 | 切换分类 | 饮品详情 |
| :---: | :---: | :---: |
| <img src="docs/screenshots/01-home.png" width="240"> | <img src="docs/screenshots/02-category.png" width="240"> | <img src="docs/screenshots/03-detail.png" width="240"> |
| **选择杯型** | **下单提示** | **未支付订单** |
| <img src="docs/screenshots/04-options.png" width="240"> | <img src="docs/screenshots/05-ordered.png" width="240"> | <img src="docs/screenshots/06-orders.png" width="240"> |
| **选择支付方式** | **支付成功** | **配送中** |
| <img src="docs/screenshots/07-pay.png" width="240"> | <img src="docs/screenshots/08-paid.png" width="240"> | <img src="docs/screenshots/09-delivering.png" width="240"> |

> [!TIP]
> 原课程的商品实拍图无法随仓库分发，截图里的商品图是用各分类的线稿图标临时替代的，所以同一分类的饮品显示同一个图标。

## 多语言

界面文字跟随系统语言，下面依次是英文、日文、繁体中文、维吾尔文：

<img src="docs/screenshots/languages.png" alt="英文、日文、繁体中文、维吾尔文界面" width="100%">

饮品名称来自后端数据，不参与本地化，所以各语言下都显示中文。

## 技术栈

| 类别 | 内容 |
| --- | --- |
| 语言 / 框架 | Swift 5、SwiftUI，iOS 与 macOS 双 Target 共用 `Shared/` 代码 |
| 网络请求 | [Request](https://github.com/carson-katri/swift-request) 1.4.0 |
| 网络图片 | [SDWebImage](https://github.com/SDWebImage/SDWebImage) 5.12.2、[SDWebImageSwiftUI](https://github.com/SDWebImage/SDWebImageSwiftUI) 2.0.2（SDWebImageSwiftUI 引用的是 Gitee 镜像） |
| 后端 | 原课程使用 [Strapi](https://strapi.io/) v3，本仓库提供了一个 Python 模拟后端替代 |
| 依赖管理 | Swift Package Manager，打开工程后 Xcode 会自动拉取 |

## 运行项目

### 1. 准备环境

- macOS 与 Xcode（截图使用的环境：Xcode 配 iOS 27.3 模拟器）
- Python 3（运行模拟后端用，macOS 自带即可）

### 2. 补齐资源文件

图片、颜色和多语言文件没有放在本仓库里，工程引用的是原课程项目里的资源目录 `../../starducks/Shared/Resource`。需要把原项目克隆到**和本仓库同级**的目录：

```bash
git clone https://github.com/GnaixEuy/starbk_SwiftUI_AppClips.git
git clone https://github.com/yagamis/starducks.git
```

克隆完成后目录结构应该是这样：

```text
.
├── starbk_SwiftUI_AppClips/   # 本仓库
└── starducks/                 # 原课程项目，提供 Shared/Resource
```

### 3. 启动后端

App 启动时会请求 `http://localhost:1337`，先在本仓库根目录运行模拟后端：

```bash
python3 tools/mock_server.py
```

它会读取 `Shared/Data/Mock/drinks.json` 提供饮品数据，并预置三条未支付订单；订单只保存在内存里，重启后恢复初始状态。

如果想显示商品图，可以准备一个目录，放入 `cat_hottea.png`、`cat_frappuccino.png`、`cat_hotcoffee.png`、`cat_icedcoffee.png` 四张图，启动时加上 `--uploads <目录>`，后端会按饮品所属分类返回对应图片。不加这个参数时商品卡片不显示图片，其他功能正常。

> [!IMPORTANT]
> 模拟器可以直接访问本机的 `localhost`。在真机上运行时需要把 [`Shared/Data/Live/Network.swift`](Shared/Data/Live/Network.swift) 里的 `baseUrl` 改成电脑的局域网地址，并用 `python3 tools/mock_server.py --host 0.0.0.0` 启动后端。

### 4. 编译运行

用 Xcode 打开 `starbuck.xcodeproj`，选择 `starbuck (iOS)` Scheme 和一台 iPhone 模拟器，按 <kbd>⌘</kbd> + <kbd>R</kbd>。

也可以用命令行编译：

```bash
xcodebuild -project starbuck.xcodeproj -scheme "starbuck (iOS)" \
  -sdk iphonesimulator -destination 'generic/platform=iOS Simulator' \
  CODE_SIGNING_ALLOWED=NO build
```

## 后端接口

App 用到的接口如下，模拟后端 [`tools/mock_server.py`](tools/mock_server.py) 按同样的形式实现：

| 方法 | 路径 | 说明 |
| --- | --- | --- |
| `GET` | `/drinks` | 获取全部分类及饮品 |
| `GET` | `/orders?status=0` | 获取订单，`status=0` 为未支付，`1` 为已支付 |
| `POST` | `/orders` | 创建订单 |
| `PUT` | `/orders/:id` | 更新订单，支付时把 `status` 改为 `1` 并写入 `payvender` |
| `DELETE` | `/orders/:id` | 删除订单 |
| `GET` | `/uploads/*` | 商品图片 |

不想启动后端的话，也可以把 [`HomeView.swift`](Shared/Scene/HomeView.swift) 里的 `getDataFromNetwork()` 换成已注释的 `getDataFromLocal()`，直接读取本地 JSON 展示饮品列表；不过下单和支付仍然需要后端。

## 项目结构

```text
Shared/
├── starbuckApp.swift        # App 入口
├── Scene/                   # 页面：首页 HomeView、详情 DetailView
├── View/
│   ├── Home/                # 分类栏、饮品卡片、名称与价格
│   ├── Detail/              # 杯型、配奶选项，添加到购物袋按钮
│   ├── Order/               # 订单侧边栏、支付页、支付成功动画
│   └── Reusable/            # 购物袋按钮、下单提示、价格标签等通用组件
├── Data/
│   ├── Model/               # Drink、DrinkMenu、Order 数据模型
│   ├── Live/Network.swift   # 后端地址与接口路径
│   └── Mock/                # 本地示例数据 drinks.json、orders.json
└── Helper/                  # 屏幕尺寸、毛玻璃等工具
macOS/                       # macOS Target 配置
tools/mock_server.py         # 本地模拟后端
docs/screenshots/            # README 截图
```

## 已知问题

- 资源文件依赖仓库外的原课程项目，单独克隆本仓库无法编译。
- 多语言目录 `ar.lproj` 里实际是维吾尔文翻译，沿用自原课程资源。
- macOS Target 没有重新验证过，截图和上面的步骤都基于 iOS。

## 致谢与声明

- 教学视频：[小波老师](https://www.youtube.com/channel/UCYeN6lt7_RCTxKdTcFv_tSQ) 的 [iOS 14 轻 App 开发](https://www.youtube.com/watch?v=57xzl7AQcAk&t=9s)
- 原项目：[yagamis/starducks](https://github.com/yagamis/starducks)

**只做个人练习记录，仅供学习交流，严禁用于商业用途，版权归原作者所有，如有侵权请立即与我联系，我将及时处理。**
