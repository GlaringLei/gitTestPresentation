# Git 项目体验流程（新手实操手册）

> 这份文档按**日常项目开发的真实顺序**编排，每一步都给出「做什么 → 敲什么命令 → 看到什么结果 → 为什么这么做」。演示时从上到下逐节执行即可，不用跳步。  
> 配套参考：`Git操作演示步骤.md`（任务要求）、`Git演示命令清单.md`（命令速查版）。

---

## 开始之前：先认清 3 个区域和当前状态

Git 管文件的方式可以简单理解成三个区域：

| 区域            | 是什么                | 对应命令                        |
| ------------- | ------------------ | --------------------------- |
| **工作区**       | 你在 VSCode 里直接编辑的文件 | 编辑、保存、删除、重命名                |
| **暂存区**       | 「准备提交」的待办清单        | `git add`、`git rm`、`git mv` |
| **版本库（本地仓库）** | 已经正式存档的历史快照        | `git commit`、`git log`      |
| **远端仓库**      | 团队共享的服务器副本         | `git push`、`git pull`       |

**当前仓库状态**（已由前序操作完成，不用重做）：

- 仓库根目录：`D:/1博一/组内课题任务/git-test`
- 已执行 `git init -b main`，当前分支 `main`
- 已配置提交身份：`Git Demo <demo@example.com>`
- 已有首次提交：`4f0dfdc chore: 添加通用 .gitignore 并忽略汇报 PPT 文件`
- `.gitignore` 已生效：汇报 PPT 和 `.workbuddy/` 已被忽略，不会进入版本库
- GitHub 空仓库已创建完毕，Personal Access Token（token）已获取，**下一步将关联远端**

> **关于远端（GitHub 标准流程）**：本流程直接连接真实 GitHub 远端仓库，使用 **HTTPS + Personal Access Token** 认证，完整演示「关联 origin → 首次 push → 分支推送 → 合并推送 → 清理远端分支」的标准协作链路。  
> 开始前请准备好两项信息（**不要把 token 写进任何文件、命令或提交中**）：
>
> 1. GitHub 仓库 HTTPS 地址：`https://github.com/<你的用户名>/<仓库名>.git`
> 2. 具有 `repo` 权限的 Personal Access Token：首次 push 时作为密码输入，Windows 凭据管理器会自动记住，后续无需重复输入
>
> 若演示现场网络无法访问 github.com，可临时降级为本地裸仓库 `git init --bare ../git-test-remote.git` 并将 `origin` 指向它，其余命令不变，但需注明「远端环节为本地等价演示」。

> **终端建议**：推荐用 **Git Bash**（开始菜单 → Git → Git Bash）或 VSCode 中切换到 Git Bash 来执行本流程，文档里的命令按 Bash 语法书写。若用 PowerShell / VSCode 默认终端，`cat > 文件名 <<'EOF'` 创建文件的部分请改为在 VSCode 里新建文件粘贴内容，或用 `Set-Content`；其余 `git` 命令完全一致。



---

## 第 0 步　先看看现在有什么

```bash
cd "D:/1博一/组内课题任务/git-test"
git status
git branch
git log --oneline
git remote -v
```

**预期看到**：`On branch main`、几条未跟踪文件（`Git操作演示步骤.md`、`Git演示命令清单.md`、`Git项目体验流程.md`、`test.py`）、一条提交记录、远端列表为空（第 1 步将关联 GitHub 仓库）。

**讲解要点**：`git status` 是你最常用的"仪表盘"，每做完一步都看一眼，就能随时知道改动落在哪个区域。

---

## 第 1 步　仓库初始化与远端关联（知识回顾 + 关联远端）

### 1.1 初始化：已完成，回顾命令

```bash
git init -b main                       # 把当前目录变成 Git 仓库，主分支命名 main
git config user.name "Git Demo"        # 配置提交身份（姓名）
git config user.email "demo@example.com"  # 配置提交身份（邮箱）
git config user.name && git config user.email
git status
```

