#!/bin/bash
# 创建GitHub仓库并推送的脚本

REPO_NAME="AI-OM-Demo"
USERNAME="EgoJo"

echo "🚀 准备推送AI OM Demo项目到GitHub"
echo ""

# 检查是否已配置远程仓库
if git remote | grep -q origin; then
    CURRENT_URL=$(git remote get-url origin)
    echo "⚠️  已存在远程仓库: $CURRENT_URL"
    read -p "是否要更新为新的仓库地址？(y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        git remote remove origin
    else
        echo "❌ 取消操作"
        exit 1
    fi
fi

# 提示用户创建仓库
echo "📋 请先在GitHub创建仓库："
echo ""
echo "1. 访问: https://github.com/new"
echo "2. Repository name: $REPO_NAME"
echo "3. Description: AI智能广告投放助手 MVP"
echo "4. 选择 Public 或 Private"
echo "5. 不要勾选 'Initialize this repository with a README'"
echo "6. 点击 'Create repository'"
echo ""
read -p "创建完成后，按Enter继续..." 

# 添加远程仓库
REPO_URL="https://github.com/${USERNAME}/${REPO_NAME}.git"
echo ""
echo "📡 添加远程仓库: $REPO_URL"
git remote add origin "$REPO_URL"

# 推送代码
echo "📤 推送代码到GitHub..."
git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ 推送成功！"
    echo ""
    echo "🌐 访问你的仓库："
    echo "  https://github.com/${USERNAME}/${REPO_NAME}"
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
    echo "2. 仓库还未创建"
    echo "3. 需要认证（使用Personal Access Token）"
    echo ""
    echo "解决方案："
    echo "1. 确认仓库已创建: https://github.com/${USERNAME}/${REPO_NAME}"
    echo "2. 如果使用HTTPS，推送时输入GitHub用户名和Personal Access Token"
    echo "3. 获取Token: https://github.com/settings/tokens"
fi

