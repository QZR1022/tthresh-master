"""
TTHRESH 压缩脚本
使用方法: 只修改下面 CONFIG 中的 5 个配置项
"""

import subprocess
import os

# ============================================
# 用户配置区 - 只需要改这 5 个地方
# ============================================

CONFIG = {
    # 1. 你的 RAW 文件路径
    "input_raw": r"D:\xwechat_files\wxid_71v5nd8p9o2i12_9f1e\msg\file\2026-03\volRendering_datasets\volRendering_H2_3d.raw",
    
    # 2. 数据维度 (3D用 X,Y,Z，1D用 点数,)
    "shape": (512, 512, 144),
    
    # 3. 数据类型: "float32" 或 "float64"
    "dtype": "float32",
    
    # 4. 压缩质量: 30=高压缩率, 40=中等, 50=高质量
    "psnr": 40,
    
    # 5. tthresh.exe 路径
    "tthresh_exe": r"D:\360Downloads\tthresh-master\tthresh-master\build\tthresh.exe",
}

# ============================================
# 以下代码不需要修改
# ============================================

def main():
    # 读取配置
    input_file = CONFIG["input_raw"]
    shape = CONFIG["shape"]
    psnr = CONFIG["psnr"]
    exe = CONFIG["tthresh_exe"]
    
    # 检查文件是否存在
    if not os.path.exists(input_file):
        print(f"❌ 错误: 找不到输入文件 {input_file}")
        return
    
    if not os.path.exists(exe):
        print(f"❌ 错误: 找不到 tthresh.exe，请检查路径")
        return
    
    # 原始文件大小
    original_size = os.path.getsize(input_file)
    
    # 获取输入文件名（不含扩展名）
    input_basename = os.path.splitext(os.path.basename(input_file))[0]
    
    # 输出文件名（自动包含原文件名）
    compressed_file = f"{input_basename}_psnr{psnr}.tthresh"
    reconstructed_file = f"{input_basename}_psnr{psnr}_reconstructed.raw"
    
    # 维度参数
    dims = list(shape) if len(shape) > 1 else [shape[0]]
    
    print(f"\n{'='*50}")
    print(f"TTHRESH 压缩")
    print(f"{'='*50}")
    print(f"输入: {os.path.basename(input_file)}")
    print(f"维度: {shape}")
    print(f"目标 PSNR: {psnr}")
    print(f"原始大小: {original_size / 1024 / 1024:.2f} MB")
    print(f"{'='*50}\n")
    
    # 压缩命令
    cmd_compress = [
        exe,
        "-i", input_file,
        "-t", "float",
        "-s"] + [str(d) for d in dims] + [
        "-p", str(psnr),
        "-c", compressed_file,
        "-v"
    ]
    
    print("1. 压缩中...")
    result = subprocess.run(cmd_compress, capture_output=True, text=True)
    
    if result.returncode != 0:
        print(f"❌ 压缩失败: {result.stderr}")
        return
    
    # 解压命令
    cmd_decompress = [
        exe,
        "-c", compressed_file,
        "-o", reconstructed_file,
        "-v"
    ]
    
    print("2. 解压中...")
    result = subprocess.run(cmd_decompress, capture_output=True, text=True)
    
    if result.returncode != 0:
        print(f"❌ 解压失败: {result.stderr}")
        return
    
    # 计算结果
    compressed_size = os.path.getsize(compressed_file)
    compression_ratio = original_size / compressed_size
    
    print(f"\n{'='*50}")
    print(f"✅ 压缩完成!")
    print(f"{'='*50}")
    print(f"压缩文件: {compressed_file} ({compressed_size / 1024 / 1024:.2f} MB)")
    print(f"重建文件: {reconstructed_file}")
    print(f"压缩比: {compression_ratio:.2f}x")
    print(f"{'='*50}")


if __name__ == "__main__":
    main()