**为什么**：Git 提交需要知道"是谁提交的"；`-b main` 让主分支从一开始就叫 `main`（现在主流命名）。重复执行 `git init` 是安全的，不会清空已有历史。

### 1.2 关联 GitHub 远端（本次要实际执行）

把第 1 步在 GitHub 复制的仓库地址填进 `<...>` 占位符：

```bash
# 把 GitHub 仓库地址登记为 origin（origin 是远端的默认别名）
git remote add origin https://github.com/<你的用户名>/<仓库名>.git

# 若之前已经关联过别的地址（例如本地模拟远端），改用 set-url 覆盖
# git remote set-url origin https://github.com/<你的用户名>/<仓库名>.git

# 核对关联结果
git remote -v

# 验证连通性与认证（会提示输入 GitHub 用户名 + token）
git ls-remote origin
```

**预期看到**：`git remote -v` 输出两行 `origin https://github.com/<你的用户名>/<仓库名>.git (fetch)` 和 `(push)`；`git ls-remote origin` 因远端是空仓库，可能无引用输出但**不报认证错误**，即表示连通成功。

**认证说明（HTTPS + token）**：

- 首次执行 `git ls-remote` 或 `git push` 时，Git 会弹出凭据输入：
  - `Username`：填 **GitHub 用户名**（不是邮箱）
  - `Password`：粘贴你的 **Personal Access Token**（不是 GitHub 登录密码）
- 认证成功后 Windows 凭据管理器会保存，之后 push / pull 不再重复输入；token 过期或失效时可在「控制面板 → 凭据管理器 → Windows 凭据」中删除 `git:https://github.com` 条目后重新输入。
- **安全提醒**：token 等同于账号密码，绝不要写进 `.gitignore`、代码、提交信息或聊天记录；若使用 SSH，则把地址换成 `git@github.com:<你的用户名>/<仓库名>.git` 并配置 SSH 密钥，无需 token。

**讲解要点**：`git remote add` 只是记下地址，此时还没有任何数据传过去；`git ls-remote` 用来提前验证"地址对不对、认证通不通"；真正上传要等 `git push`。

---

## 第 2 步　建立基线：首次提交项目文件

先准备一个简单的示例项目，让后面的「修改 / 删除 / 移动」都有对象。

```bash
mkdir -p src docs tests

cat > README.md <<'EOF'
# Git 实操演示项目
用于体验日常项目管理中的 Git 操作。
EOF

cat > src/app.py <<'EOF'
VERSION = "1.0"

def greet(name="World"):
    return "Hello, " + name
EOF

cat > src/utils.py <<'EOF'
def add(a, b):
    return a + b
EOF

cat > docs/old_notes.md <<'EOF'
# 旧版说明
本文件已废弃，后续将在演示中删除。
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
```

**预期看到**：`Ran 1 test ... OK`。

**提交基线**（注意逐个列出文件名，不用 `git add .`，养成不误加文件的习惯）：

```bash
git add README.md src/app.py src/utils.py docs/old_notes.md tests/test_app.py Git操作演示步骤.md Git演示命令清单.md Git项目体验流程.md test.py
git status
git commit -m "chore: 建立示例项目结构与演示文档基线"
git push -u origin main
git log --oneline
```

**预期看到**：`[main xxxxxxx] ...` 和推送成功的 `To https://github.com/<你的用户名>/<仓库名>.git`；`main` 已跟踪 `origin/main`。刷新 GitHub 仓库页面，能看到刚提交的文件和提交说明。

**首次 push 提示**：输入 GitHub 用户名 + token（若第 1 步的 `git ls-remote` 已认证过，这里会自动通过）。若因建库时勾选了 README 而提示 `rejected`，先执行 `git pull origin main --allow-unrelated-histories` 合并两侧历史，再 `git push -u origin main`。

**讲解要点**：`-u` 会把本地 `main` 和 GitHub 远端 `origin/main` 绑定，之后直接 `git push` 即可，不必再写分支名；被 `.gitignore` 忽略的汇报 PPT 和 `.workbuddy/` 不会出现在 GitHub 上。

---

