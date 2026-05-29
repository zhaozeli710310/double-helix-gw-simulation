#!/bin/bash
# setup.sh - 双螺旋引力波仿真环境初始化脚本
# 作者：赵泽利 (Zeli Zhao)
# 单位：成都市双流区势源空间技术咨询工作室

echo "正在初始化双螺旋引力波仿真环境..."

# 检查并安装依赖
if ! command -v python3 &> /dev/null
then
    echo "Python3 未安装，请先安装 Python3。"
    exit 1
fi

if ! command -v git &> /dev/null
then
    echo "Git 未安装，请先安装 Git。"
    exit 1
fi

echo "所有依赖检查通过。"

# 创建必要的目录
mkdir -p data logs output

echo "目录结构创建完成："
ls -la

echo "环境初始化完毕！"
