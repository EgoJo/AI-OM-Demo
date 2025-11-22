#!/bin/bash
# 快速推送脚本 - 非交互式版本

REPO_URL="$1"

if [ -z "$REPO_URL" ]; then
    echo "❌ 请提供GitHub仓库地址"
    echo ""
    echo "使用方法："
    echo "  ./quick_push.sh https://github.com/yourusername/repo-name.git"
    echo ""
    echo "或者："
    echo "1. 在GitHub创建仓库: https://github.com/new"
    echo "2. 复制仓库地址"
    echo "3. 运行: ./quick_push.sh <仓库地址>"
    exit 1
fi

echo "🚀 准备推送到GitHub..."
echo "📦 仓库地址: $REPO_URL"
echo ""

# 检查是否已配置
if git remote | grep -q origin; then
    CURRENT_URL=$(git remote get-url origin)
    if [ "$CURRENT_URL" != "$REPO_URL" ]; then
        echo "⚠️  已存在远程仓库，更新地址..."
        git remote set-url origin "$REPO_URL"
    else
        echo "✅ 远程仓库已配置"
    fi
else
    echo "📡 添加远程仓库..."
    git remote add origin "$REPO_URL"
fi

echo ""
echo "📤 推送代码到GitHub..."
echo ""

# 推送代码
git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ 推送成功！"
    echo ""
    echo "🌐 访问你的仓库："
    echo "$REPO_URL" | sed 's/\.git$//'
    echo ""
    echo "📋 后续更新代码："
    echo "  git add ."
    echo "  git commit -m '更新说明'"
    echo "  git push"
else
    echo ""
    echo "❌ 推送失败"
    echo ""
    echo "可能的原因："
    echo "1. 仓库地址不正确"
    echo "2. 没有推送权限"
    echo "3. 需要认证（使用Personal Access Token）"
    echo ""
    echo "解决方案："
    echo "1. 检查仓库地址是否正确"
    echo "2. 如果使用HTTPS，推送时输入GitHub用户名和Personal Access Token"
    echo "3. 获取Token: https://github.com/settings/tokens"
    exit 1
fi

