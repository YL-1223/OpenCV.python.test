"""
新建环境
conda create -n 环境名 python=指定版本 -y
-y 安装过程中自动确认

激活切换环境
conda activate 环境名 (不带名字切回base)

退出当前环境
conda deactivate

查看有哪些环境
conda env list
带*就是当前环境

在新环境里装包
conda activate 环境名
pip install (opencv-python numpy matplotilb) -->一次装三个opencv常用库 括号就是装包的位置
-i https://pypi.tuna.tsinghua.edu.cn/simple -->这是清华镜像源
install是下载的关键字

删除环境
conda remove -n 环境名 --all --> --all是参数选项，表示将所有包连同环境一起删了
如果想删某个包就把--all改成包名

conda list 是查看环境里的包有哪些
"""

"""
为什么会报 conda.psm1 的错
PowerShell 和 CMD 是两种不同的壳。Anaconda 装好后默认给 CMD 配好了 conda activate，但 PowerShell 需要额外初始化一次，而且 Windows 默认禁止 PowerShell 运行本地脚本（执行策略限制），所以首次激活时常见这样的红字：
plaintext无法加载文件 C:\Users\YLQF1\anaconda3\shell\condabin\Conda.psm1，
因为在此系统上禁止运行脚本。

这时候使用conda init powershell
向power shell的启动配置文件写入一段初始化代码 让每次打开时自动加载conda

但如果执行 conda init powershell 后还是报「禁止运行脚本」，再补一条放宽当前用户的执行策略：
powershellSet-ExecutionPolicy -Scope CurrentUser RemoteSigned

"""