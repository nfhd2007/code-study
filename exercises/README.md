# Python 进阶练习题（按学习顺序）

> 依据菜鸟教程 Python3 目录，结合本仓库已有代码的掌握情况编排。
> 共 **20 题**，分 4 组，**按编号顺序做**即可。

## 怎么做

1. 打开 `exercises/` 下对应编号的题目文件，在 `# TODO` 处实现函数。
2. 在该文件所在目录运行：

   ```bash
   python exercises/01_basic_data_structures/01_word_count_dict.py
   ```

3. 末尾打印 `✅ 编号 通过` 即表示断言全部通过。
4. 卡住了再对照 `solutions/` 下同名文件的参考答案（建议先自己做一遍）。

## 题目清单

### 第 1 组 · 基础数据结构（优先补）

| 编号 | 文件 | 知识点 | 难度 |
| --- | --- | --- | --- |
| 01 | `01_basic_data_structures/01_word_count_dict.py` | 字典、get()、计数累加 | ⭐ |
| 02 | `01_basic_data_structures/02_grade_dict.py` | 字典遍历、按值排序、lambda | ⭐⭐ |
| 03 | `01_basic_data_structures/03_tuple_coordinate.py` | 元组、解包、多返回值 | ⭐⭐ |
| 04 | `01_basic_data_structures/04_set_friends.py` | 集合交 / 并 / 差集、去重 | ⭐⭐ |
| 05 | `01_basic_data_structures/05_list_advanced.py` | 切片、排序、插入、删除 | ⭐⭐ |
| 06 | `01_basic_data_structures/06_string_methods.py` | split / join / 回文 | ⭐⭐ |
| 07 | `01_basic_data_structures/07_comprehension.py` | 列表 / 字典 / 集合推导式 | ⭐⭐ |

### 第 2 组 · 函数与异常

| 编号 | 文件 | 知识点 | 难度 |
| --- | --- | --- | --- |
| 08 | `02_functions_exceptions/08_args_kwargs_lambda.py` | *args / **kwargs / filter / sorted | ⭐⭐ |
| 09 | `02_functions_exceptions/09_scope_default_arg.py` | 默认参数陷阱、None 默认值 | ⭐⭐ |
| 10 | `02_functions_exceptions/10_safe_divide_exception.py` | 异常捕获、raise、自定义异常 | ⭐⭐⭐ |
| 11 | `02_functions_exceptions/11_collections_demo.py` | Counter / deque / namedtuple | ⭐⭐⭐ |

### 第 3 组 · 面向对象与进阶

| 编号 | 文件 | 知识点 | 难度 |
| --- | --- | --- | --- |
| 12 | `03_oop_advanced/12_class_order.py` | 类、封装、继承、方法重写、super | ⭐⭐⭐ |
| 13 | `03_oop_advanced/13_generator_fibonacci.py` | 生成器、yield | ⭐⭐⭐ |
| 14 | `03_oop_advanced/14_decorator_timer.py` | 装饰器、functools.wraps | ⭐⭐⭐⭐ |
| 15 | `03_oop_advanced/15_regex_check.py` | 正则 fullmatch / findall | ⭐⭐⭐⭐ |
| 16 | `03_oop_advanced/16_json_io.py` | JSON 序列化 / 反序列化 | ⭐⭐⭐ |
| 17 | `03_oop_advanced/17_datetime_advance.py` | timedelta、strptime / strftime | ⭐⭐⭐ |

### 第 4 组 · 标准库应用（后期）

| 编号 | 文件 | 知识点 | 难度 |
| --- | --- | --- | --- |
| 18 | `04_stdlib_applications/18_statistics_math.py` | statistics、math.hypot | ⭐⭐ |
| 19 | `04_stdlib_applications/19_csv_grade.py` | csv 读写、StringIO | ⭐⭐⭐ |
| 20 | `04_stdlib_applications/20_hashlib_password.py` | SHA256 哈希、摘要比对 | ⭐⭐ |

## 建议节奏

- 先做完第 1 组（数据结构），再做第 2 组（函数与异常）；
- 第 3 组的**面向对象（12）**是从“写脚本”到“写程序”的关键一跳，务必动手写一遍；
- 第 4 组等前面熟练后再碰。
