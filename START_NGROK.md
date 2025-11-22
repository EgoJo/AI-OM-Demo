# 🚀 启动ngrok - 完整步骤

## ✅ 当前状态
- ✅ ngrok已安装完成
- ✅ 服务正在运行（端口8000）

## 📝 启动步骤

### 步骤1: 检查是否需要认证

ngrok首次使用需要注册账号（免费）：

1. **访问注册页面**
   ```
   https://dashboard.ngrok.com/signup
   ```

2. **注册账号**（可以使用Google/GitHub快速注册）

3. **获取authtoken**
   - 登录后，在Dashboard中找到 "Your Authtoken"
   - 复制这个token

4. **配置authtoken**
   ```bash
   ./ngrok config add-authtoken YOUR_TOKEN
   ```
   将 `YOUR_TOKEN` 替换为你复制的token

### 步骤2: 启动ngrok

**方法A: 前台运行（推荐，可以看到URL）**
```bash
./ngrok http 8000
```

**方法B: 后台运行**
```bash
nohup ./ngrok http 8000 > ngrok.log 2>&1 &
```

### 步骤3: 查看访问地址

ngrok启动后会显示类似这样的信息：
```
Session Status                online
Account                       Your Name (Plan: Free)
Version                       3.33.0
Region                        United States (us)
Forwarding                    https://xxxx-xx-xx-xx-xx.ngrok.io -> http://localhost:8000
```

**复制 `Forwarding` 后面的地址**（例如：`https://xxxx.ngrok.io`）

### 步骤4: 在手机访问

在手机浏览器直接输入ngrok显示的地址即可！

## 🔍 查看ngrok状态

如果ngrok在后台运行，可以通过API查看：
```bash
curl -s http://localhost:4040/api/tunnels | python3 -m json.tool
```

或者查看日志：
```bash
tail -f ngrok.log
```

## 🛑 停止ngrok

**前台运行**：按 `Ctrl+C`

**后台运行**：
```bash
pkill ngrok
```

## ⚠️ 常见问题

### Q: 提示需要authtoken？
A: 按照步骤1注册账号并配置token

### Q: 连接失败？
A: 检查：
1. FastAPI服务是否运行（`lsof -i :8000`）
2. 网络连接是否正常
3. ngrok账号是否已激活

### Q: URL无法访问？
A: 确保FastAPI服务正在运行

## 🎯 快速命令

```bash
# 1. 配置authtoken（首次使用）
./ngrok config add-authtoken YOUR_TOKEN

# 2. 启动ngrok
./ngrok http 8000

# 3. 复制显示的URL到手机浏览器
```

## 📱 完成！

启动ngrok后，在手机浏览器访问显示的URL即可使用！

