# Git 操作演示命令清单

> 配套文档：`Git操作演示步骤.md`。本清单按阶段给出可直接执行的命令，并标注对应的完成判据与汇报讲解要点。
> 演示环境：Git 2.55.0（Windows / Git Bash），工作目录 `D:/1博一/组内课题任务/git-test`。

## 当前环境状态（已由 Agent 完成）

| 项目 | 状态 |
| --- | --- |
| 仓库初始化 | 已完成，`.git/` 已生成 |
| 当前分支 | `main` |
| 提交身份（本地） | `Git Demo <demo@example.com>`（汇报时可替换为本人姓名邮箱） |
| 远端 | 暂未关联 |

```bash
git status
git branch --show-current
git config --local --list
git remote -v
```

**汇报提示**：本环境没有可用的远端仓库与评审权限，以下阶段 1（步骤 3）、阶段 4~6 采用**本地裸仓库模拟远端**做等价演示，需在汇报中注明「远端环节未实际执行，使用本地裸仓库等价演示」。若汇报环境有真实远端地址（如公司 GitLab / Gitee / GitHub），把 `origin` 地址替换掉即可，其余命令不变。

---

## 阶段 1　仓库初始化与远端关联

```bash
# 1. 初始化为版本仓库并指定主分支名（已完成）
git init -b main
git status

# 2. 配置提交身份（本地仓库级，已完成；换成自己的姓名邮箱）
git config user.name "Git Demo"
git config user.email "demo@example.com"
git config user.name && git config user.email

# 3. 关联远端：无真实远端时，用本地裸仓库模拟
git init --bare ../git-test-remote.git
git remote add origin ../git-test-remote.git
git remote -v
git branch --show-current
```

- **判据**：出现 `.git/`；身份可读；`remote -v` 有输出；当前分支为 `main`。
- **讲解要点**：`git init` 只创建本地元数据；`git remote add` 只是记一个别名，不产生网络传输。真实环境用 `git remote add origin https://...`。

**先建立基线项目**（供后续演示"修改已有文件 / 删除 / 移动"，并让首次提交历史有起点）：

```bash
mkdir -p src docs tests

cat > README.md <<'EOF'
# Git 操作演示项目
用于演示完整的版本管理闭环。
EOF

cat > src/app.py <<'EOF'
def greet(name="World"):
    return "Hello, " + name
EOF

cat > src/utils.py <<'EOF'
def add(a, b):
    return a + b
EOF

cat > docs/old_notes.md <<'EOF'
# 旧版说明
本文件已废弃，将在演示中删除。
EOF

cat > tests/test_app.py <<'EOF'
import unittest
from src.app import greet

class TestApp(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet("Git"), "Hello, Git")

if __name__ == "__main__":
    unittest.main()
EOF

python -m unittest discover -s tests
git add README.md src/app.py src/utils.py docs/old_notes.md tests/test_app.py
git commit -m "chore: 初始化示例项目结构与基础测试"
git push -u origin main
```

---

## 阶段 2　内容增删改与改动审阅

```bash
# 1. 新增功能模块文件
cat > src/feature.py <<'EOF'
def double(x):
    return x * 2
EOF

# 2. 修改已有文件（调整文案/逻辑）
cat > src/app.py <<'EOF'
def greet(name="World", punct="!"):
    return "Hello, " + name + punct
EOF

# 3. 删除不再使用的示例文件；移动/重命名另一个文件
git rm docs/old_notes.md
git mv src/utils.py src/helpers.py

# 4. 逐项审阅：改动清单、工作区差异、暂存区差异、统计与重命名识别
git status -s
git diff
git diff --cached
git diff --cached --stat
git diff --cached -M
```

- **判据**：`git status -s` 能同时看到 `A`（新增 `src/feature.py`）、`M`（修改 `src/app.py`）、`D`（删除 `docs/old_notes.md`）、`R`（重命名 `src/utils.py -> src/helpers.py`）四类改动；`git diff --cached` 中无无关文件。
- **讲解要点**：`git rm` 与 `git mv` 会**自动暂存**；`git diff` 看未暂存改动，`git diff --cached` 看已暂存改动，`-M` 让 Git 识别重命名（相似度足够高时显示为 `R`）。

---

## 阶段 3　功能提交与历史核对

```bash
# 1. 先运行自检/测试
python -m unittest discover -s tests

# 2. 纳入暂存区并形成一条规范提交（约定式提交：类型 + 做了什么）
git add src/feature.py src/app.py
git commit -m "feat: 新增 double 功能、优化问候语并清理废弃模块"

# 3. 核对提交历史与最近一次提交内容
git log --oneline --decorate --graph
git show --stat HEAD
git show HEAD
git status
```

- **判据**：历史中能看到本次提交；`git show` 内容和四类改动一致；提交信息可读。
- **讲解要点**：`git add` 只暂存指定文件，避免 `git add .` 误纳入无关文件；`git show HEAD` 是复核"提交内容 = 预期改动"最直接的手段。

---

## 阶段 4　功能分支开发

