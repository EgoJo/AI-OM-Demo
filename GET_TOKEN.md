# 🔑 获取正确的ngrok Authtoken

## ⚠️ 问题
提供的token格式不正确。ngrok的authtoken格式通常是：`2xxxxx_xxxxx_xxxxx`

## 📝 获取正确token的步骤

### 方法1: 从Dashboard获取（推荐）

1. **访问ngrok Dashboard**
   ```
   https://dashboard.ngrok.com/get-started/your-authtoken
   ```
   或者登录后：
   - 点击左侧菜单 "Your Authtoken"
   - 或点击 "Get Started" > "Your Authtoken"

2. **复制Authtoken**
   - 你会看到一个类似这样的token：
     ```
     2xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
     ```
   - 点击 "Copy" 按钮复制

3. **配置token**
   ```bash
   ./ngrok config add-authtoken YOUR_TOKEN
   ```

### 方法2: 从命令行查看（如果已配置过）

```bash
cat ~/Library/Application\ Support/ngrok/ngrok.yml
```

## 🚀 配置完成后启动

```bash
./ngrok http 8000
```

## 💡 提示

- Authtoken通常以 `2` 开头，后面跟着很长的字符串
- 确保复制完整的token，不要有空格
- 如果token格式不对，ngrok会提示错误

## 📞 需要帮助？

如果还是有问题，可以：
1. 访问 https://dashboard.ngrok.com
2. 查看 "Your Authtoken" 页面
3. 确认复制的是完整的authtoken

