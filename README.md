# Legacy Expenses

Legacy Expenses 是一个小型的 Python 3.11 命令行练习，用于汇总 CSV 报销记录。CSV 文件使用列 `description,amount,type`；每种 type 为 `expense` 或 `refund`。expense 会增加总额，refund 会减少总额。

从项目根目录运行示例：

```bash
python -m legacy_expenses.cli samples/mixed.csv
```

运行测试套件：

```bash
python -m unittest discover -s tests -v
```