## 第 3 步　文件增删改移动 + 逐项审阅

日常开发中，一次改动往往同时包含四类操作。下面一次全演示：

```bash
# ① 新增：新增一个功能模块
cat > src/feature.py <<'EOF'
def double(x):
    return x * 2
EOF

# ② 修改：调整已有文件的逻辑（保留 VERSION 行不动，供后面冲突演练使用）
cat > src/app.py <<'EOF'
VERSION = "1.0"

def greet(name="World", punct="!"):
    return "Hello, " + name + punct
EOF

# ③ 删除：删除不再使用的文件（git rm 会同时删除工作区文件并暂存删除）
git rm docs/old_notes.md

# ④ 移动/重命名：把 utils.py 改名为 helpers.py（git mv 也会自动暂存）
git mv src/utils.py src/helpers.py
```

### 审阅改动（重点！）

```bash
git status -s                     # 总览：A=新增 M=修改 D=删除 R=重命名
git diff                          # 看「未暂存」的改动
git diff --cached                 # 看「已暂存」的改动（git rm / git mv 自动进这里）
git diff --cached --stat          # 只看改动文件与行数统计
git diff --cached -M              # 显示重命名识别结果
```

**预期看到**：`git status -s` 中能同时辨认出：

```
 M src/app.py
D  docs/old_notes.md
R  src/utils.py -> src/helpers.py
?? src/feature.py
```

**讲解要点**：`git diff` 和 `git diff --cached` 的区别是新手最容易混淆的地方——前者看"还没 add 的"，后者看"已经 add、准备 commit 的"。审阅时确认没有误改无关文件（汇报 PPT 不会出现在清单里，因为已被 `.gitignore` 忽略）。

---

## 第 4 步　commit：把审阅通过的改动正式存档

```bash
# 1. 先跑自检，确认改动可用
python -m unittest discover -s tests

# 2. 暂存新增和修改的文件（git rm / git mv 已在暂存区）
git add src/feature.py src/app.py

# 3. 写一条清晰的提交信息：类型 + 做了什么
git commit -m "feat: 新增 double 功能、优化问候语并清理废弃模块"

# 4. 核对提交历史与最近一次提交内容
git log --oneline --decorate --graph
git show --stat HEAD
git show HEAD
git status
```

**预期看到**：`git show --stat HEAD` 列出的文件与第 3 步的四类改动一致；`git status` 显示 `nothing to commit, working tree clean`。

**讲解要点**：提交信息推荐「类型: 说明」格式，常见类型有 `feat`（新功能）、`fix`（修复）、`docs`（文档）、`chore`（杂项/配置）。每次 commit 都是一份可回溯的快照，不写清楚以后很难看懂。

---

## 第 5 步　push：把本地提交推送到 GitHub 远端

```bash
git status                         # 确认工作区干净、待推送内容无误
git push origin main               # 已建立跟踪关系，直接 git push 也可以
git log --oneline --decorate --all
git branch -vv
```

**预期看到**：`main -> origin/main` 的更新提示，输出中包含 `To https://github.com/<你的用户名>/<仓库名>.git`；`git branch -vv` 显示 `main ... [origin/main]` 的跟踪关系。到 GitHub 仓库页点击 **Commits**，能看到 `feat: 新增 double 功能、优化问候语并清理废弃模块` 这条记录，文件列表中的改动与本地一致。

**讲解要点**：

- commit 只存在本地，别人看不到；`push` 才会把提交同步到 GitHub 远端，这是团队协作的关键一步。
- 若提示 `rejected` / `non-fast-forward`（远端有你本地没有的提交，例如别人先推了改动）：先 `git pull origin main` 把远端更新合并进来，再 `git push origin main`；**不要用 `--force` 强行覆盖**，以免抹掉他人提交。
- 若提示 `Authentication failed`：检查用户名是否为 GitHub 用户名、密码是否为 token（且 token 未过期、具备 `repo` 权限），必要时在 Windows 凭据管理器中清除旧凭据后重试。

---

## 第 6 步　新建开发分支 + 分支开发

