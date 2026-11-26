# 管段观测模式语言的编译和修订订阅

按有效时间说明地下管段的观测规则、采集说明与值班资料。观测序列均为合成。

数据约定见 [资料协议](protocol.md)。项目资料使用 Python 3.11 标准库读取，无需安装依赖。仓库保留的是资料和接口约定。

在项目根目录运行 `python3 inspect_inputs.py` 查看资料并检查文件关联，运行 `python3 -m unittest discover -s tests -v` 核验资料的格式和完整性。
