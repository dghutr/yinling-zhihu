# 银龄知护 - GitHub Pages 部署指南

## 方法一：使用 GitHub 网页界面（推荐）

### 步骤 1：在 GitHub 创建新仓库

1. 访问 https://github.com/new
2. 填写仓库信息：
   - **Repository name**: `yinling-zhihu`（或你喜欢的名称）
   - **Description**: `银龄知护 - 面向银龄群体的语音 AI 生活助手`
   - **Public**（公开仓库）
   - **不要勾选** "Add a README file"
3. 点击 **Create repository**

### 步骤 2：将本地代码推送到 GitHub

在创建仓库后，GitHub 会显示推送指令，复制并运行以下命令：

```bash
cd d:\wonderfulProject\huanp\yinlingzhihu
git remote add origin https://github.com/YOUR_USERNAME/yinling-zhihu.git
git branch -M main
git push -u origin main
```

> ⚠️ 请将 `YOUR_USERNAME` 替换为你的 GitHub 用户名

### 步骤 3：启用 GitHub Pages

1. 进入仓库的 **Settings** 页面
2. 在左侧菜单找到 **Pages**
3. 在 **Source** 部分选择：
   - Branch: `main`
   - Folder: `/ (root)`
4. 点击 **Save**

### 步骤 4：访问你的网站

等待 1-2 分钟后，访问：
```
https://YOUR_USERNAME.github.io/yinling-zhihu/doc/index.html
```

---

## 方法二：使用 Git 命令行

### 前提条件

- 已安装 Git
- 已登录 GitHub 账号

### 完整命令

```bash
# 1. 添加远程仓库
git remote add origin https://github.com/YOUR_USERNAME/yinling-zhihu.git

# 2. 重命名分支为 main
git branch -M main

# 3. 推送代码
git push -u origin main
```

### 启用 GitHub Pages

通过 GitHub 网页界面启用（同方法一的步骤3）。

---

## 常见问题

### Q: 如何自定义域名？
在 Settings > Pages > Custom domain 中添加你的域名。

### Q: 为什么页面没有更新？
GitHub Pages 缓存需要几分钟生效，耐心等待即可。

### Q: 如何更新内容？
```bash
git add .
git commit -m "更新内容"
git push
```

### Q: 视频文件太大无法推送？
在 `.gitignore` 中已排除视频输出文件。如需包含视频，可上传到云存储后修改 HTML 中的视频链接。

---

## 项目结构

```
yinling-zhihu/
├── doc/
│   └── index.html          # 主页面（GitHub Pages 入口）
├── video/
│   └── yinling-zhihu/      # 视频教程相关
│       ├── output/         # 视频输出（已忽略）
│       └── preview.html    # 视频预览页
└── test_yinling_zhihu.py   # 测试用例
```

## 访问地址

部署成功后，可通过以下地址访问：

- **主页**: `https://YOUR_USERNAME.github.io/yinling-zhihu/doc/index.html`
- **视频预览**: `https://YOUR_USERNAME.github.io/yinling-zhihu/video/yinling-zhihu/preview.html`