**铁律：日常开发不要直接在 `main` 上改，先拉分支。**

```bash
# 1. 从最新的 main 拉出功能分支
git checkout main
git pull origin main
git checkout -b feature/greeting      # 新写法等价于 git switch -c feature/greeting

# 2. 在分支上开发一个小功能 + 补充测试
cat > src/app.py <<'EOF'
VERSION = "1.0"
BRANCH_NOTE = "feature/greeting"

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

# 3. 在分支上提交，并推送到远端、建立跟踪关系
git add src/app.py tests/test_greeting.py
git commit -m "feat: 增加 farewell 接口并补充测试"
git push -u origin feature/greeting

# 4. 核对：当前分支、分支列表
git status -sb
git branch -vv
```

**预期看到**：`feature/greeting` 前有 `*` 号；`git branch -vv` 显示它跟踪 `origin/feature/greeting`；推送输出到 `To https://github.com/...`，GitHub 仓库页的 **Branches** 中多出 `feature/greeting` 分支。

**讲解要点**：

- 此时切回 `main`（`git checkout main`）会发现 `farewell` 并不存在——分支之间互相隔离，这正是分支开发的价值。
- 在 GitHub 标准协作流程中，分支推上去后通常会在网页上发起 **Pull Request（PR）**：进入仓库 → **Pull requests → New pull request** → base 选 `main`、compare 选 `feature/greeting` → 填标题（如 `feat: 增加 farewell 接口并补充测试`）和说明（改了什么、测试结果如何）→ **Create pull request**，由同事评审后再合并。本流程第 7~8 步演示本地合并后推送的等价做法，你也可以选择在第 7 步改用 GitHub 网页上的 PR 合并。

---

## 第 7 步　合并回 main（含冲突处理演练）

### 7.1 先制造一次真实冲突（可选但推荐体验）

冲突的成因是：**两条分支修改了同一处内容**。用 `VERSION` 这一行稳定复现：

```bash
# 在 main 上改 VERSION 这一行并提交
git checkout main
sed -i 's/VERSION = "1.0"/VERSION = "1.1-main"/' src/app.py
git add src/app.py
git commit -m "chore: 主干将版本号更新为 1.1-main"

# 在功能分支上改同一行并提交
git checkout feature/greeting
sed -i 's/VERSION = "1.0"/VERSION = "1.1-feature"/' src/app.py
git add src/app.py
git commit -m "chore: 分支将版本号更新为 1.1-feature"
```

> PowerShell 用户可把 `sed -i ...` 换成：  
> |  |  |  
> | --- | --- |  
> `(Get-Content src/app.py) -replace 'VERSION = "1\.0"', 'VERSION = "1.1-main"' | Set-Content src/app.py`（分支上换成 `1.1-feature`）。


### 7.2 切回 main 合并，处理冲突

```bash
git checkout main
git pull origin main
git merge --no-ff feature/greeting -m "merge: 合并 feature/greeting 到 main"
```

**预期看到**：`CONFLICT (content): Merge conflict in src/app.py`。打开 `src/app.py` 会看到类似标记：

```
<<<<<<< HEAD
VERSION = "1.1-main"
=======
VERSION = "1.1-feature"
>>>>>>> feature/greeting
```

**手工解决**：删掉 `<<<<<<<`、`=======`、`>>>>>>>` 三行标记，保留你想要的最终内容，例如：

```python
VERSION = "1.1-final"
BRANCH_NOTE = "feature/greeting"

def greet(name="World", punct="!"):
    return "Hello, " + name + punct

def farewell(name="World"):
    return "Bye, " + name
```

然后完成合并：

```bash
git add src/app.py
git commit -m "merge: 解决 feature/greeting 合并冲突"
python -m unittest discover -s tests
git log --oneline --decorate --graph --all
```

**预期看到**：`git log --graph` 中出现分叉后汇合的合并线；测试通过；工作区干净。

**讲解要点**：冲突不是报错，而是 Git 无法替你决定保留哪一侧内容。解决完必须 `git add` 再 `git commit`，并且**绝不能留下任何冲突标记**。

