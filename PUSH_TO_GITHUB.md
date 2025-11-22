# 🚀 推送到GitHub指南

## ✅ Git仓库已初始化

项目已经初始化了Git仓库并创建了初始提交。

## 📋 推送到GitHub的步骤

### 步骤1: 在GitHub创建仓库

1. **访问GitHub**
   - 登录你的GitHub账号
   - 访问：https://github.com/new

2. **创建新仓库**
   - Repository name: `ai-om-demo`（或你喜欢的名字）
   - Description: `AI智能广告投放助手 MVP`
   - 选择 Public 或 Private
   - **不要**勾选"Initialize this repository with a README"（因为我们已经有了）
   - 点击"Create repository"

3. **复制仓库地址**
   - 创建后会显示仓库地址，例如：
     - HTTPS: `https://github.com/yourusername/ai-om-demo.git`
     - SSH: `git@github.com:yourusername/ai-om-demo.git`

### 步骤2: 添加远程仓库并推送

**如果使用HTTPS（推荐）：**

```bash
# 添加远程仓库（替换为你的仓库地址）
git remote add origin https://github.com/yourusername/ai-om-demo.git

# 推送代码
git push -u origin main
```

**如果使用SSH：**

```bash
# 添加远程仓库（替换为你的仓库地址）
git remote add origin git@github.com:yourusername/ai-om-demo.git

# 推送代码
git push -u origin main
```

### 步骤3: 如果分支名不是main

如果Git默认创建的是`master`分支，需要重命名：

```bash
# 重命名分支
git branch -M main

# 然后推送
git push -u origin main
```

## 🔐 GitHub认证

### 如果使用HTTPS

推送时可能需要认证：

1. **使用Personal Access Token（推荐）**
   - 访问：https://github.com/settings/tokens
   - 生成新token（选择`repo`权限）
   - 推送时使用token作为密码

2. **或使用GitHub CLI**
   ```bash
   gh auth login
   ```

### 如果使用SSH

确保已配置SSH密钥：

```bash
# 检查SSH密钥
ls -la ~/.ssh

# 如果没有，生成SSH密钥
ssh-keygen -t ed25519 -C "your_email@example.com"

# 添加SSH密钥到GitHub
# 复制公钥内容
cat ~/.ssh/id_ed25519.pub
# 然后添加到GitHub: https://github.com/settings/keys
```

## 📝 快速命令（一键推送）

创建仓库后，运行以下命令（替换仓库地址）：

```bash
# 添加远程仓库
git remote add origin https://github.com/yourusername/ai-om-demo.git

# 确保分支名为main
git branch -M main

# 推送代码
git push -u origin main
```

## ✅ 验证推送

推送成功后，访问你的GitHub仓库页面，应该能看到所有文件。

## 🔄 后续更新

以后更新代码时：

```bash
# 添加更改
git add .

# 提交更改
git commit -m "更新说明"

# 推送到GitHub
git push
```

## 📋 已提交的文件

以下文件已添加到Git仓库：
- ✅ 所有源代码文件
- ✅ 前端文件
- ✅ 配置文件
- ✅ 文档文件
- ✅ 启动脚本

以下文件已忽略（不会推送）：
- ❌ 日志文件（*.log）
- ❌ PID文件（*.pid）
- ❌ ngrok可执行文件
- ❌ Python缓存文件
- ❌ 环境变量文件（.env）

## 💡 提示

- 如果仓库已存在，可能需要先拉取：`git pull origin main --allow-unrelated-histories`
- 如果遇到认证问题，使用Personal Access Token
- 建议使用HTTPS方式，更简单

