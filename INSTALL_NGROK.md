# 安装ngrok指南

## 方法1: 手动下载（推荐，无需Homebrew）

### 步骤1: 下载ngrok
1. 访问：https://ngrok.com/download
2. 选择 macOS 版本下载
3. 解压下载的文件

### 步骤2: 安装到系统路径
```bash
# 将ngrok移动到/usr/local/bin（需要管理员权限）
sudo mv ~/Downloads/ngrok /usr/local/bin/
sudo chmod +x /usr/local/bin/ngrok
```

### 步骤3: 验证安装
```bash
ngrok version
```

### 步骤4: 启动ngrok
```bash
# 确保服务正在运行（python3 start.py）
# 然后在新终端运行：
ngrok http 8000
```

ngrok会显示类似这样的输出：
```
Forwarding  https://xxxx-xx-xx-xx-xx.ngrok.io -> http://localhost:8000
```

**在手机浏览器访问这个地址即可！**

## 方法2: 使用本地路径

如果不想安装到系统路径，可以：

1. **解压ngrok到项目目录**
   ```bash
   # 假设下载到Downloads
   unzip ~/Downloads/ngrok.zip -d .
   chmod +x ngrok
   ```

2. **直接运行**
   ```bash
   ./ngrok http 8000
   ```

## 使用ngrok的优势

- ✅ 不需要修改路由器设置
- ✅ 不需要在同一WiFi网络
- ✅ 可以在任何地方访问（4G、其他WiFi都可以）
- ✅ 设置简单，几分钟搞定
- ✅ 免费版本足够使用