> 如果第 7.1 步跳过（未制造冲突），`git merge --no-ff feature/greeting` 会直接生成合并提交，跳过 7.2 的解决步骤即可。

---

## 第 8 步　推送合并结果到 GitHub + 清理已合并分支

```bash
# 1. 推送 main 上的合并结果到 GitHub
git push origin main

# 2. 同步并删除已合并的功能分支（本地 + GitHub 远端）
git checkout main
git pull origin main
git branch -d feature/greeting
git push origin --delete feature/greeting

# 3. 最终验收
git branch -a
git remote -v
git log --oneline --decorate --graph --all
git status
```

**预期看到**：`feature/greeting` 已不在本地分支列表；`git branch -a` 中远端只剩 `remotes/origin/main`；刷新 GitHub 仓库页，Branches 只剩 `main`，Commits 中能看到合并记录和 `farewell` 功能；工作区干净。

**讲解要点**：

- 这是 GitHub 标准协作的收尾：主干更新推送到远端、已合并的临时分支从本地和远端一并清理，保持仓库整洁。
- 删除已合并分支用小写 `-d`（安全，未合并的分支会被拒绝删除）；`-D` 才是强制删除，平时慎用。
- 若在第 6 步通过 GitHub **Pull Request** 合并了分支，GitHub 页面在合并后会直接提供 **Delete branch** 按钮，点它即可删除远端分支，本地仍执行 `git checkout main && git pull origin main && git branch -d feature/greeting` 清理即可，无需再敲 `git push origin --delete`。
- 若 PR 合并时 GitHub 提示冲突，可在网页冲突编辑器中解决，或本地 `git checkout main && git pull origin main` 后按第 7.2 步的方式手动解决、提交并 push。

---

## 常见场景速查（出错时看这里）

| 场景 | 处理命令 |
| --- | --- |
| 想看当前改了哪些文件 | `git status -s` |
| 想看未暂存改动的具体内容 | `git diff` |
| 想看已暂存、准备提交的内容 | `git diff --cached` |
| `git add` 加错了文件，想撤回暂存 | `git restore --staged <文件名>` |
| 工作区改乱了，想恢复到上次提交 | `git restore <文件名>` |
| 提交信息写错（还没 push） | `git commit --amend -m "新信息"` |
| push 被拒绝（远端有更新） | `git pull origin main` 后再 `git push origin main` |
| push 被拒绝（首次、两侧历史无关） | `git pull origin main --allow-unrelated-histories` 后再 push |
| GitHub 认证失败 | 用户名填 GitHub 用户名，密码填 token；token 过期则更新凭据管理器中的 `git:https://github.com` |
| 检查远端地址与连通性 | `git remote -v`、`git ls-remote origin` |
| 合并冲突 | 手工删除冲突标记 → `git add` → `git commit` |
| 查看某次提交改了什么 | `git show HEAD`（或 `git show <提交号>`） |
| 查看完整提交历史图 | `git log --oneline --decorate --graph --all` |
| 误把密钥/依赖提交进仓库 | 补 `.gitignore` → `git rm --cached <文件>` → 重新提交 |

---

## 演示完成检查清单

- [ ] 能说清工作区、暂存区、版本库、远端四者的关系
- [ ] 仓库已初始化、身份已配置、GitHub 远端已关联为 `origin`，且 `git ls-remote origin` 认证通过
- [ ] 新增、修改、删除、移动四类改动都演示过，并用 `git diff` 审阅
- [ ] commit 信息规范，能通过 `git log` / `git show` 核对历史
- [ ] `git push` 成功把本地提交同步到 GitHub，网页上能看到对应提交与文件
- [ ] 在独立功能分支上开发，未直接改 `main`，并已推送到 GitHub
- [ ] 合并并解决了冲突（如有），测试/自检通过，合并结果已推送到 GitHub
- [ ] 已合并的功能分支在本地与 GitHub 远端均已清理
- [ ] token 未写入任何文件、命令或提交；汇报时说明远端为真实 GitHub 仓库，认证方式为 HTTPS + token
