#!/bin/bash
# 推送到GitHub的便捷脚本

echo "🚀 推送到GitHub"
echo ""

# 检查是否已配置远程仓库
if git remote | grep -q origin; then
    echo "✅ 已配置远程仓库:"
    git remote -v
    echo ""
    read -p "是否直接推送？(y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        git push -u origin main
        exit 0
    fi
fi

# 如果没有配置，提示用户输入
echo "📋 请提供GitHub仓库地址"
echo ""
echo "示例："
echo "  HTTPS: https://github.com/yourusername/ai-om-demo.git"
echo "  SSH:   git@github.com:yourusername/ai-om-demo.git"
echo ""
read -p "请输入仓库地址: " REPO_URL

if [ -z "$REPO_URL" ]; then
    echo "❌ 仓库地址不能为空"
    exit 1
fi

# 添加远程仓库
echo ""
echo "📡 添加远程仓库..."
git remote add origin "$REPO_URL" 2>/dev/null || git remote set-url origin "$REPO_URL"

# 推送代码
echo "📤 推送代码到GitHub..."
git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ 推送成功！"
    echo ""
    echo "🌐 访问你的仓库："
    echo "$REPO_URL" | sed 's/\.git$//'
else
    echo ""
    echo "❌ 推送失败，请检查："
    echo "1. 仓库地址是否正确"
    echo "2. 是否有推送权限"
    echo "3. 是否需要认证（使用Personal Access Token）"
    echo ""
    echo "详细说明请查看: PUSH_TO_GITHUB.md"
fi