```bash
# 1. 从最新 main 拉出功能分支
git checkout main
git pull origin main
git checkout -b feature/greeting

# 2. 在分支上完成小功能并补充测试
cat > src/app.py <<'EOF'
def greet(name="World", punct="!"):
    return "Hello, " + name + punct

def farewell(name="World"):
    return "Bye, " + name
EOF

cat > tests/test_greeting.py <<'EOF'
import unittest
from src.app import farewell
from src.feature import double

class TestGreeting(unittest.TestCase):
    def test_farewell(self):
        self.assertEqual(farewell("Git"), "Bye, Git")

    def test_double(self):
        self.assertEqual(double(4), 8)

if __name__ == "__main__":
    unittest.main()
EOF

python -m unittest discover -s tests

# 3. 分支提交并推送，建立本地与远端分支的跟踪关系
git add src/app.py tests/test_greeting.py
git commit -m "feat: 增加 farewell 接口并补充对应测试"
git push -u origin feature/greeting
git status -sb
git branch -vv
```

- **判据**：当前在 `feature/greeting`；`main` 未受影响；`git branch -vv` 显示已跟踪 `origin/feature/greeting`。
- **讲解要点**：`-u`（`--set-upstream`）建立跟踪关系后，后续在该分支直接 `git push` / `git pull` 即可，不必再写分支名。

---

## 阶段 5　分支合并与冲突处理

```bash
# 1. 切回 main 并同步远端最新内容
git checkout main
git pull origin main

# 2. 合并功能分支（--no-ff 保留合并节点，历史更清晰）
git merge --no-ff feature/greeting -m "merge: 合并 feature/greeting 到 main"

# 4. 合并后重新自检
python -m unittest discover -s tests
git log --oneline --decorate --graph --all
```

**冲突处理演练（可选，汇报时建议现场演示一次）**：让两条分支同时修改 `src/app.py` 同一行再合并，即可触发冲突。

```bash
# 制造冲突：在 main 上改一行并提交
git checkout main
echo '# 主干调整' >> src/app.py
git add src/app.py
git commit -m "docs: 主干追加说明"

# 在功能分支上改同一位置并提交
git checkout feature/greeting
echo '# 分支调整' >> src/app.py
git add src/app.py
git commit -m "docs: 分支追加说明"

# 切回 main 合并 -> 出现 CONFLICT
git checkout main
git merge --no-ff feature/greeting
git status                       # 查看 both modified 的冲突文件

# 打开冲突文件，删除 <<<<<<< / ======= / >>>>>>> 标记，保留正确内容
cat > src/app.py <<'EOF'
def greet(name="World", punct="!"):
    return "Hello, " + name + punct

def farewell(name="World"):
    return "Bye, " + name

# 主干与分支说明均保留
EOF

git add src/app.py
git commit -m "merge: 解决 feature/greeting 合并冲突"
python -m unittest discover -s tests
git log --oneline --decorate --graph --all
```

- **判据**：`main` 历史包含合并记录；冲突标记全部清除；测试通过。
- **讲解要点**：冲突是"同一处内容两边改得不一样"，不是错误；解决完必须 `git add` 再 `git commit`，不可用 `git commit -m` 跳过标记检查（`git diff --check` 可辅助排查残留标记）。

---

## 阶段 6　推送远端与协作评审

```bash
# 1. 推送 main 合并结果
git push origin main

# 2. 协作评审
#    真实平台：在 GitLab / Gitee / GitHub 上基于 feature/greeting 发起 MR/PR，
#    标题示例 "feat: 增加 farewell 接口并补充测试"，说明改动内容与测试结果，指定评审人；
#    评审通过后由平台合入 main。
#    本地裸仓库无 PR 界面，上述合并提交与推送即为等价演示（注明「远端评审未实际执行」）。

# 4. 回到本地同步 main，并删除已合并的功能分支（本地 + 远端）
git checkout main
git pull origin main
git branch -d feature/greeting
git push origin --delete feature/greeting

# 最终验收
git branch -a
git remote -v
git log --oneline --decorate --graph --all
git status
```

- **判据**：`origin/main` 包含本次演示功能；功能分支本地与远端均已清理；工作区干净。
- **讲解要点**：删除已合并分支用 `-d`（安全，未合并会拒绝）；强制删除未合并分支才是 `-D`。远端删除分支不会改变已有提交历史。

---

## 异常处理速查（对应文档第六节）

| 现象 | 处理命令 / 方向 |
| --- | --- |
| 推送被拒绝（non-fast-forward） | `git pull --rebase origin main` 后重新 `git push origin main` |
| 合并冲突 | 手工编辑冲突文件，删除全部 `<<<<<<<` `=======` `>>>>>>>`，`git add` + `git commit` |
| 认证失败 | 检查 `git config user.name/email` 与远端凭据/权限 |
| 误提交密钥或依赖 | 补充 `.gitignore`，再用 `git rm --cached <file>` 移出版本库 |
| 提交信息写错 | 未推送：`git commit --amend -m "新信息"`；已推送：新增修正提交，不改写公共历史 |

## 汇报时的一句话总结

> 本次演示完整跑通了「初始化 → 四类改动与审阅 → 规范提交 → 分支开发 → 合并与冲突处理 → 推送与分支清理」闭环；由于当前环境无真实远端与评审权限，远端关联与协作评审环节使用本地裸仓库做等价演示，已在记录中注明。
